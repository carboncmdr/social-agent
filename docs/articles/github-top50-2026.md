# 2026 年 GitHub 最火的 50 个开源项目：AI Agent 占了 40 个

> **视频来源**：技术爬爬虾 TechShrimp 的视频《盘点 2026 年 GitHub 最火的 50 大开源项目，附实机演示和个人点评》（2026-12-28，时长约 43 分钟）
> **榜单口径**：2026 年度 GitHub Star 增量榜，不是历史累计 Star
> **数据快照**：Star、Fork、语言等仓库数据取自 2026-12-29 的 GitHub API
> **整理方式**：按视频顺序逐条整理视频里的介绍、演示与作者点评，每项配一张项目卡片（卡片上的 Star 数是累计值，小标题里的「年度新增」是视频口径的 2026 年增量）

作者在开头给了一句总结：如果用一个关键词代表今年的榜单，那就是 AI Agent。前 50 名里有 40 个和 Agent 相关，占比 80%；只看前 20 名，全部和 Agent 相关。

下面的顺序就是榜单顺序，从第 1 名到第 50 名。

---

## 01｜REA：让 Agent 在没有源码时逆向分析软件

![REA](img/github-top50/01-morluto-rea.png)

全称 Reverse Engineer Anything，一个逆向工程工具箱，[morluto/rea](https://github.com/morluto/rea)。它把 IDA、Jadx、Hopper 这类逆向工具集成到一起，通过 MCP 协议统一给 AI Agent 调用：没有源代码，也能逆向分析软件、搞懂实现原理，甚至照着复刻一个。年度新增 51 万 Star，拿下第一。

视频里用 `npx rea agents setup` 把技能装进 Agent，再选一个正在用的 Agent（作者建议选 DeepSeek Harness，海外模型有可能拒绝这类工作）。演示是把作者月初做过的一个“离家提醒 App”丢给 AI 分析，AI 判断自己有把握做到九成相似。

## 02｜OpenClaw：今年 Agent 热潮的引爆点

![OpenClaw](img/github-top50/02-openclaw-openclaw.png)

年度新增 39 万 Star，[openclaw/openclaw](https://github.com/openclaw/openclaw)。爆火有三个原因：接入二十多种即时通信软件，把 Agent 从命令行变成随手能用的 AI 助理；有心跳机制、定时任务和长期记忆，从被动接受指令变成主动响应；开源社区共建加上 Skill 生态，让普通人第一次体会到拥有一个 24 小时工作的 AI 员工。

作者的点评很直接：站在 2026 年底回看，这个项目已经急速衰败。原因是创始人完全不审核 AI 提交的代码，功能无限膨胀，Bug 众多，最后难以维护；8 月做过一次史诗级重构，也没回到当年的热度。各家大厂已经下场做自己的 Personal Agent，OpenClaw 没成为最后的赢家，但依然是今年最有历史意义的开源项目之一。

## 03｜Matt Pocock 的 Skills：把编程经验做成可组合的 Skill

![Matt Pocock Skills](img/github-top50/03-mattpocock-skills.png)

年度新增 35 万 Star，[mattpocock/skills](https://github.com/mattpocock/skills)。作者 Matt Pocock 是 TypeScript 领域的知名开发者、Total TypeScript 创始人。

仓库里最出圈的是 Grilling（也叫 GrillMe）：让 AI 反过来不停拷问你，把需求和技术方案彻底对齐。视频用“离家时提醒我预设事项”的 App 做例子，Codex 问了 25 个问题，还自己定出用断开家庭 WiFi 作为离家线索的实现方案。作者评价：这个技能把软件设计的问答题变成了选择题。同仓库还有 2Spec（把长篇讨论提炼成规格文档）、To Ticket（按垂直切片拆成能独立完成的任务）、Retro（复盘一次编程会话并改进开发环境）等。

## 04｜Superpowers：把整套软件开发流程搬进 Agent

![Superpowers](img/github-top50/04-obra-superpowers.png)

年度新增 33 万 Star，[obra/superpowers](https://github.com/obra/superpowers)。它是一套完整的软件工程方法论，装在 Agent 上之后不用记任何 Skill 的名字，AI 会按当前开发阶段自动调用：头脑风暴、写计划、开 worktree、测试驱动开发、Review、收尾。

争议也来自这里。不少人批评它流程繁琐、耗 Token 多，外网有资深程序员表示已经卸载。作者的用法是平常只用 Matt 的 Skill，不用 Superpowers：流程太复杂，给 AI 的约束太多。大模型本身在进化，很多复杂技巧已经内化成 AI 的基本功，值不值得用要按项目自己试。

## 05｜ECC：会持续学习的 Agent 性能优化系统

![ECC](img/github-top50/05-affaan-m-ecc.png)

年度新增 33 万 Star，[affaan-m/ECC](https://github.com/affaan-m/ECC)。原名 Everything Claude Code，作者是 Anthropic 黑客松冠军，把自己长期用 Claude Code 攒下的配置全部开源：Skills、Agent、Hook、Rules 等等，后来发展成一套 Agent 性能优化系统，也支持 Codex、OpenCode、Cursor 等工具。

最有意思的是持续学习：通过 Hook 记录 AI 日常工作中的操作，提炼重复出现的行为模式，作者称之为 Instinct（本能）；重复次数越多，置信度越高；最后用 `/evolve` 命令把多条相关本能聚合成一个 Skill。安装走引导脚本，视频里选全局安装加标准模式。

## 06｜DeepSeek Harness：一切皆插件

![DeepSeek Harness](img/github-top50/06-deepseek-ai-deepseek-harness.png)

年度新增 30 万 Star，[deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness)。Harness 原意是马具，如果大模型是一匹马，Harness 就是驾驭这匹马的整套装备。DeepSeek Harness 的核心理念是“一切皆插件”，连 Agent 自身的核心运行逻辑都是插件。

它有个“创造模式”，可以让 AI 给自己开发插件：官方演示里说一句“做个下班倒计时”，就做出一个小窗口。现在已经有完整的桌面客户端，登录 DeepSeek 开放平台、做完简单配置就能用；插件市场里的插件（比如侧边聊天 Sidebar）搜一下装一下就行。

## 07｜Hermes Agent：会自己长技能的 Agent

![Hermes Agent](img/github-top50/07-nousresearch-hermes-agent.png)

年度新增 28 万 Star，[NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent)。上半年它是 OpenClaw 最强的竞争对手，即时通信、定时任务、长期记忆都有。最大的卖点是自动进化，官方口号 the agent that grows with you：完成复杂任务、多次试错、甚至被你纠正之后，它会把经验总结成 Skill，之后不断修改完善；后台还会定期合并重复的 Skill、归档不用的。

槽点也在这里。用久了 Skill 和记忆越积越多，无关信息占据上下文，Token 消耗变高，AI 可能越用越笨。作者的选择是基本不用长期记忆类 Agent，只给 AI 保留最必要的文档和记忆，及时删掉过时的部分。

## 08｜Karpathy Skills：60 行的 CLAUDE.md

![Karpathy Skills](img/github-top50/08-multica-ai-andrej-karpathy-skills.png)

年度新增 24 万 Star，[multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills)。来源是 Andrej Karpathy 年初在 X 上发的 AI 编程体验长文，有人把它总结成一份 60 多行的 Markdown，里面是四条 AI 编程规则：

1. 先思考再编码，需求不明确就主动问，不许脑补；
2. 简单至上，能 50 行解决就别写 200 行；
3. 外科手术式修改，每行改动都能追溯到原始需求；
4. 目标驱动执行，把需求转成可验证的目标。

## 09｜Ponytail：让 AI 像老油条程序员一样思考

![Ponytail](img/github-top50/09-dietrichgebert-ponytail.png)

年度新增 22 万 Star，[DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail)。作者虚构了一个公司里扎马尾辫的老油条程序员，核心理念是让 AI 像他那样思考：写代码之前先过六层拷问，看能不能用最小工作量解决，实在没辙才动手。

官方案例是做一个日期选择器：没有 Ponytail 时，Agent 会装一个日期选择器库，或者手写整套日历；有 Ponytail 之后，Agent 直接复用项目已有的输入框组件，配上浏览器原生的日期选择功能，几行代码解决。

## 10｜Orca：一个界面管好所有 Agent

![Orca](img/github-top50/10-stablyai-orca.png)

年度新增 21 万 Star，[stablyai/orca](https://github.com/stablyai/orca)。开源的多 Agent 管理工具，把 Claude Code、Codex、Gemini CLI 等整合进同一个图形界面，直接用已有订阅；支持用 worktree 让多个 Agent 并行开发，还能用手机 App 远程操控电脑上的 Agent。

新出的 Orca Bots 把各种 Agent 变成有独立身份、长期记忆和定时任务的“AI 员工”，甚至能把多个 Bot 拉进同一个群聊协同。作者的看法：多 Bot 开会讨论是伪需求，容易丢上下文又浪费 Token；Orca 对他的价值是一个界面集中管理多个 Agent，让擅长文案的模型写文案、擅长视频的模型剪视频。

## 11｜Claw Code：一次源码泄露催生的项目

![Claw Code](img/github-top50/11-ultraworkers-claw-code.png)

年度新增 19.5 万 Star，[ultraworkers/claw-code](https://github.com/ultraworkers/claw-code)。今年 3 月 31 日，Anthropic 发布 Claude Code 新版本时不小心把调试用的 SourceMap 一起打包发到了 npm 上，51 万行 TypeScript 源码泄露。一位韩国开发者第一时间把代码传到 GitHub，随后为了规避版权风险用 Rust 重写了一遍。项目一天破 10 万 Star，创下当时最快纪录。

它的价值是让全世界的开发者都有机会研究当年最顶尖的 Agent 工具是怎么实现的。

## 12｜OpenCode：模型自由的开源编程 Agent

![OpenCode](img/github-top50/12-anomalyco-opencode.png)

年度新增 19 万 Star，[anomalyco/opencode](https://github.com/anomalyco/opencode)。最成功的开源 AI 编程工具之一，早期可以理解为开源版 Claude Code。最大优势是模型自由，支持 200 多家模型供应商，包括各种国产大模型和本地部署的模型。

今年 2 月推出订阅服务 OpenCode Go，提供 DeepSeek、GLM、MiniMax 等主流开源模型，订阅还能接进其他 Agent 里用。下半年发布 2.0 版本，统一终端、桌面端和网页端的底层服务，还出了手机客户端；最近抛弃 Electron，用 Rust 重做了原生桌面客户端。

## 13｜Anthropic Skills：Skill 标准的祖师爷

![Anthropic Skills](img/github-top50/13-anthropics-skills.png)

年度新增 18 万 Star，[anthropics/skills](https://github.com/anthropics/skills)。去年 10 月 Anthropic 首次推出 Agent Skill，12 月发布为开放标准，现在几乎所有 Agent 平台都支持，全球累计发布几百万个 Skill、安装几十亿次。

仓库收录的是 Claude 官方在用的 Skill：Word、Excel、PPT、PDF，还有前端设计、网页测试、MCP 开发等。作者点评：仓库一年多没更新了，参考价值大于使用价值，看它主要是学一个标准 Skill 该怎么写。

## 14｜Agency Agents：一整个公司的 AI 员工

![Agency Agents](img/github-top50/14-msitarzewski-agency-agents.png)

年度新增 17.7 万 Star，[msitarzewski/agency-agents](https://github.com/msitarzewski/agency-agents)。按一家公司的组织架构设计了 200 多个职业的 AI Agent：产品经理、前端工程师、后端工程师、UI 设计师、市场营销……每个 Agent 是一份独立的 Markdown 文件，写清楚性格特点、专业能力、工作流程，甚至还有考核标准。

作者的态度：这又把人类公司的跨部门沟通问题带回了 Agent，所以不展开讲。

## 15｜UI UX Pro Max：治 AI 网页千篇一律

![UI UX Pro Max](img/github-top50/15-nextlevelbuilder-ui-ux-pro-max-skill.png)

年度新增 16.5 万 Star，[nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)。今年很火的前端设计 Skill，解决 AI 生成网页千篇一律、AI 味太浓的问题。核心是一套设计数据库：80 多种可搜索的 UI 风格、194 套配色、74 种字体组合，还有针对 194 种产品类型的定制规则。2.0 版本加了 Design System Generator（设计系统生成器）。

演示里让 Agent 做一个宠物洗护店网页，搜索引擎推荐了 Soft UI Evolution 风格和对应配色，做出来的页面和预约界面都挺像样。

## 16｜Graphify：把代码仓库变成知识图谱

![Graphify](img/github-top50/16-graphify-labs-graphify.png)

年度新增 16.4 万 Star，[Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify)。大项目每次开新对话，AI 都要重新读一遍源码才能搞懂结构，项目越大越费时间和 Token。Graphify 用 tree-sitter 在本地解析抽象语法树（AST），这一步不消耗大模型；再把文档、PDF、图片、视频也整合进图谱。之后 AI 想查某个接口调了哪些方法、改某个组件影响哪些模块，直接查图。

视频里在 Codex 里输入 `$graphify .` 生成整个代码库的知识图谱，打开就是一个可交互的地图，能看到模块之间的依赖关系。

## 17｜CC Switch：一键切换各家模型供应商

![CC Switch](img/github-top50/17-farion1231-cc-switch.png)

年度新增 15.6 万 Star，[farion1231/cc-switch](https://github.com/farion1231/cc-switch)。统一管理各家模型供应商的 API Key 和接口，支持 Claude Code、Codex、OpenCode、DeepSeek Harness 等十几款 Agent，点一下就能切换模型；还能管理 MCP、看历史会话、统计 Token 消耗和费用。

最实用的是本地代理：可以在不同模型之间转换 API 协议，用 Claude Code 调 GPT、用 Codex 调 Claude 都行。视频演示了 Codex 额度用完后一键切到 DeepSeek 顶一阵，额度恢复再切回来。

## 18｜Firecrawl：给 Agent 用的爬虫

![Firecrawl](img/github-top50/18-firecrawl-firecrawl.png)

年度新增 15.4 万 Star，[firecrawl/firecrawl](https://github.com/firecrawl/firecrawl)。网页底层是大量 HTML，导航栏、广告和无关信息直接塞给大模型很费 Token；Firecrawl 抽取网页核心内容并转成 Markdown。今年推出 Alexandria 图书库，接入大量专业数据供应商，可以查上市公司财报、商品价格、学术论文、航班信息，从一个爬虫变成 Agent 的数据基础设施。

视频演示：用它把本期的年度排行榜导出成 Markdown 表格，再用它搜索并汇总关于 Orca 的中文评价，最后聚合成一篇文档。

## 19｜awesome-design-md：上百个品牌的 DESIGN.md

![awesome-design-md](img/github-top50/19-voltagent-awesome-design-md.png)

年度新增 14.7 万 Star，[VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md)。以 Awesome 开头的资源合集项目，这个收集的是 DESIGN.md：一个 Markdown 文件告诉 AI 这个项目的界面该长什么样。仓库整理了苹果、特斯拉、Notion、Spotify、Stripe 等上百个知名品牌的网站，把它们的配色、字体、按钮样式、页面布局规则提取出来做成文件。

演示里复制一份苹果风格的 DESIGN.md 给 Agent，说一句“基于这个设计做一个苹果风格的个人作品集页面”，很快就做完了。

## 20｜gstack：Y Combinator 总裁的编程工作流

![gstack](img/github-top50/20-garrytan-gstack.png)

年度新增 14.6 万 Star，[garrytan/gstack](https://github.com/garrytan/gstack)。作者 Garry Tan 是 Y Combinator 的总裁兼 CEO，他把自己日常用 Claude Code 做开发的整套工作流开源了：Office Hours 让 AI 扮演创业导师反复质疑你的产品创意；Plan CEO Review 站 CEO 角度重审产品方案；Plan ENG Review 站工程师角度审查技术架构、数据流、边界条件和测试方法。

作者还定期做对照实验：同模型、同任务，比较装和不装 Skill 的效果，不如直接跟 AI 对话就把这个 Skill 删掉。

## 21｜Awesome：收藏夹的收藏夹

![Awesome](img/github-top50/21-sindresorhus-awesome.png)

年度新增 13.8 万 Star，[sindresorhus/awesome](https://github.com/sindresorhus/awesome)。GitHub 上最经典的那类项目：收集各个领域的 Awesome 清单并按领域整理。想学 Java 能找到 Awesome Java，里面是框架、工具和学习资料；除了编程，还收录小说、美食、播客、智能家居等各种资源。

## 22｜VoiceStudio：本地的 ElevenLabs

![VoiceStudio](img/github-top50/22-debpalash-voicestudio.png)

年度新增 13.4 万 Star，[debpalash/VoiceStudio](https://github.com/debpalash/VoiceStudio)。开源的本地语音工作室：声音克隆、声音设计、语音转文字、视频翻译配音、人声分离、有声书制作。本身是一个聚合型工具，默认引擎是 k2-fsa 的 OmniVoice，模型管理页里还有几十款引擎和模型，按自己的电脑配置自由下载，核心功能都能在本机免费跑。

演示里上传一段录音克隆声音，再输入一段文字让新声音读出来，效果相当自然。

## 23｜Taste Skill：让 AI 有审美

![Taste Skill](img/github-top50/23-leonxlnx-taste-skill.png)

年度新增 13.3 万 Star，[Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill)。Taste 是审美品味的意思。和 UI UX Pro Max 相比，它更强调艺术指导和视觉创意：设计之前先研究行业里的优秀网站，分析你提供的图片、字体甚至视频素材，再决定页面布局、配色和视觉重心；做完之后会打开浏览器，在不同屏幕尺寸下检查实际渲染效果，并按截图继续改。

## 24｜Impeccable：把“加点高级感”变成具体指令

![Impeccable](img/github-top50/24-pbakaus-impeccable.png)

年度新增 13 万 Star，[pbakaus/impeccable](https://github.com/pbakaus/impeccable)。很多人用 AI 做网页时说不清哪里不好看，只能说“优化一下 UI，加一点高级感”。装了 Impeccable 就能用具体指令：critique 让 AI 站设计师角度点评页面并列出问题，bolder 让设计更大胆，quieter 降低视觉干扰更克制，distill 删掉多余元素。

项目还带一个 AI 味检测工具，用 63 条确定性规则扫描前端代码里典型的 AI 设计痕迹。

## 25｜Caveman：压缩上下文，省 Token

![Caveman](img/github-top50/25-juliusbrussee-caveman.png)

年度新增 12.9 万 Star，[JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman)。最初的想法很直白：让 AI 像原始人一样说话，省 Token。后来功能越做越多，现在还提供本地代理，在日志、JSON、代码 diff、测试结果发给大模型之前过滤掉无关信息，减少输入 Token。

作者的态度：让 AI 说原始人话没什么意义，他不介意 AI 多聊几句；过滤输入这个功能确实有用，做好非常有潜力。

## 26｜Pi：极简主义 Agent

![Pi](img/github-top50/26-earendil-works-pi.png)

年度新增 12.8 万 Star，[earendil-works/pi](https://github.com/earendil-works/pi)。极简的开源 Agent：只有四个基础工具，系统提示词约 1000 Token。在 Pi 里说一句“你好”只上传 1100 Token，占上下文的千分之四；同样的招呼在 Codex 里要 18000 Token，白白占掉 7% 的上下文窗口。

作者评价：极致精简带来效率，Pi 完成编程任务比别的 Coding Agent 快 1.5 到 2 倍，成本也低不少。他 8 月做过一期 Pi 的上手教程，到年底依然认为 Pi 是最好的开源 Agent。

## 27｜Build Your Own X：从零手搓一切

![Build Your Own X](img/github-top50/27-codecrafters-io-build-your-own-x.png)

年度新增 12.7 万 Star，[codecrafters-io/build-your-own-x](https://github.com/codecrafters-io/build-your-own-x)。老牌教程合集，收集从零实现各种技术的分步指南：从零写一个 Redis、Docker、操作系统、编译器、搜索引擎，甚至一个大语言模型；今年还收录了从零写一个 Coding Agent 的教程。

## 28｜Addy Osmani 的 Agent Skills：大厂工程师的流程

![Addy Osmani 的 Agent Skills](img/github-top50/28-addyosmani-agent-skills.png)

年度新增 12.6 万 Star，[addyosmani/agent-skills](https://github.com/addyosmani/agent-skills)。作者在前端领域做了 14 年，目前在 Anthropic 参与 Claude Code 的开发。这套 Skills 把他多年积累的工程经验做成 Agent 能照着走的流程：从需求打磨、规划、实现、测试调试、审查门禁到上线，每个阶段都有对应的技能和质量检查。

## 29｜public-apis：免费 API 大全

![public-apis](img/github-top50/29-public-apis-public-apis.png)

年度新增 12.4 万 Star，[public-apis/public-apis](https://github.com/public-apis/public-apis)。经典资源集合，收录各领域公开免费的 API：天气、地图、金融、体育、新闻、影视、音乐、图书、动物……里面有不少有意思的接口，比如每次访问随机返回一张狗的图片、随机给出一条猫咪冷知识。以前是给程序员练手用，现在也可以拿来练 AI 编程。

## 30｜Paperclip：如果 OpenClaw 是员工，它就是公司

![Paperclip](img/github-top50/30-paperclipai-paperclip.png)

年度新增 12.4 万 Star，[paperclipai/paperclip](https://github.com/paperclipai/paperclip)。宣传语是“如果 OpenClaw 是一个员工，Paperclip 就是一家公司”。开源的多 Agent 管理平台，把 OpenClaw、Claude Code、Codex、Cursor 等 Agent 接进同一家“公司”，在里面派目标、看进度、管预算。

作者的看法：多 Bot 模拟公司开会是伪需求，所以这个项目他觉得没多大意思。

## 31｜Agent Reach：给 Agent 补上联网能力

![Agent Reach](img/github-top50/31-panniantong-agent-reach.png)

年度新增 12.3 万 Star，[Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach)。不少网站（尤其国内社交平台）Agent 访问不了，或者只能搜到标题、看不到内容。Agent Reach 整合了各平台的数据获取工具，安装只要把一句话发给 Agent，配置由 Agent 自己完成，个别平台需要手动扫码登录。

## 32｜MarkItDown：万物转 Markdown

![MarkItDown](img/github-top50/32-microsoft-markitdown.png)

年度新增 12.1 万 Star，[microsoft/markitdown](https://github.com/microsoft/markitdown)。微软开源的文件转换工具，把 Word、Excel、PPT、PDF 甚至 ZIP 压缩包转成 Markdown，转换时尽量保留标题、列表、表格、链接等结构。装好 Python 后一句命令安装、一行命令转换，适合把文档喂给大模型或搭本地知识库。

## 33｜Claude-Mem：给编程 Agent 加长期记忆

![Claude-Mem](img/github-top50/33-thedotmack-claude-mem.png)

年度新增 11.5 万 Star，[thedotmack/claude-mem](https://github.com/thedotmack/claude-mem)。它在后台跑另一个 Agent，专门记录主 Agent 的工作过程，把解决的问题、做过的技术决策压缩成长期记忆，下次会话按需取出。作者的点评：Claude Code 现在已有自带的记忆功能，这个项目的必要性小了很多；不过它已经支持 Codex、Cursor、OpenCode、Hermes 等十几款 Agent。

## 34｜Archify：让 AI 自动画架构图

![Archify](img/github-top50/34-tt-a1i-archify.png)

年度新增 11.3 万 Star，[tt-a1i/archify](https://github.com/tt-a1i/archify)。接手一个十几万行代码的老项目，可以让 Archify 分析整个代码仓库，生成一张可交互的系统架构图；除了架构图，还支持流程图、时序图、时间线等 10 种图表。新版本加了“架构诊断”，能找出循环依赖、模块耦合、复杂度偏高、违反分层架构等问题并标在图上。产物是一个独立 HTML 文件，浏览器打开就能看。

## 35｜Open Design：开源的 AI 设计工作台

![Open Design](img/github-top50/35-nexu-io-open-design.png)

年度新增 11.3 万 Star，[nexu-io/open-design](https://github.com/nexu-io/open-design)。前面介绍了不少设计类 Skill，Open Design 更进一步，给这些 Agent 提供一个专门做设计的图形界面：接入本地的 Claude Code、Codex 等 Agent，用自然语言生成网页、App 原型、数据看板、PPT；还能管理设计规范、品牌素材和设计类 Skill，实时预览生成的页面，分享设计稿给团队收反馈再交给 AI 改。

## 36｜HyperFrames：用写网页的方式做视频

![HyperFrames](img/github-top50/36-heygen-com-hyperframes.png)

年度新增 11.2 万 Star，[heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)。核心理念是写 HTML、用代码渲染视频。相比扩散模型生成视频，这种方式在文字排版、数据可视化、技术原理讲解这类场景有优势：每个数字、每个元素位置、每段动画的时间都能用代码精确控制。

作者表示自己没用 HyperFrames 也没用 Remotion，改成了让 Claude 手写一个框架来适配自己的工作流。

## 37｜Claude Code：本体没开源，这个仓库是信息中心

![Claude Code](img/github-top50/37-anthropics-claude-code.png)

年度新增 11.2 万 Star，[anthropics/claude-code](https://github.com/anthropics/claude-code)。Claude Code 本体没有开源，这个仓库主要发布更新日志、提供使用说明、收集用户反馈。作者在视频里提到，闭源 Agent 里做得最好的桌面客户端就是 Claude Code。

## 38｜T3 Code：换一台设备接着干

![T3 Code](img/github-top50/38-pingdotgg-t3code.png)

年度新增 10.9 万 Star，[pingdotgg/t3code](https://github.com/pingdotgg/t3code)。又一个多 Agent 管理工具，和 Orca 很像：把 Claude Code、Codex、OpenCode、Pi 等整合进同一个图形界面，支持用 git worktree 并行开发，也有手机端：出门后随时掏出手机看进度、发指令，代码和 Agent 依然跑在家里的电脑上。

## 39｜RuView：用 WiFi 信号隔墙感知

![RuView](img/github-top50/39-ruvnet-ruview.png)

年度新增 10.6 万 Star，[ruvnet/RuView](https://github.com/ruvnet/RuView)。项目宣称能把普通 WiFi 信号变成空间感知系统：检测房间里有没有人、测呼吸和心率、追踪移动，隔墙也行，不用摄像头也不用穿戴设备。

视频的点评：这个项目今年遭遇了多轮打假，作者自己也承认宣传的很多功能根本没有实现。

## 40｜MoneyPrinterTurbo：一键批量生产短视频

![MoneyPrinterTurbo](img/github-top50/40-harry0703-moneyprinterturbo.png)

年度新增 10.4 万 Star，[harry0703/MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo)。名字直译是“超级印钞机”。给它一个主题或关键词，自动生成视频脚本、匹配素材、生成字幕和背景音乐，合成高清短视频，适合批量产出。

## 41｜autoresearch：让 AI 自己做科研

![autoresearch](img/github-top50/41-karpathy-autoresearch.png)

年度新增 10.3 万 Star，[karpathy/autoresearch](https://github.com/karpathy/autoresearch)。Karpathy 的项目：给 AI Agent 一个单卡训练环境，让它自己改训练代码，每轮训练 5 分钟，效果好就保留改动、变差就回滚，然后继续下一轮。一觉醒来，可能已经跑完上百次实验。

## 42｜Scrapling：能自适应定位元素的爬虫框架

![Scrapling](img/github-top50/42-d4vinci-scrapling.png)

年度新增 10.2 万 Star，[D4Vinci/Scrapling](https://github.com/D4Vinci/Scrapling)。功能完整的 Python 爬虫框架：静态页面、JavaScript 渲染、交互、抓 API 调用、并发爬取、代理轮换、断点续跑都支持。有个有意思的功能叫自适应元素定位：目标网站改了网页结构，它也能尝试重新定位之前抓过的元素，减少维护成本。

## 43｜TradingAgents：多 Agent 做投研

![TradingAgents](img/github-top50/43-tauricresearch-tradingagents.png)

年度新增 10 万 Star，[TauricResearch/TradingAgents](https://github.com/TauricResearch/TradingAgents)。专门研究股票的多 Agent 框架：多个 AI 分别扮演基本面分析师、技术分析师、新闻分析师等角色，再看多、看空两个阵营辩论，最后给出交易意见。这是研究与教学用途的框架，不能当作投资建议。

## 44｜Spec Kit：先写文档再写代码

![Spec Kit](img/github-top50/44-github-spec-kit.png)

年度新增 10 万 Star，[github/spec-kit](https://github.com/github/spec-kit)。GitHub 官方推出的规范驱动开发（SDD）工具包：让 AI 在写代码之前，先把需求文档、技术方案、任务清单全部定下来，再严格按照文档开发。

## 45｜Understand Anything：把代码变成可追问的知识图谱

![Understand Anything](img/github-top50/45-knowifylab-understand-anything.png)

年度新增 9.7 万 Star，[KnowifyLab/Understand-Anything](https://github.com/KnowifyLab/Understand-Anything)。和 Graphify 很像的知识图谱项目：把整个代码仓库转换成一张可交互的图谱，支持搜索、探索，还能直接对着图谱里的内容提问。

## 46｜Odysseus：可私有化部署的一站式工作台

![Odysseus](img/github-top50/46-odysseus-dev-odysseus.png)

年度新增 9.7 万 Star，[odysseus-dev/odysseus](https://github.com/odysseus-dev/odysseus)。名字取自古希腊神话里的奥德修斯。可私有化部署的一站式 AI 工作台，集成 AI 对话、Agent、深度研究、文档处理、电子邮件、笔记、日历等功能，还支持接入本地运行的大模型。

## 47｜World Monitor：全球实时情报地图

![World Monitor](img/github-top50/47-koala73-worldmonitor.png)

年度新增 9.6 万 Star，[koala73/worldmonitor](https://github.com/koala73/worldmonitor)。全球实时情报监控平台：把突发新闻、军事冲突、国际航运、金融市场等实时数据整合到一张可交互的世界地图上。项目同时提供 REST API 和 MCP 服务。

## 48｜OmniRoute：榨干各家免费额度的大模型网关

![OmniRoute](img/github-top50/48-cheaper-inference-omniroute.png)

年度新增 9.6 万 Star，[cheaper-inference/OmniRoute](https://github.com/cheaper-inference/OmniRoute)。开源的大模型 API 网关，把各家供应商的接口统一成兼容 OpenAI 的 API。最大特点是吃透各家免费额度：一家额度用完，自动切到下一家。README 里的数字是每月约 118 亿免费 Token、541 家供应商、311 个免费模型。

## 49｜RTK：给 Agent 的命令行输出瘦身

![RTK](img/github-top50/49-rtk-ai-rtk.png)

年度新增 9.1 万 Star，[rtk-ai/rtk](https://github.com/rtk-ai/rtk)。专门省 Token 的 CLI 代理，用 Rust 编写。在 Agent 读取命令行执行结果之前，先压缩 git 日志、代码 diff、测试结果、编译信息等内容。官方说法：常见开发命令能省 60% 到 90% 的 Token。

## 50｜OpenMontage：全自动 AI 视频生产线

![OpenMontage](img/github-top50/50-openmontageinc-openmontage.png)

年度新增 9.1 万 Star，[OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage)。又一个 AI 视频制作工具，把 Claude Code、Codex 这类编程 Agent 变成全自动视频工作室：前期资料搜集、写脚本、生成素材、做动画、配音、剪辑、渲染，整个流程都能交给 Agent 完成。

---

## 几点收官观察

**第一，榜单几乎就是一份 Agent 生态地图。** 前 50 名里 40 个和 Agent 相关，前 20 名全是 Agent 相关。方向集中在四个位置：编程 Agent 本体（OpenClaw、OpenCode、Pi、Claude Code）、给 Agent 装技能和流程（Matt Pocock 的 Skills、Superpowers、ECC、gstack、Spec Kit）、Agent 的周边工具（CC Switch、Firecrawl、Agent Reach、MarkItDown、RTK）、以及视觉和视频方向（UI UX Pro Max、Taste Skill、Impeccable、HyperFrames、OpenMontage）。

**第二，作者自己的取舍很明确。** 他常用 Matt 的 Skill 和 Pi，几乎不用多 Bot 开会类的项目（Orca Bots、Agency Agents、Paperclip），也不用长期记忆型 Agent（Hermes Agent、Claude-Mem），理由是记忆膨胀会吃掉上下文、Token 变贵，AI 还可能越用越笨；他更愿意手动保留最必要的文档。

**第三，榜单不等于质量榜。** Star 年增量反映热度，有几件事值得记住：OpenClaw 热度最高但年底已经急速衰败；RuView 遭到了多轮打假；Superpowers 被批评流程重、约束多；一年没更新的 Anthropic Skills 依然拿了第 13 名。
