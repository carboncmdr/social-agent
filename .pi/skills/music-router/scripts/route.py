#!/usr/bin/env python3
"""MiniMax Music 2.0 / 2.6 选档与成本估算。

只做决策，不发请求。输出一个主选，不给自动备选。
"""

import argparse
import json
import sys

# 单价（每首上限 5 分钟）
PRICES = {
    "official-cn": {"2.0": 0.25, "2.6": 1.0, "currency": "CNY", "unit": "元/首"},
    "official-intl": {"2.0": 0.03, "2.6": 0.15, "currency": "USD", "unit": "US$/首"},
    "venice": {"2.0": 0.04, "2.6": 0.18, "currency": "USD", "unit": "US$/首"},
    "wavespeed": {"2.0": 0.03, "2.6": 0.15, "currency": "USD", "unit": "US$/首"},
    "selfhost": {"2.0": 0.0, "2.6": 0.0, "currency": "CNY", "unit": "算力成本"},
}

DEFAULT_TAKES = {"music": 3, "vocal": 2}


def choose(vocal: bool, draft: bool, cover: bool, lang: str, long_form: bool, release: bool):
    """按 SKILL.md 决策表从上往下判断，返回 (档位, 理由)。"""
    if cover:
        return "2.6", "要做 Cover，2.0 没有 Cover 通道"
    if draft:
        return "2.0", "草稿阶段，抽卡成本低、废稿不心疼"
    if vocal and lang == "zh":
        return "2.6", "中文人声歌，2.6 的咬字与质感明显更好"
    if vocal and release:
        return "2.6", "人声成品要对外发布，质量优先"
    if long_form:
        return "2.6", "成品要 3 到 5 分钟完整结构，2.0 长结构容易松散"
    if vocal:
        return "2.0", "非中文的轻度人声，先用 2.0 试；需要发布时再上 2.6"
    return "2.0", "纯配乐或氛围垫乐，2.0 便宜四倍且完全够用"


def main() -> int:
    p = argparse.ArgumentParser(description="MiniMax Music 2.0 / 2.6 选档与成本估算")
    p.add_argument("--vocal", choices=["yes", "no"], default="no", help="是否要人声演唱")
    p.add_argument("--draft", choices=["yes", "no"], default="no", help="是否只是草稿阶段")
    p.add_argument("--cover", choices=["yes", "no"], default="no", help="是否要做 Cover 改编")
    p.add_argument("--long", dest="long_form", choices=["yes", "no"], default="no",
                   help="成品是否要 3 到 5 分钟完整结构")
    p.add_argument("--release", choices=["yes", "no"], default="no", help="是否商用发布")
    p.add_argument("--lang", choices=["zh", "en", "other"], default="zh", help="歌词语言")
    p.add_argument("--channel", choices=sorted(PRICES), default="official-cn", help="调用渠道")
    p.add_argument("--count", type=int, default=0, help="预计抽卡次数（0 = 按用途取默认）")
    p.add_argument("--json", action="store_true", help="输出 JSON")
    args = p.parse_args()

    vocal = args.vocal == "yes"
    draft = args.draft == "yes"
    cover = args.cover == "yes"
    long_form = args.long_form == "yes"
    release = args.release == "yes"

    tier, reason = choose(vocal, draft, cover, args.lang, long_form, release)

    takes = args.count if args.count > 0 else DEFAULT_TAKES["vocal" if vocal else "music"]
    if takes < 1:
        print("抽卡次数至少为 1", file=sys.stderr)
        return 2

    price_table = PRICES[args.channel]
    unit_price = price_table[tier]
    total = round(unit_price * takes, 2)

    result = {
        "channel": args.channel,
        "tier": tier,
        "reason": reason,
        "unit_price": unit_price,
        "unit": price_table["unit"],
        "currency": price_table["currency"],
        "takes": takes,
        "estimated_total": total,
    }

    if args.channel == "selfhost":
        result["warning"] = "自托管跑的是 Music 3 开源模型，不是 2.0 / 2.6；商用需在界面标注 MiniMax-Music3"

    if args.channel in ("official-cn", "official-intl"):
        result["channel_note"] = "官方音乐 API 自 2026-08-20 起仅对历史付费账号开放；新账号请改用托管渠道"

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"选档：Music {tier}")
        print(f"理由：{reason}")
        print(f"单价：{unit_price} {price_table['unit']}")
        print(f"抽卡：{takes} 次 → 预计 {total} {price_table['currency']}")
        if "channel_note" in result:
            print(f"注意：{result['channel_note']}")
        if "warning" in result:
            print(f"注意：{result['warning']}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
