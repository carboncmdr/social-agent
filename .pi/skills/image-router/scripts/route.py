#!/usr/bin/env python3
"""按用途选图像生成模型，输出档位与成本预估。

只输出一个主选，不给自动备选：换模型意味着提示词重写、风格漂移，
自动切换会背离性价比目标。

用法：
    python3 route.py --text yes --count 20 --resolution 2k
    python3 route.py --edit --count 1
    python3 route.py --count 800
"""

import argparse
import json

PRICE_DATE = "2026-12-12"
CNY_PER_USD = 6.692

# 元/张。Seedream 5.5 按「输入图 + 输出图」两段计费，编辑比文生图贵。
PRICE = {
    "seedream_t2i_1k": 0.13,
    "seedream_t2i_2k": 0.20,
    "seedream_edit_2k": 0.28,
    "qwen_std": 0.20,
    "qwen_pro": 0.27,
    "kling": 0.42,
}

SELF_HOST_THRESHOLD = 500


def decide(args):
    res = args.resolution.lower()

    if args.text:
        return {
            "model": "Qwen-Image 3.0 Pro",
            "provider": "qwen",
            "reason": "图内有文字或版面要求，这一项是 Qwen-Image 的强项",
            "params": {"model": "qwen-image-3.0-pro", "size": "2048*2048"},
            "unit_price": PRICE["qwen_pro"],
            "notes": ["图内文字用引号包住，中文压到 10 字以内成功率更高"],
        }

    if args.edit:
        return {
            "model": "Qwen-Image 3.0",
            "provider": "qwen",
            "reason": "要基于已有图修改并保住主体，走编辑档比重画便宜",
            "params": {"model": "qwen-image-3.0", "image_urls": "1 到 3 张"},
            "unit_price": PRICE["qwen_std"],
            "notes": ["改图丢了主体时补参考图，不要整张重画"],
        }

    if args.count > SELF_HOST_THRESHOLD:
        return {
            "model": "自托管 Qwen-Image 2.1",
            "provider": "self-host",
            "reason": f"月产 {args.count} 张超过 {SELF_HOST_THRESHOLD} 张，托管价差会超过运维成本",
            "params": {"weights": "Qwen/Qwen-Image-2.1", "quant": "FP8 或 GGUF Q4"},
            "unit_price": 0.0,
            "notes": [
                "按 32G 云卡约 ¥1.6/小时、每小时上百张估算，单张几分钱",
                "不含拉权重、调环境、写队列的时间成本",
            ],
        }

    if args.quality == "top":
        return {
            "model": "可灵 Image 4.0",
            "provider": "kling",
            "reason": "投放级素材，质量国产第一",
            "params": {"model": "kling-image-4.0", "resolution": "2K"},
            "unit_price": PRICE["kling"],
            "notes": ["单价是 Seedream 的三倍，只在甲方指定时用，不进日常路由"],
        }

    key = "seedream_t2i_2k" if res in ("2k", "2") else "seedream_t2i_1k"
    return {
        "model": "Seedream 5.5",
        "provider": "seedream",
        "reason": "常规配图与氛围图，同价位里质量最高",
        "params": {"model": "以控制台 Model ID 为准", "size": "2K" if "2k" in key else "1K"},
        "unit_price": PRICE[key],
        "notes": ["图内文字偶有崩字，有文字需求改走 Qwen-Image"],
    }


def render(result, args):
    lines = []
    lines.append(f"选定：{result['model']}")
    lines.append(f"理由：{result['reason']}")
    lines.append("")
    lines.append("参数：")
    for key, value in result["params"].items():
        lines.append(f"  {key} = {value}")
    lines.append("")

    unit = result["unit_price"]
    if unit:
        total = unit * args.count
        lines.append(f"单价：¥{unit:.2f}/张")
        lines.append(f"成本：¥{total:.2f}（{args.count} 张，不含抽卡重绘）")
    else:
        lines.append(f"成本：按机器时租折算，{args.count} 张约每张几分钱")

    if result.get("notes"):
        lines.append("")
        for note in result["notes"]:
            lines.append(f"注意：{note}")

    lines.append("")
    lines.append(f"价格基线 {PRICE_DATE}，改动前核对两家官方定价页。")
    lines.append("余额不足时暂停并报告，不自动换模型，也不降分辨率绕过。")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="按用途选图像生成模型并估算成本")
    parser.add_argument("--text", action="store_true", help="图内有中文文字或版面要求")
    parser.add_argument("--edit", action="store_true", help="要基于已有图修改")
    parser.add_argument("--count", type=int, default=1, help="本次出图张数")
    parser.add_argument(
        "--quality",
        choices=["normal", "top"],
        default="normal",
        help="normal 常规用途，top 投放级素材",
    )
    parser.add_argument("--resolution", default="2k", help="1k 或 2k")
    parser.add_argument("--json", action="store_true", help="输出 JSON")
    args = parser.parse_args()

    if args.count < 1:
        raise SystemExit("张数至少 1")

    result = decide(args)
    if args.json:
        result["price_date"] = PRICE_DATE
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(render(result, args))


if __name__ == "__main__":
    main()
