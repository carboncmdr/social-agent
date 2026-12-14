# Seedream（火山方舟）

数据抓取于 2026-12-12。来源：火山方舟图片生成 API 文档、模型发布公告、Seedream 5.5 发布报道。价格与模型 ID 都会变，用前核对控制台。

## 端点

| 用途 | 请求 |
|---|---|
| 生成与编辑 | `POST https://ark.cn-beijing.volces.com/api/v3/images/generations` |
| 鉴权 | `Authorization: Bearer $ARK_API_KEY` |
| 控制台 | `https://console.volcengine.com/ark` |
| 充值 | `https://console.volcengine.com/finance/recharge` |

同步接口，一次请求返回图片。**没有 `/images/edits` 端点**——图生图与多图融合都走 `generations`，把参考图放进 `image` 字段。

## 模型 ID

| 版本 | Model ID | 尺寸档位 |
|---|---|---|
| Seedream 5.5 | 形如 `doubao-seedream-5-5-*`，以控制台开通页为准 | 1K、2K、4K |
| Seedream 5.0 Pro | `doubao-seedream-5-0-pro-260628` | 1K、1.5K、2K |
| Seedream 5.0 Flash | `doubao-seedream-5-0-flash-260915` | 1K、1.5K、2K |
| Seedream 5.0 Lite | `doubao-seedream-5-0-260128` | 2K、3K、4K |
| Seedream 4.5 | `doubao-seedream-4-5-251128` | 2K、4K |
| Seedream 4.0 | `doubao-seedream-4-0-250828` | 1K、2K、4K |

5.5 的完整 ID 后缀按发布日推断是 251109，官方公告未逐字给出。**以控制台「开通管理」里的 Model ID 为准**；脚本用 `ARK_MODEL` 环境变量覆盖默认值。

## 请求参数

必填 `model`、`prompt`。

| 字段 | 说明 |
|---|---|
| `size` | 档位（`1K` / `2K` / `4K`）或显式像素（`2048x2048`），两种写法不能混用 |
| `image` | 参考图，单个字符串或数组，最多 14 张；支持 URL、data URL、公网链接 |
| `sequential_image_generation` | 组图模式，`auto` 开启，最多 15 张（含参考图）；5.0 Pro / Flash 不支持 |
| `watermark` | **默认 true**，右下角「AI 生成」，商用素材要显式传 `false` |
| `response_format` | `url`（默认）或 `b64_json` |
| `output_format` | `png` / `jpeg`，5.0 系列支持 |

尺寸限制：5.0 Pro / Flash 总像素 921,600 到 4,624,220；5.0 Lite 与 4.5 是 3,686,400 到 16,777,216；宽高比都在 1/16 到 16 之间。超出范围直接 400。

## 响应

```json
{
  "model": "doubao-seedream-5-0-260128",
  "data": [{"url": "https://..."}],
  "usage": {"generated_images": 1}
}
```

`url` 有效期 24 小时，脚本一律用 `b64_json` 立即落盘，避免链接过期。

## 计费

按成功张数计费，失败不计。Seedream 5.5 采用「输入图 + 输出图」两段计费，文本 token 免费：

- 2K 方图编辑：约 ¥0.28/张，比 5.0 Pro 便宜约 60%
- 纯文生图没有输入图，价格低于编辑

报预算时必须说明是文生图还是编辑、1K 还是 2K，只给一个「每张多少钱」会误导。

## 错误

| 现象 | 含义 | 处理 |
|---|---|---|
| `SetLimitExceeded` | 账号额度未开或超限 | 按余额不足处理，暂停报告 |
| `ModelNotOpen` | 模型未开通 | 去控制台开通管理 |
| 401 | key 无效 | 检查 `ARK_API_KEY` |
| 429 | 限流 | 退避重试 |
| 400 尺寸错误 | 像素或宽高比超范围 | 按档位改 |

## 提示词

图内文字用引号包住（`"SLOW MORNINGS"`），并说明字号与位置。中文长句容易崩字，把文字压到 10 个字以内成功率高得多。要精确版面时改用 Qwen-Image。
