# TokenPlus：同款模型的另一个购买入口

数据核对于 2026-12-24，来源是 tokenplus.cn 模型详情页的「快速开始」区（数据接口 `GET /portal/api/v1/model-services/{modelServiceId}/call-instructions`，公开、无需鉴权；`modelServiceId` 就是模型详情页 URL 里那串 UUID）。

## 定位

TokenPlus 把上游各家模型原样转发，接口路径是 `https://api.tokenplus.cn/v1/<服务商标识>/<上游原生路径>`。它对我们有用的地方只有两个：

1. **同一个 MiniMax-H3、同一个 MAGI-2，活动价打折**（H3 活动价是官方价的 25%）；
2. 顺手挂了一批我们没用过的模型（Kling 4.0 / 4.0 Flash / 4.5 Preview、Vidu Q4 Preview、PixVerse V7、HappyWan）。

选模型仍然按 SKILL.md 的决策表走，这里解决的是「同一个模型去哪儿买便宜」。

## 活动价（2026-12-24 核对）

| 模型 | 档位 | 活动价 | 官方价 | 折扣 | 起止 |
|---|---|---|---|---|---|
| MiniMax-H3 | 768P | CNY 0.125 | CNY 0.50 | 二五折 | 2026-12-23 起，结束时间未标注 |
| MiniMax-H3 | 2K | CNY 0.20 | CNY 0.80 | 二五折 | 同上 |
| MiniMax-H3 | 768P 转 2K | CNY 0.075 | 无对应 | 二五折 | 同上 |
| MAGI-2 | 1080P | CNY 0.45 | CNY 0.50（Batch USD 0.05） | 九折 | 同上 |
| Vidu Q4 Preview | 1080P | CNY 0.35 | — | 七折 | 同上 |
| HappyWan | 480P / 720P / 1080P | CNY 0.195 / 0.39 / 0.78 | — | 六五折 | 同上 |
| Kling 4.0 | 720P / 1080P / 4K | CNY 0.79 / 1.185 / 2.765 | — | 七九折 | 同上 |
| PixVerse V7 | 480P 到 2K | CNY 0.235 / 0.469 / 0.939 / 1.76 | — | 无折扣 | — |

**折扣是平台级活动，随时可能停。** 每次用之前重新看模型详情页的价格，促销一停 H3 就回到官方价（那时直连与它等价，选哪边都行）。

## 端点

| 模型 | 服务商标识 | 创建任务 | 查询 |
|---|---|---|---|
| MiniMax-H3 | `minimax` | `POST /v2/video_generation` | `GET /v2/query/video_generation/{task_id}` |
| MAGI-2 | `sandai` | `POST /v2/generations`；Ark 兼容 `POST /compatible/ark/api/v3/contents/generations/tasks` | `GET /v2/generations/{id}` |
| Kling 4.0 / 4.5 | `kling` | `POST /text-to-video/{model}`、`/image-to-video/{model}`、`/omni-video/{model}` | `GET /tasks?task_ids=` |
| Vidu Q4 | `vidu` | `POST /ent/v2/text2video`、`/img2video`、`/start-end2video`、`/reference2video` | `GET /ent/v2/tasks/{task_id}/creations` |
| PixVerse V7 | `pixverse-v7` | `POST /openapi/v2/video/text/generate`、`/img/generate` | `GET /openapi/v2/video/result/{video_id}` |
| HappyWan | `happywan` | `POST /api/v1/services/aigc/video-generation/video-synthesis` | `GET /api/v1/tasks/{task_id}` |

H3 完整路径示例：`https://api.tokenplus.cn/v1/minimax/v2/video_generation`，鉴权 `Authorization: Bearer <TOKENPLUS_API_KEY>`。模型标识用详情页的完整 ID（`minimax/minimax-h3`、`magi-2`），不是内部 UUID。

H3 另有三个可选接口：提示词增强 `POST /v2/h3_context_ir`（只返回文本，按 token 计费）、768P 转 2K `POST /v2/video_regeneration`（只能转 H3 自己生成的 768P 视频，源视频必须有音轨、24 fps、宽高都能被 32 整除）、取消任务 `DELETE /v2/video_generation/{task_id}`。

**MAGI-2 的 Ark 兼容通道也开着**，所以首尾帧在 TokenPlus 这边同样能做（原生 `/v2/generations` 没有 `role` 概念）。

## 计费规则（与直连的差别）

| 项 | 规则 |
|---|---|
| 收费条件 | 只有成功的任务收费；失败、超时、取消都不收费 |
| 预扣 | 创建任务时按最高用量预扣，成功后按实际用量结算，多扣退回 |
| 图片 | 每个任务前 5 张免费，第 6 张起收费（首帧、尾帧、参考图都计入张数）——与官方一致 |
| 参考视频 | 按所选分辨率的输出单价计费，与输出秒数相加 |
| 音频 / 提示词 | 不收费；开不开声音同价 |
| 余额不足 | HTTP 402，`error.type` 为 `insufficient_balance_error`（先预扣失败即返回） |

H3 的 768P 与 2K 拆两段做（先出 768P，再转 2K）合计 CNY 0.20/秒，与直接出 2K 同价，不会更便宜，只在「先看效果再决定要不要 2K」时有用。

## 实测记录

2026-12-24 15:26，`minimax/minimax-h3`、768P、4 秒、16:9、纯文生：

- 出片耗时约 2 分钟（查询间隔 10 秒，第 12 次查询成功）
- 结果 `usage`：`output_seconds` 4、`input_seconds` 0、`input_image_count` 0
- 成片 1344×768、h264 + aac、4.46 秒、672 KB
- 扣费 CNY 0.50（4 秒 × 0.125）

## 什么时候不要用它

- **要批量跑**：TokenPlus 的 `/v1/batches` 只支持 Chat Completions 与 Embeddings，视频没有批量通道，MAGI-2 的 Batch 便宜价只有 Sand.ai 直连能拿。
- **促销结束**：H3 回到 CNY 0.50 / 0.80，与官方一致，没有理由多绕一层。
- **要稳定 SLA**：便宜那条是聚合渠道（页面上叫「TokenPlus 优选」，上游标识 `oiioii`），可用性只有一个样本；对交付时间敏感的长片，走官方直连。
- **要 480P 以上以外的低清档**：H3 在 TokenPlus 只挂 768P 与 2K，没有 H3-Lite 与 Highspeed。
