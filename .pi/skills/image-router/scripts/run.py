#!/usr/bin/env python3
"""按 provider 提交图像生成或编辑任务，保存结果。

两条硬约束：
1. 余额不足直接退出（退出码 2），不重试、不换模型、不降档。
2. 不做自动 fallback：provider 由 route.py 的决策给出，本脚本只执行。

用法：
    python3 run.py --provider seedream --prompt "海边灯塔水彩封面" --out cover.png
    python3 run.py --provider qwen --prompt "把背景换成黄昏" --image ref.png --out edit.png

环境变量：
    ARK_API_KEY        火山方舟，Seedream
    DASHSCOPE_API_KEY  阿里百炼，Qwen-Image
    ARK_MODEL          可选，覆盖 Seedream 模型 ID
"""

import argparse
import base64
import json
import mimetypes
import os
import sys
import urllib.error
import urllib.request

TIMEOUT = 120
EXIT_BALANCE = 2

SEEDREAM_URL = "https://ark.cn-beijing.volces.com/api/v3/images/generations"
QWEN_URL = (
    "https://dashscope.aliyuncs.com/api/v1/services/aigc/"
    "multimodal-generation/generation"
)

BALANCE_HINTS = ("SetLimitExceeded", "AccountBalance", "Arrearage", "余额", "欠费")


def fail(msg, code=1):
    print(f"错误：{msg}", file=sys.stderr)
    sys.exit(code)


def post_json(url, key, payload):
    data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=data,
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as err:
        body = err.read().decode("utf-8", "replace")
        try:
            parsed = json.loads(body)
        except json.JSONDecodeError:
            parsed = {"raw": body}
        return {"_http_status": err.code, **parsed}


def to_data_url(path):
    mime = mimetypes.guess_type(path)[0] or "image/png"
    with open(path, "rb") as fh:
        encoded = base64.b64encode(fh.read()).decode("ascii")
    return "data:%s;base64,%s" % (mime, encoded)


def check_balance(payload):
    text = json.dumps(payload, ensure_ascii=False)
    for hint in BALANCE_HINTS:
        if hint in text:
            return hint
    return None


def save_image(source, out):
    if source.startswith("data:"):
        raw = base64.b64decode(source.split(",", 1)[1])
        with open(out, "wb") as fh:
            fh.write(raw)
    else:
        with urllib.request.urlopen(source, timeout=TIMEOUT) as resp:
            with open(out, "wb") as fh:
                fh.write(resp.read())
    size = os.path.getsize(out) / 1024
    print(f"已保存：{out}（{size:.0f} KB）")


def seedream_run(args):
    key = os.environ.get("ARK_API_KEY")
    if not key:
        fail("缺少 ARK_API_KEY")
    model = args.model or os.environ.get("ARK_MODEL")
    if not model:
        fail(
            "缺少 Seedream 模型 ID：用 --model 传入，或设 ARK_MODEL。"
            "完整 ID 在火山方舟控制台「开通管理」里查，形如 doubao-seedream-5-0-260128"
        )

    payload = {
        "model": model,
        "prompt": args.prompt,
        "size": args.size,
        "response_format": "b64_json",
        "watermark": False,
    }
    if args.image:
        if len(args.image) == 1:
            path = args.image[0]
            payload["image"] = to_data_url(path) if os.path.exists(path) else path
        else:
            refs = []
            for path in args.image:
                refs.append(to_data_url(path) if os.path.exists(path) else path)
            payload["image"] = refs

    result = post_json(SEEDREAM_URL, key, payload)

    hit = check_balance(result)
    if hit:
        fail(
            f"Seedream 额度不足或未开通（{hit}）。已停止，未换模型、未降档。"
            "充值 https://console.volcengine.com/finance/recharge ，"
            "开通模型 https://console.volcengine.com/ark",
            EXIT_BALANCE,
        )

    err = result.get("error")
    if err:
        fail(f"提交失败：{err.get('code')} {err.get('message')}")

    data = result.get("data") or []
    if not data:
        fail(f"未返回图片：{json.dumps(result, ensure_ascii=False)[:400]}")

    item = data[0]
    if item.get("b64_json"):
        fmt = item.get("output_format") or "png"
        source = "data:image/%s;base64,%s" % (fmt, item["b64_json"])
    elif item.get("url"):
        source = item["url"]
    else:
        fail(f"返回项里没有图片数据：{json.dumps(item, ensure_ascii=False)[:300]}")
    save_image(source, args.out)
    usage = result.get("usage") or {}
    if usage.get("generated_images") is not None:
        print(f"计费张数：{usage['generated_images']}")


def qwen_run(args):
    key = os.environ.get("DASHSCOPE_API_KEY")
    if not key:
        fail("缺少 DASHSCOPE_API_KEY")
    model = args.model or ("qwen-image-3.0-pro" if args.quality == "pro" else "qwen-image-3.0")

    content = []
    for path in args.image or []:
        url = to_data_url(path) if os.path.exists(path) else path
        content.append({"image": url})
    content.append({"text": args.prompt})

    payload = {
        "model": model,
        "input": {"messages": [{"role": "user", "content": content}]},
        "parameters": {
            "size": args.size.replace("x", "*"),
            "watermark": False,
            "prompt_extend": True,
            "n": 1,
        },
    }

    result = post_json(QWEN_URL, key, payload)

    hit = check_balance(result)
    if hit:
        fail(
            f"Qwen-Image 额度不足或欠费（{hit}）。已停止，未换模型、未降档。"
            "充值 https://usercenter2.aliyun.com/finance/recharge",
            EXIT_BALANCE,
        )

    code = result.get("code")
    if code:
        fail(f"提交失败：{code} {result.get('message', '')}")

    output = result.get("output") or {}
    choices = output.get("choices") or []
    if not choices:
        fail(f"未返回图片：{json.dumps(result, ensure_ascii=False)[:400]}")

    parts = (choices[0].get("message") or {}).get("content") or []
    url = None
    for part in parts:
        if isinstance(part, dict) and part.get("image"):
            url = part["image"]
            break
    if not url:
        fail(f"返回里没有图片地址：{json.dumps(parts, ensure_ascii=False)[:300]}")

    save_image(url, args.out)
    usage = result.get("usage") or {}
    if usage.get("image_count") is not None:
        print(f"计费张数：{usage['image_count']}")


def main():
    parser = argparse.ArgumentParser(description="提交图像生成任务并保存结果")
    parser.add_argument("--provider", choices=["seedream", "qwen"], required=True)
    parser.add_argument("--prompt", required=True)
    parser.add_argument(
        "--image",
        action="append",
        help="参考图路径或公网 URL，可重复；给了就是编辑模式",
    )
    parser.add_argument("--size", default="2K", help="Seedream 用 1K/2K/4K；Qwen 用 2048x2048")
    parser.add_argument("--model", help="覆盖模型 ID")
    parser.add_argument("--quality", choices=["std", "pro"], default="std", help="Qwen 档位")
    parser.add_argument("--out", required=True, help="输出文件路径")
    args = parser.parse_args()

    if args.provider == "seedream":
        seedream_run(args)
    else:
        qwen_run(args)


if __name__ == "__main__":
    main()
