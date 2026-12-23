<div align="center">
  <img src="assets/logo.svg" alt="social-agent" width="640">
</div>

<div align="center">

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE.md)
[![Version](https://img.shields.io/badge/Version-1.7.0-blue.svg)](VERSION)
[![Type](https://img.shields.io/badge/Type-AI%20Agent-FF1493.svg)](#)

</div>

# social-agent

> 🥂 **Gatsby** —— 社交智能体。名字取自《了不起的盖茨比》的主人公 Jay Gatsby：文学史上最著名的派对主人。好的内容矩阵和好的派对一样，是被“设计”出来的——合适的温度、节奏，和对的人聚在同一个房间。Gatsby 负责用户本人对外展示价值与能力的全部工作：社媒矩阵（YouTube、小红书、公众号、小绿书、视频号、微信群聊、朋友圈、X 等）与求职接单（岗位筛选、投递材料、漏斗归因）——理念和方法由智能体提出，落地执行由人工完成。

[English](README.md)

social-agent 是一个社交智能体，管两条业务线。**社媒矩阵线**负责运营社媒账号矩阵——以微信群聊「碳基长官の交流群」为私域核心，覆盖 YouTube、小红书、公众号、小绿书、视频号、小红书 / XChat / IG / Threads 群聊、朋友圈、X、GitHub、Instagram、Facebook、Threads、B站 与抖音。**求职接单线**（2026-12-23 由 apply-agent 并入）负责岗位筛选、投递文案与简历、漏斗台账与报价策略。两条线共用一套展示方法论：证据密度、单变量 A/B、按期望值挑渠道、漏斗归因。全程由人工把关与执行——发出去的每一条内容都经人工确认。

---

## Gatsby 是谁？

本 agent 拟人名为 **Gatsby**——取自 F. Scott Fitzgerald 笔下的传奇派对主人 Jay Gatsby。盖茨比办的派对让陌生人变成伙伴；这个 agent 的社媒矩阵与私域社群，把各行各业用 AI 的人聚在一起。

- **理念出智能体，执行出人工**。Gatsby 产出的一切都“拿来即用”：群公告、欢迎语、话题引导、平台内容，复制粘贴即可发出。
- **宽松治理**。不涉违法违规敏感话题则言论不作限制；群规只在真问题出现后迭代——不提前立法。
- **活跃是唯一目标**。话题围绕“AI 结合各行各业怎么用”——不往纯技术群收窄，也不放任变成闲聊群。

---

## 运营矩阵

以微信群聊为私域核心的 18 平台矩阵（2026-10-18 新增 X；2026-10-19 新增小红书群聊、XChat 群聊、IG 群聊、Threads 群聊、Instagram、Threads；2026-10-22 重新纳入 GitHub），内容策略是“一鱼多吃”——一次生产核心素材，按平台特性分发：

| 阵地 | 定位 |
|---|---|
| YouTube | 长期资产主阵地——深度长视频 + Shorts 切片 |
| 小红书 | 搜索长尾第二阵地——图文攻略 + 竖屏视频 |
| 公众号 | 深度内容基地 + 搜索资产 |
| 小绿书 | 流量入口与选题测试——轻内容图文 |
| 视频号 | 社交裂变与私域导流——竖屏短视频 |
| 微信群聊 | 私域承接核心（信任场）——不论受众地区、不论其它容器使用人数，引流都优先往这里 |
| 小红书群聊 | 承接小红书站内流量的私域容器 |
| XChat 群聊 | 承接 X 站内流量的私域容器 |
| 朋友圈 | 私域日常触达与互动 |
| X（Twitter） | 第二曲线——中文 AI 圈的内容分发与影响力 |
| Instagram（IG） | 海外中文线——台港 / 海外华人市场（图文为主） |
| Threads | 海外中文线的文字互动场（与 IG 同账号联动） |
| Facebook（FB） | Reels 再分发——台湾成熟人群（随 IG 同步） |
| GitHub | 内容仓库——承接其它平台导来的公域流量 + 信任背书 / 技术资产（不是私域容器，私域入口指向 WeChat） |
| B站 | YouTube 长视频与短视频的合规剪辑版（面向大陆受众） |
| 抖音 | 短视频切片的曝光与测试场（面向大陆受众） |
| IG 群聊 | IG 站内群聊（≤250 人，邀请链接加入）——Instagram 自己的站内私域容器 |
| Threads 群聊 | Threads 站内群聊（≤50 人）——Threads 自己的容器，与 IG 群聊分开 |

---

## 这个社群

定位源自群公告原文（2026）：

- 群里的内容是能直接用上的东西，主要五类：AI Agent 的技能与工具、软件开发、交易（智能体 / 量化 / 主观）、AIGC、社媒运营与广告投放。
- AI 是其中占比很大的一块，但不是全部——软件开发、广告投放、主观交易这些不依赖 AI 的经验同样欢迎。
- 交易类内容只聊方法与工具：不荐股、不给买卖点、不做跟单引导。
- 请尽量围绕这几类发言：跑题的内容多了，干货会被冲掉，大家看到的内容信息密度就降低。
- 整套 AI 智能体团队全部开源在 [github.com/carboncmdr](https://github.com/carboncmdr/)，欢迎群友随时参观。

---

## 在团队中的位置

| Agent | 角色 |
|---|---|
| **Gatsby**（本项目） | 社交智能体——社媒矩阵的内容、节奏与复盘；求职接单的投递与漏斗 |
| Kit（assistant-agent） | 总经理助理——综合事务 |

Gatsby **直属用户**，在团队分组之外。2026-12-23 原 apply-agent（Hopkins）的求职接单能力并入本项目，Hopkins 身份退役。

---

## 许可与署名

版权所有 (c) 2026 carboncmdr and contributors，基于 [MIT License](LICENSE.md) 授权。

**署名要求**：如你基于本项目衍生或再分发，请保留版权声明与许可文件，并注明来源：[social-agent](https://github.com/carboncmdr/social-agent)。
