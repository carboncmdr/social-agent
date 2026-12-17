# Qwen-Image（阿里百炼）

数据抓取于 2026-12-12。来源：阿里云百炼模型列表与图像生成文档、Qwen Cloud 模型页、Qwen-Image 开源仓库。价格会变，用前核对百炼控制台。

## 端点

| 用途 | 请求 |
|---|---|
| 同步生成与编辑 | `POST https://dashscope.aliyuncs.com/api/v1/services/aigc/multimodal-generation/generation` |
| 鉴权 | `Authorization: Bearer $DASHSCOPE_API_KEY` |
| 百炼控制台 | `https://bailian.console.aliyun.com` |
| 充值 | `https://usercenter2.aliyun.com/finance/recharge` |

同步接口，秒级返回。文生图与编辑共用同一端点，**编辑靠 `image_urls` 参数区分**，不需要另换接口。

## 模型

| 模型 | 用途 | 每张 |
|---|---|---|
| `qwen-image-3.0-pro` | 复杂版面、小字、精细细节 | ¥0.27（USD 0.04） |
| `qwen-image-3.0` | 通用生成与编辑、批量产出 | ¥0.20（USD 0.03） |
| `qwen-image-2.0-pro`（百炼在售） | 上一代满血版 | ¥0.50 |
| `qwen-image-2.0`（百炼在售） | 上一代加速版 | ¥0.20 |

新旧两代在部分区域并行售卖，下单前看清用的是哪个 ID。

## 请求参数

```json
{
  "model": "qwen-image-3.0-pro",
  "input": {
    "messages": [
      {"role": "user", "content": [{"text": "提示词"}]}
    ]
  },
  "parameters": {
    "size": "2048*2048",
    "negative_prompt": "低分辨率，肢体畸形，文字模糊",
    "prompt_extend": true,
    "watermark": false,
    "n": 1
  }
}
```

| 字段 | 说明 |
|---|---|
| `size` | `宽*高`，2.0 系列支持 512×512 到 2048×2048 |
| `image_urls` | 编辑时传参考图，1 到 3 张（3.0 系列） |
| `prompt_extend` | 提示词智能改写，默认 true；要精确控制时关掉 |
| `watermark` | 默认 false，**与 Seedream 相反**，不用额外关 |
| `n` | 部分版本支持 1 到 6 |

推荐尺寸：2K 方图 `2048*2048`、横版 `2688*1536`、竖版 `1536*2688`、4:3 `2368*1728`、3:4 `1728*2368`。

## 能力特点

这是它和 Seedream 拉开差距的地方：

- **图内文字**：支持约 4.5K token 长指令、低至 10px 小字、12 种语言与 20 多种字体。中文多行版面是它的强项
- **复杂版面**：报纸、论文、信息图、UI 界面、公式与手写批注
- **编辑**：1 到 3 张参考图，改背景、换风格、保留主体

代价：通用美学不如 Seedream 讨喜，榜单分数低约 57 分。

## 响应

```json
{
  "output": {
    "choices": [
      {"message": {"content": [{"image": "https://..."}]}}
    ]
  },
  "usage": {"image_count": 1, "width": 2048, "height": 2048}
}
```

图片 URL 有效期 24 小时，及时下载。

## 开源与自托管

Qwen-Image 系列开放权重（Apache 2.0），包括 2.1 与编辑版：

- 权重在 Hugging Face 与 ModelScope，ID 形如 `Qwen/Qwen-Image-2.1`
- 满血 BF16 约 30GB 权重，推理逼近 30GB 显存；FP8 约 24GB，GGUF Q4 约 11GB
- 用 DiffSynth 的低显存路径，8GB 显存也能跑，代价是速度
- ComfyUI 已原生支持，社区有蒸馏版与 LoRA

租一张 32GB 云卡约 ¥1.6/小时，一小时能出上百张，单张成本压到几分钱。月产 500 张以下不划算，因为要自己拉权重、调环境、扛 OOM。

## 错误

| 现象 | 含义 | 处理 |
|---|---|---|
| `Arrearage` | 账户欠费 | 按余额不足处理，暂停报告 |
| `InvalidApiKey` | key 无效 | 检查 `DASHSCOPE_API_KEY` |
| 限流 | 并发超限 | 退避重试，异步接口默认 RPS 20 |
| 尺寸错误 | 像素或比例超范围 | 按推荐尺寸改 |
