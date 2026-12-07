# charles0756
> 🌐 **[在线主页 / Live site](https://charles0756.github.io/charles0756/)** — 8 个项目一览，Apple 风格排版


AI 安全工具存档与研究 —— fork 上游项目以保留完整历史与发布版本，防止原仓库消失后无法追溯。

## 项目

### Full-Chain-Sentinel-System（全链哨兵）

一体化网络安全 Agent：Web 渗透、Android/iOS App 安全测试、攻防批量打点、自动化应急响应、开源漏洞监测、网络安全检查。

- **长处**：覆盖面最广，适合安全服务交付的自动化辅助。
- **技术栈**：TypeScript · **许可**：MIT
- **上游**：[zgsfsec/Full-Chain-Sentinel-System](https://github.com/zgsfsec/Full-Chain-Sentinel-System)

### CyberStrikeAI

AI 驱动的安全 agent 工作台：目标/任务双驱动，每条 finding 绑定可验证的执行证据。

- **长处**：Deep Assessments + Batch Tasks 双模式；Go + React/Semi Design 单体部署，上手成本低；全球活跃部署第二（19.9%）。
- **技术栈**：Go · React · **许可**：Apache-2.0
- **上游**：[Sycun/CyberStrikeAI](https://github.com/Sycun/CyberStrikeAI)

### ARTEX

由 RuoJi6 持续维护的开源 AI 自主渗透测试系统，采用 Go 后端 + Next.js 前端 + PostgreSQL 架构，继承原版完整提交历史。基于双图设计（资产图 + 探索图），通过 Planner 拆分目标、多 Worker Agent 协作执行，内置流量录制、人工审批门、漏洞自动归并与复测能力。

- **长处**：双图设计 + Planner/Worker 协作；审批门与自动复测；Docker 一键部署、多平台二进制、MCP 服务端、备份迁移与权限审计；全球活跃部署第一（73.6%）。
- **技术栈**：Go · Next.js · PostgreSQL · **许可**：AGPL-3.0
- **上游**：[RuoJi6/ARTEX](https://github.com/RuoJi6/ARTEX)

### Gatyusha（喀秋莎）

面向复杂业务系统的安全推理验证系统：从研究目标出发，随证据调整探索，将验证过程沉淀为可复核的结论。

- **长处**：
  1. **有证据约束的自进化**：有效方法与踩坑经验连同适用条件记录，复用前必须重新验证，错误经验可纠正或停用；
  2. **沿业务往深处挖**：专门 AI 盯角色、权限与业务流程（下单 → 支付 → 退款 → 权益变化），缺条件的步骤留待后续继续；
  3. **知道时间花在哪**：多 AI 共享任务与发现，按线索价值、重复次数与执行耗时调整投入；
  4. **独立反向探索**：设独立角色挑战「没发现漏洞」的判断，再独立复核取证。
- **成绩**：团队 TCH1 第二、TCH3 第六、tsecbench v1 8 月 rank 1。
- **技术栈**：TypeScript · **许可**：AGPL-3.0
- **上游**：[moyunseclab/Gatyusha](https://github.com/moyunseclab/Gatyusha)
- **介绍文章**：[【Gatyusha 喀秋莎】渗透Agent开源](https://mp.weixin.qq.com/s/Nzh2Oj0VZhBkqJXZsH_AeA)
- **官网**：[gatyusha.vackbot.com](https://gatyusha.vackbot.com/)

### pentagi

PentAGI（Penetration testing Artificial General Intelligence）—— 全自主 AI Agent 渗透测试系统，可执行复杂渗透任务。

- **长处**：模型无关（OpenAI / Anthropic / Gemini / Ollama / Azure 均可接入）；完整的 agent 监督与多实例部署；社区最活跃（Discord + Telegram），文档最完整。
- **技术栈**：Go · **许可**：MIT
- **上游**：[vxcontrol/pentagi](https://github.com/vxcontrol/pentagi)

### Cairn

通用问题求解引擎 —— "不止 AI 渗透测试"，面向通用状态空间搜索。

- **长处**：抽象层级最高，是 ARTEX、Rabbit 等项目的思想源头。TCH 第二届腾讯云黑客松智能渗透挑战赛 610 支战队中**唯一 AK**（全部解出）；核心为黑板架构 + DAG 图驱动的通用问题解决引擎，反对按角色拆分的多 Agent 架构，贯彻 Less Is More。
- **技术栈**：Python · **许可**：AGPL-3.0
- **上游**：[oritera/Cairn](https://github.com/oritera/Cairn)
- **介绍文章**：[国内最强 AI 渗透测试 Agent —— TCH·腾讯云黑客松第二届智能渗透挑战赛 唯一 AK 战队复盘](https://mp.weixin.qq.com/s/DlpEH7bVr0xi0VawPJs3XA)


### sapper-v2

多智能体自主渗透测试军团（N1nEmAn / 未知聚变实验室）。

- **长处**：腾讯第三届智能攻防挑战赛线上初赛冠军（634 队第一，8 小时零人工干预）；GeekCon 2026 AI 挑战赛一等奖；1B tokens 完成比赛，仅为亚军 4.5B 的四分之一。
- **技术栈**：Python · **许可**：MIT
- **上游**：[N1nEmAn/sapper-v2](https://github.com/N1nEmAn/sapper-v2)

### Rabbit（Cairn-Y）

基于 Cairn 架构改进的 AI 自动化渗透引擎。

- **长处**：以**满分**登顶 **Cybench** 评测基准第一；以绝对高分优势登顶 **Tsecbench v1** 第一；**XBOW Validation Benchmarks** 第一。核心是 **FGS 图**（Fact-Goal-Step）外化世界状态，只有 **Decide / Execute** 两类活动，引入 **Finding** 作为搜索过程的结构化产物；基于 PI 库的极简 Agent Loop（不依赖 Claude Code / CodeX），单题成本从数千元降到几十元。
- **技术栈**：Python · **许可**：AGPL-3.0
- **上游**：[Rabbit0007/Rabbit](https://github.com/Rabbit0007/Rabbit)
- **介绍文章**：[AI 自动化渗透架构 Cairn 满分登顶 TsecBench Cybench —— 众人向左，我偏向右](https://mp.weixin.qq.com/s/uBb5W_V_I5niUG2o4SaESA)


## 行业参考

根据 [offensive.agency](https://offensive.agency) 的全球监测数据（统计周期 2026-11-17 ~ 11-23），当前全球有超过 15 种 AI 渗透测试 Agent 在活动。本存档中几个项目的活跃 IP 排名：

| 排名 | 项目 | 活跃 IP | 占比 |
|---|---|---|---|
| 1 | ARTEX | 3,829 | 73.6% |
| 2 | CyberStrikeAI | 1,034 | 19.9% |
| 3 | PentAGI | 635 | 12.2% |
| 4 | Cairn | 43 | 0.8% |

> 数据来源：[全球AI渗透工具现状：数据全景图](https://mp.weixin.qq.com/s/pniGy7Mr2GhsPmOhZKZifA)（潇湘信安，2026-11）。该统计衡量的是工具在网络上的活跃部署 IP，不代表工具质量或安全性评价。

## 存档约定

- 所有仓库均为 **fork**，保留上游完整提交历史与版本 tag
- 每天 **UTC 03:00** 自动同步上游新 tag（REST API 创建，不在 fork 中触发构建）
- 不启用上游的构建/发布 workflow，避免产生无效 CI 运行
- 获取某个发布版本的源码：`git checkout vX.Y.Z`

## 技术栈

![Go](https://img.shields.io/badge/Go-00ADD8?logo=go&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?logo=typescript&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white)

---

> 以上均为第三方开源项目，版权归各自作者所有，遵循各自许可证（MIT / Apache-2.0 / AGPL-3.0）。
> 本项目仅用于安全研究、学习与**授权范围内**的测试；禁止用于任何未授权的扫描、攻击或破坏行为。
