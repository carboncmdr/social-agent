#!/usr/bin/env python3
"""WaveSpeed · MiniMax Music 选型与成本估算。

渠道固定 WaveSpeed，只在 music-02 / 2.5 / 2.6 / 3.0 之间选。
只做决策，不发请求；输出一个主选，不给渠道备选。
"""

import argparse
import json
import sys

# 单价（USD / 首，最长 5 分钟）
PRICES = {
    "music-02": 0.03,
    "music-2.5": 0.15,
    "music-2.6": 0.15,
    "music-3.0": 0.15,
}

# 默认抽卡次数（按用途）
DEFAULT_TAKES = {
    "bgm": 3,
    "vocal": 2,
    "vocal-zh": 2,
    "cover": 2,
    "long": 2,
}

# 用途 → (模型, 理由)
ROUTES = {
    "bgm": ("music-02", "纯配乐不吃人声表现，用最低价档"),
    "draft": ("music-02", "草稿阶段，废稿不心疼"),
    "batch": ("music-02", "批量铺量，成本优先"),
    "vocal": ("music-3.0", "人声成品，同价档里最新一代"),
    "vocal-zh": ("music-2.6", "中文歌咬字要紧，2.6 中文人声口碑最好"),
    "cover": ("music-2.6", "Cover 改编只有 2.6 提供"),
    "control": ("music-2.6", "要 BPM / 调性 / 情绪弧参数化控制"),
    "long": ("music-3.0", "3 到 5 分钟长结构，3.0 输出规格更高"),
    "fallback": ("music-2.5", "同价替补，前几个都出不来可用结果时用"),
}

FX_CNY = 6.7  # 1 USD ≈ 6.7 元，报价用


def main() -> int:
    p = argparse.ArgumentParser(description="WaveSpeed MiniMax Music 选型与成本估算")
    p.add_argument("--use", required=True, choices=sorted(ROUTES),
                   help="用途：bgm / draft / batch / vocal / vocal-zh / cover / control / long / fallback")
    p.add_argument("--count", type=int, default=0, help="预计抽卡次数（0 = 按用途取默认）")
    p.add_argument("--json", action="store_true", help="输出 JSON")
    args = p.parse_args()

    model, reason = ROUTES[args.use]
    takes = args.count if args.count > 0 else DEFAULT_TAKES.get(args.use, 2)
    if takes < 1:
        print("抽卡次数至少为 1", file=sys.stderr)
        return 2

    unit = PRICES[model]
    total = round(unit * takes, 2)
    result = {
        "channel": "wavespeed",
        "model": model,
        "reason": reason,
        "unit_price_usd": unit,
        "takes": takes,
        "estimated_total_usd": total,
        "estimated_total_cny": round(total * FX_CNY, 1),
    }

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"选型：{model}")
        print(f"理由：{reason}")
        print(f"单价：USD {unit:.2f}/首（最长 5 分钟）")
        print(f"抽卡：{takes} 次 → 约 USD {total:.2f}（¥{total * FX_CNY:.1f}）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
