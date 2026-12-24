#!/usr/bin/env python3
"""按输入形态选视频生成模型，输出参数与成本预估。

只输出一个主选，不给自动备选：备选是否使用必须由用户确认，
因为换模型意味着画质档位与提示词写法都变了，自动切换会背离性价比目标。

用法：
    python3 route.py --duration 15 --resolution 1080 --mode final --refs 8
    python3 route.py --duration 20 --resolution 1080 --mode final --offline
    python3 route.py --duration 8 --resolution 480 --mode draft --json
"""

import argparse
import json
import sys

PRICE_DATE = "2026-12-12"
TP_PRICE_DATE = "2026-12-24"
CNY_PER_USD = 6.692  # 2026-12-12 中间价，改价时同步更新

# 国内站人民币每秒
H3_PRICE = {
    "h3": {"768": 0.50, "2k": 0.80},
    "highspeed": {"480": 0.26, "768": 0.40},
    "lite": {"480": 0.16, "768": 0.26},
}
H3_IMAGE_PRICE = {"h3": 0.20, "highspeed": 0.20, "lite": 0.13}
H3_FREE_IMAGES = 5

# TokenPlus 转发通道（活动价）。活动结束后把下面的开关改成 False（价格就回到 H3_PRICE 与 MAGI_PRICE）。
# 价格见 references/tokenplus.md；每次用前先看一眼模型详情页。
TP_PROMO_ACTIVE = True
TP_H3_MODELS = {"h3"}
TP_H3_PRICE = {"768": 0.125, "2k": 0.20}
TP_H3_IMAGE_PRICE = 0.05
TP_MAGI_PRICE = {"realtime": 0.45}  # TokenPlus 没有视频批量

# 国际站美元每秒
MAGI_PRICE = {"realtime": 0.08, "batch": 0.05}

H3_MAX_DURATION = 15
MAGI_MAX_DURATION = 30
H3_MAX_REFS = 9
MAGI_MAX_REFS = 10


def cny(usd):
    return usd * CNY_PER_USD


def h3_cost(model, res, duration, refs, channel="direct"):
    if channel == "tokenplus":
        per_sec = TP_H3_PRICE[res]
        img_price = TP_H3_IMAGE_PRICE
    else:
        per_sec = H3_PRICE[model][res]
        img_price = H3_IMAGE_PRICE[model]
    extra_imgs = max(0, refs - H3_FREE_IMAGES)
    video = per_sec * duration
    image = extra_imgs * img_price
    return video + image, video, image, extra_imgs


def pick_h3_channel(args, model, res):
    """H3 走哪家：活动价有效且该档在 TokenPlus 上有货时走 TokenPlus。"""
    if args.channel == "direct":
        return "direct"
    if TP_PROMO_ACTIVE and model in TP_H3_MODELS and res in TP_H3_PRICE:
        return "tokenplus"
    if args.channel == "tokenplus":
        return "unavailable"
    return "direct"


def magi_cost(channel, duration):
    if channel == "realtime" and TP_PROMO_ACTIVE and "realtime" in TP_MAGI_PRICE:
        return TP_MAGI_PRICE["realtime"] * duration
    return cny(MAGI_PRICE[channel] * duration)


def magi_channel(args):
    """MAGI-2 走哪家：批量只有直连；实时优先 TokenPlus（活动价）。"""
    if args.offline:
        return "batch"
    if args.channel == "direct":
        return "realtime-direct"
    return "realtime" if TP_PROMO_ACTIVE else "realtime-direct"


def decide(args):
    res = args.resolution.lower()
    notes = []

    if args.duration > MAGI_MAX_DURATION:
        sys.exit(f"时长 {args.duration} 秒超过 MAGI-2 上限 {MAGI_MAX_DURATION} 秒，需拆段。")
    if args.refs > MAGI_MAX_REFS:
        sys.exit(f"参考图 {args.refs} 张超过两家上限（MAGI-2 最多 {MAGI_MAX_REFS} 张）。")

    # 1. 超过 H3 上限，只剩 MAGI-2
    if args.duration > H3_MAX_DURATION:
        channel = magi_channel(args)
        return {
            "model": "MAGI-2",
            "channel": channel,
            "reason": f"时长 {args.duration} 秒超过 H3 上限 {H3_MAX_DURATION} 秒",
            "params": {
                "model": "magi-2",
                "duration": args.duration,
                "resolution": "1080p",
                "aspectRatio": args.ratio,
            },
            "cost_cny": magi_cost(channel, args.duration),
            "notes": (["Batch 为离线批量，无法即时取结果"] if channel == "batch" else [])
            + (["首尾帧要走 Ark 兼容接口（content[] 加 role），原生 parts 不支持"] if args.first_last else []),
        }

    # 2. 草稿：活动价有效时用 TokenPlus 的 768P（比 H3-Lite 480P 还便宜），否则退回 Lite
    if args.mode == "draft":
        channel = pick_h3_channel(args, "h3", "768")
        if channel == "tokenplus":
            cost, video, image, extra = h3_cost("h3", "768", args.duration, args.refs, channel)
            return {
                "model": "H3",
                "channel": channel,
                "reason": "草稿阶段取最低成本档，TokenPlus 活动价 768P 比 H3-Lite 480P 还便宜且分辨率更高",
                "params": {
                    "model": "minimax/minimax-h3",
                    "resolution": "768P",
                    "duration": args.duration,
                    "ratio": args.ratio,
                },
                "cost_cny": cost,
                "notes": ([f"参考图超 {H3_FREE_IMAGES} 张，另收 ¥{image:.2f}（{extra} 张 × ¥{TP_H3_IMAGE_PRICE}）"] if extra else [])
                + [f"活动价拿不到时退回 H3-Lite 480P 直连（约 ¥{H3_PRICE['lite']['480'] * args.duration:.2f}）"],
            }
        cost, video, image, extra = h3_cost("lite", "480", args.duration, args.refs)
        return {
            "model": "H3-Lite",
            "channel": "direct",
            "reason": "草稿阶段，只用最低成本档抽构图与动作（TokenPlus 活动价未接入或未生效）",
            "params": {
                "model": "MiniMax-H3-Lite",
                "resolution": "480P",
                "duration": args.duration,
                "ratio": args.ratio,
            },
            "cost_cny": cost,
            "notes": [f"参考图超 {H3_FREE_IMAGES} 张，另收 ¥{image:.2f}（{extra} 张 × ¥{H3_IMAGE_PRICE['lite']}）"]
            if extra
            else [],
        }

    # 3. 要 2K，只有 H3
    if res in ("2k", "2160", "2160p"):
        channel = pick_h3_channel(args, "h3", "2k")
        cost, video, image, extra = h3_cost("h3", "2k", args.duration, args.refs, channel)
        return {
            "model": "H3",
            "channel": channel,
            "reason": "需要 2K，MAGI-2 只有 1080p",
            "params": {
                "model": "minimax/minimax-h3" if channel == "tokenplus" else "MiniMax-H3",
                "resolution": "2K",
                "duration": args.duration,
                "ratio": args.ratio,
            },
            "cost_cny": cost,
            "notes": [f"参考图超 {H3_FREE_IMAGES} 张，另收 ¥{image:.2f}（{extra} 张 × ¥{TP_H3_IMAGE_PRICE if channel == 'tokenplus' else H3_IMAGE_PRICE['h3']}）"]
            if extra
            else [],
        }

    # 4. 首尾帧：H3 原生支持，MAGI-2 要走 Ark 兼容接口
    if args.first_last:
        channel = pick_h3_channel(args, "h3", "768")
        cost, video, image, extra = h3_cost("h3", "768", args.duration, args.refs, channel)
        return {
            "model": "H3",
            "channel": channel,
            "reason": "首尾帧转场，H3 用原生 content 数组直接写 role，比 MAGI-2 少一层兼容接口",
            "params": {
                "model": "minimax/minimax-h3" if channel == "tokenplus" else "MiniMax-H3",
                "resolution": "768P",
                "duration": args.duration,
                "ratio": args.ratio,
                "content_role": "first_frame + last_frame",
            },
            "cost_cny": cost,
            "notes": (["H3 没有 1080P 档，首尾帧按 768P 出；要 1080P 首尾帧只能走 MAGI-2 的 Ark 兼容接口"] if args.resolution.lower() in ("1080", "1080p") else [])
            + (["首尾帧与参考图互斥，需拆成两次生成"] if args.refs else [])
            + ([f"参考图另收 ¥{image:.2f}"] if extra else []),
        }

    # 5. 参考图超 H3 上限
    if args.refs > H3_MAX_REFS:
        channel = magi_channel(args)
        return {
            "model": "MAGI-2",
            "channel": channel,
            "reason": f"参考图 {args.refs} 张超过 H3 上限 {H3_MAX_REFS} 张",
            "params": {
                "model": "magi-2",
                "duration": args.duration,
                "resolution": "1080p",
                "aspectRatio": args.ratio,
            },
            "cost_cny": magi_cost(channel, args.duration),
            "notes": ["参考不另收费"] if channel else [],
        }

    # 6. 1080P：H3 没有这个档，直接 MAGI-2
    if res in ("1080", "1080p"):
        channel = magi_channel(args)
        return {
            "model": "MAGI-2",
            "channel": channel,
            "reason": "需要 1080P，H3 只有 768P 与 2K 两档，没有中间档",
            "params": {
                "model": "magi-2",
                "duration": args.duration,
                "resolution": "1080p",
                "aspectRatio": args.ratio,
            },
            "cost_cny": magi_cost(channel, args.duration),
            "notes": ["Batch 为离线批量，无法即时取结果"] if channel == "batch" else [],
        }

    # 7. 768P：可离线时 MAGI-2 Batch 仍有意义（1080p、长镜头），否则走 H3
    channel = pick_h3_channel(args, "h3", "768")
    h3_total, h3_video, h3_image, extra = h3_cost("h3", "768", args.duration, args.refs, channel)
    if args.offline and args.channel != "tokenplus":
        return {
            "model": "MAGI-2",
            "channel": "batch",
            "reason": "要 768P 且可离线，MAGI-2 Batch 输出 1080p，长镜头批量仍是它更划算",
            "params": {
                "model": "magi-2",
                "duration": args.duration,
                "resolution": "1080p",
                "aspectRatio": args.ratio,
            },
            "cost_cny": magi_cost("batch", args.duration),
            "notes": [f"同需求走 H3 768P 约 ¥{h3_total:.2f}（直连或活动价），画质低一档"],
        }
    return {
        "model": "H3",
        "channel": channel,
        "reason": "要 768P 且需即时出片，H3 是这一档唯一选择",
        "params": {
            "model": "minimax/minimax-h3" if channel == "tokenplus" else "MiniMax-H3",
            "resolution": "768P",
            "duration": args.duration,
            "ratio": args.ratio,
        },
        "cost_cny": h3_total,
        "notes": [f"参考图超 {H3_FREE_IMAGES} 张，另收 ¥{h3_image:.2f}"]
        if extra
        else [],
    }


CHANNEL_LABEL = {
    "tokenplus": "TokenPlus 活动价",
    "direct": "官方直连",
    "realtime": "TokenPlus 活动价（实时）",
    "realtime-direct": "官方直连（实时）",
    "batch": "官方直连（Batch）",
    "unavailable": "活动价已失效，按直连算",
}


def render(result, args):
    lines = []
    channel = result.get("channel", "realtime")
    lines.append(f"选定：{result['model']}")
    lines.append(f"渠道：{CHANNEL_LABEL.get(channel, channel)}")
    lines.append(f"理由：{result['reason']}")
    lines.append("")
    lines.append("参数：")
    for key, value in result["params"].items():
        lines.append(f"  {key} = {value}")
    lines.append("")
    lines.append(f"成本：¥{result['cost_cny']:.2f}")
    if result["model"].startswith("MAGI"):
        lines.append(f"      （USD {result['cost_cny'] / CNY_PER_USD:.2f}，按 1 USD = {CNY_PER_USD} CNY）")
    lines.append(f"      时长 {args.duration} 秒，不含抽卡重试")
    if result.get("notes"):
        lines.append("")
        for note in result["notes"]:
            lines.append(f"注意：{note}")
    lines.append("")
    lines.append(f"价格基线：直连 {PRICE_DATE}，TokenPlus {TP_PRICE_DATE}（活动价，用前核对）。")
    lines.append("余额不足时暂停并报告，不自动换模型，也不用降档绕过。")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="按输入形态选视频生成模型并估算成本")
    parser.add_argument("--duration", type=int, required=True, help="输出时长（秒）")
    parser.add_argument(
        "--resolution",
        default="1080",
        help="目标分辨率：480 / 768 / 1080 / 2k",
    )
    parser.add_argument(
        "--mode",
        choices=["draft", "final"],
        default="final",
        help="draft 抽取草稿（强制最低成本档），final 出成片",
    )
    parser.add_argument("--refs", type=int, default=0, help="参考图张数")
    parser.add_argument("--first-last", action="store_true", help="需要首尾帧转场")
    parser.add_argument("--offline", action="store_true", help="可以离线等结果，允许用 Batch")
    parser.add_argument("--ratio", default="16:9", help="画幅，默认 16:9")
    parser.add_argument(
        "--channel",
        choices=["auto", "direct", "tokenplus"],
        default="auto",
        help="auto=有活动价就走 TokenPlus（默认），direct=只用官方直连，tokenplus=强制 TokenPlus",
    )
    parser.add_argument("--json", action="store_true", help="输出 JSON")
    args = parser.parse_args()

    result = decide(args)
    if args.json:
        result["price_date"] = PRICE_DATE
        result["cny_per_usd"] = CNY_PER_USD
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(render(result, args))


if __name__ == "__main__":
    main()
