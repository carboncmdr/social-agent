# TokenPlus 视频生成模型 vs 现有视频路由：性价比调研

> **结论一句话**：TokenPlus 把同一个 MiniMax-H3 卖得很便宜（活动期内 768P 便宜 75%、2K 便宜 75%），便宜到超过我们最便宜的草稿档，接口也已经实测跑通；但它没标活动结束时间，批量与 1080P 两条路仍是直连更划算。
>
> 采集时间：2026-12-24 13:30，接口与实测更新于同日 15:30（北京时间）。价格会变，用之前重新核对模型详情页。

## 1. 采集口径

| 项 | 说明 |
|---|---|
| 价格来源 | `tokenplus.cn` 模型广场 8 个 `modelType: video` 的模型详情页，页面内嵌报价数据（含原价、折扣率、生效时间、渠道） |
| 模型清单 | MiniMax-H3、MAGI-2、Kling 4.0、Kling 4.0 Flash、Kling 4.5 Preview、Vidu Q4 Preview、PixVerse V7、通义万相 HappyWan |
| 基线来源 | 本项目 `video-router` skill 的 `references/minimax-h3.md` 与 `references/magi-2.md`（抓取于 2026-12-12） |
| 汇率口径 | 沿用 skill 里的换算（USD 0.08 ≈ ¥0.54、USD 0.05 ≈ ¥0.33），本次没有另取实时汇率 |
| 交叉验证 | TokenPlus 上 H3 的原价标注为 768P ¥0.50/秒、2K ¥0.80/秒，与 MiniMax 官方定价一致；说明它的「原价」就是官方标价，折扣是平台另加的 |

## 2. 先说我们现在的基线

`video-router` 的决策表按输入形态选模型，价格基线如下（每秒输出）：

| 档位 | 现方案 | 单价 |
|---|---|---|
| 480P 草稿 | H3-Lite | ¥0.16 |
| 768P | H3 | ¥0.50 |
| 2K | H3 | ¥0.80 |
| 1080P 实时 | MAGI-2 | ≈¥0.54（USD 0.08） |
| 1080P 离线批量 | MAGI-2 Batch | ≈¥0.33（USD 0.05） |

## 3. TokenPlus 上的实际价格

下表是页面上的**折后实付价**，括号内是原价（等于官方标价）。

| 模型 | 分辨率档 | 折后单价 | 原价 | 折扣 | 时长上限 |
|---|---|---|---|---|---|
| MiniMax-H3 | 768P | **¥0.125** | ¥0.50 | 二五折 | 15 秒 |
| MiniMax-H3 | 2K | **¥0.20** | ¥0.80 | 二五折 | 15 秒 |
| MiniMax-H3 | 视频再生成 | ¥0.075 | ¥0.30 | 二五折 | 15 秒 |
| MAGI-2 | 1080P | ¥0.45 | ¥0.50 | 九折 | 30 秒 |
| Vidu Q4 Preview | 540P / 720P / 1080P | ¥0.197 / ¥0.35 / **¥0.35** | ¥0.281 / ¥0.50 / ¥0.50 | 七折 | 16 秒 |
| Vidu Q4 Preview | 2K / 4K | ¥0.70 / ¥1.40 | ¥1 / ¥2 | 七折 | 16 秒 |
| Kling 4.0 Flash | 720P（无视频输入） | ¥0.474 | ¥0.60 | 七九折 | 20 秒 |
| Kling 4.0 Flash | 720P（含视频输入） | ¥0.316 | ¥0.40 | 七九折 | 20 秒 |
| Kling 4.0 | 720P / 1080P / 4K（无视频输入） | ¥0.79 / ¥1.185 / ¥2.765 | ¥1 / ¥1.5 / ¥3.5 | 七九折 | 30 秒 |
| Kling 4.0 | 720P / 1080P / 4K（含视频输入） | ¥0.474 / ¥0.711 / ¥1.659 | ¥0.6 / ¥0.9 / ¥2.1 | 七九折 | 30 秒 |
| Kling 4.5 Preview | 480P / 1080P | ¥0.316 / ¥1.185 | ¥0.4 / ¥1.5 | 七九折 | 45 秒 |
| HappyWan（通义万相） | 480P / 720P / 1080P | ¥0.195 / ¥0.39 / ¥0.78 | ¥0.3 / ¥0.6 / ¥1.2 | 六五折 | 45 秒 |
| PixVerse V7 | 480P / 720P / 1080P / 2K | ¥0.235 / ¥0.469 / ¥0.939 / ¥1.76 | 同左（无折扣） | — | 60 秒 |

同一模型还挂了两个渠道，价格不一样。MiniMax 官方渠道那条是七四折：768P ¥0.37、2K ¥0.592。便宜的那条是「TokenPlus 优选」这个聚合渠道。

## 4. 折算成「同样一万元能买多少秒」

这一列比单价更容易比较，因为它把「不同分辨率不能直接比单价」这个问题摊平了一半。

| 方案 | 每秒 | 一万元能买 |
|---|---|---|
| H3 768P（TokenPlus 折后） | ¥0.125 | 80,000 秒 ≈ 22.2 小时 |
| H3-Lite 480P（官方直连，我们最便宜的一档） | ¥0.16 | 62,500 秒 ≈ 17.4 小时 |
| H3 2K（TokenPlus 折后） | ¥0.20 | 50,000 秒 ≈ 13.9 小时 |
| MAGI-2 Batch（官方直连） | ≈¥0.33 | 30,303 秒 ≈ 8.4 小时 |
| Vidu Q4 1080P（TokenPlus） | ¥0.35 | 28,571 秒 ≈ 7.9 小时 |
| MAGI-2 1080P（TokenPlus） | ¥0.45 | 22,222 秒 ≈ 6.2 小时 |
| H3 768P（官方直连） | ¥0.50 | 20,000 秒 ≈ 5.6 小时 |
| MAGI-2 1080P（官方实时） | ≈¥0.54 | 18,519 秒 ≈ 5.1 小时 |
| H3 2K（官方直连） | ¥0.80 | 12,500 秒 ≈ 3.5 小时 |
| Kling 4.0 1080P（TokenPlus） | ¥1.185 | 8,438 秒 ≈ 2.3 小时 |

单条 15 秒镜头、一次成功的成本，最能说明差距：

| 镜头 | 现方案 | 现方案成本 | TokenPlus 折后成本 |
|---|---|---|---|
| 768P | H3 | ¥7.50 | ¥1.88 |
| 2K | H3 | ¥12.00 | ¥3.00 |
| 480P 草稿 | H3-Lite | ¥2.40 | 没有 480P 档；用 768P 是 ¥1.88 |
| 1080P 实时 | MAGI-2 | ¥8.10 | ¥6.75 |
| 1080P 批量 | MAGI-2 Batch | ¥4.95 | TokenPlus 没有视频 Batch |

同样一条 768P 镜头，把抽卡次数算进去（按 5 次算）：官方 ¥37.50，TokenPlus ¥9.38。

## 5. 三个关键结论

**一、草稿档的选型被改写了。** 我们原来的规则是「480P 草稿用 H3-Lite，因为它是唯一买得到的低价档」。现在 TokenPlus 的 H3 768P 折后 ¥0.125，比 H3-Lite 的 ¥0.16 还低 22%，分辨率还更高。接口调通之后，H3-Lite 在草稿阶段就没有存在理由了。

**二、MAGI-2 只在「要实时出 1080P」时便宜，批量场景仍是直连划算。** TokenPlus 卖 ¥0.45，直连实时 ≈¥0.54（便宜 17%），直连 Batch ≈¥0.33（TokenPlus 贵 36%）。TokenPlus 的批处理接口文档写明只支持 Chat Completions 与 Embeddings，视频不在内，所以 Batch 这条便宜路只有官方直连能走。

**三、新增的四个系列都不构成替换理由。** 在 720P 到 1080P 这段主力区间，最低的是 Vidu Q4 的 ¥0.35（比 MAGI-2 便宜 22%），其余全部高于我们现在的选择：Kling 4.0 的 1080P 要 ¥1.185，是 H3 2K 折后价的 5.9 倍。Kling 与 PixVerse 的价值在 4K 与 30 到 60 秒长镜头，那是我们现在不做、也不需要的能力。

## 6. 接口确认了吗：确认了，位置在模型详情页下方

我第一版报告写的是「没有公开文档」，这个结论是错的。错因：我只扫了文档站（`/docs/llms.txt` 的接口目录里确实只有 Chat / Messages / Responses / Gemini / Embeddings / Rerank / Batches / Files），没看模型详情页最下方的「快速开始」区。那一段是客户端加载的，静态抓 HTML 只会看到“正在加载调用说明”这句占位文字。

正确答案：**每个视频模型的文档都在它详情页下方的「快速开始」区**；数据来自公开接口 `GET https://www.tokenplus.cn/portal/api/v1/model-services/{modelServiceId}/call-instructions`（不需要登录，`modelServiceId` 就是详情页 URL 里那串 UUID）。八个模型全部能拿到完整说明。

接口形式是「上游原生协议加服务商前缀」：`https://api.tokenplus.cn/v1/<服务商标识>/<上游原生路径>`。

| 模型 | 服务商标识 | 创建任务 | 查询 |
|---|---|---|---|
| MiniMax-H3 | `minimax` | `POST /v2/video_generation` | `GET /v2/query/video_generation/{task_id}` |
| MAGI-2 | `sandai` | `POST /v2/generations`；Ark 兼容 `/compatible/ark/api/v3/contents/generations/tasks` | `GET /v2/generations/{id}` |
| Kling 4.0 / 4.5 | `kling` | `POST /text-to-video/{model}`、`/image-to-video/{model}` | `GET /tasks?task_ids=` |
| Vidu Q4 | `vidu` | `POST /ent/v2/text2video`、`/img2video`、`/start-end2video` | `GET /ent/v2/tasks/{task_id}/creations` |
| PixVerse V7 | `pixverse-v7` | `POST /openapi/v2/video/text/generate` | `GET /openapi/v2/video/result/{video_id}` |
| HappyWan | `happywan` | `POST /api/v1/services/aigc/video-generation/video-synthesis` | `GET /api/v1/tasks/{task_id}` |

MAGI-2 的 Ark 兼容通道也开着，所以首尾帧在 TokenPlus 这边同样能做。H3 另有三项：提示词增强 `POST /v2/h3_context_ir`（只返回文本，按 token 计费）、768P 转 2K `POST /v2/video_regeneration`、取消 `DELETE /v2/video_generation/{task_id}`。

## 6.1 实测：真跑了一条

2026-12-24 15:26，`minimax/minimax-h3`、768P、4 秒、16:9、纯文生：

- 出片耗时约 2 分钟（查询间隔 10 秒，第 12 次查到时为 succeeded）
- `usage`：`output_seconds` 4、`input_seconds` 0、`input_image_count` 0
- 成片 1344×768、h264 + aac、4.46 秒、672 KB
- 扣费 CNY 0.50（4 秒 × 0.125），与页面标价一致

顺带把两个原本待核的口径确认了：图片是**每个任务前 5 张免费、第 6 张起收费**（与官方一致，优选渠道收 CNY 0.05/张）；只有成功的任务收费，失败、超时、取消都不收费，但创建时会按最高用量预扣，余额不够直接返回 402。

## 6.2 仍要注意的三点

**一、便宜的是活动价，活动结束就回到官方价。** 五个系列都带平台级折扣，H3 那档叫「二五折」，生效时间 2026-12-23 11:15（接入当天），折扣对象是全平台，**结束时间未标注**（`period_policy` 为空）。折扣一停，H3 回到 ¥0.50 / ¥0.80，与官方直连完全一样，那时性价比是持平。所以这件事的风险是「优势消失」，不是「被套牢」。

**二、便宜的那条渠道是聚合渠道，可用性只有一个样本。** 「TokenPlus 优选」这条渠道的上游标识是 `oiioii`，页面记的可用性 100%（单点观测，不是统计窗口内的服务承诺）；MiniMax 官方那条渠道的可用性是空值，没采集到。按官方标价的四分之一卖，更像平台补贴拉新，不太像稳定的上游成本结构。需要卡交付时间的长片走官方直连。

**三、批量通道缺失。** TokenPlus 的 `/v1/batches` 只支持 Chat Completions 与 Embeddings，MAGI-2 的 Batch 便宜价（≈¥0.33/秒）只有 Sand.ai 直连能拿。

另外两处小差异：TokenPlus 的 H3 只挂 768P 与 2K 两档，没有 H3-Lite 与 Highspeed；页面上「视频并发限流」这项配置明确写着「当前仅保存配置，网关暂未执行项目视频并发限流」，等于批量跑没有被平台层限速保护。

## 7. 建议

**当下（能做和不能做的）**：

1. **视频路由的模型选择不动**，但加一层「去哪儿买」：H3 的 768P / 2K 与 MAGI-2 实时走 TokenPlus 活动价，MAGI-2 Batch 继续直连。这条已落进 `video-router` skill（新增 `references/tokenplus.md`）。
2. **草稿阶段改成 TokenPlus H3 768P**（¥0.125，比 H3-Lite 480P 的 ¥0.16 更便宜且更清楚），H3-Lite 降为备用——TokenPlus 不可用或活动结束时才用。
3. **每次用活动价前重新核对价格**：没有标注结束时间，促销一停就回到与官方相同的价，那时走哪边都行。
4. Kling、Vidu、PixVerse、HappyWan 先不进决策表。Vidu Q4 1080P ¥0.35 值得单独试一次成片率，它是唯一在 1080P 段比 MAGI-2 便宜的选择，但它是 Preview 版、上限只有 16 秒。

**接口通了以后怎么接**：

**落地写法（已落进 skill）**：`video-router` 新增 `references/tokenplus.md`（端点、价目表、计费差异、实测记录），SKILL.md 加一节「渠道差价」与 `TOKENPLUS_API_KEY` 环境变量；决策表本身不改，它管的仍然是选哪个模型。

**值不值得投入的判断依据**：便宜 75% 是真的，它是活动价。活动在时，一万元产出的 768P 素材从 5.6 小时涨到 22.2 小时；活动一停，这 75% 立刻归零。所以每次用之前看一眼价格页，是不会错的一步。
