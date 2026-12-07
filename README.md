# charles0756

AI 安全工具存档与研究 —— fork 上游项目以保留完整历史与发布版本，防止原仓库消失后无法追溯。

## 仓库

| 仓库 | 简介 | 技术栈 | 许可 |
|---|---|---|---|
| [Full-Chain-Sentinel-System](https://github.com/charles0756/Full-Chain-Sentinel-System) | 全链哨兵：Web 渗透、Android/iOS App 安全测试、攻防批量打点、自动化应急响应、开源漏洞监测 | TypeScript | MIT |
| [CyberStrikeAI](https://github.com/charles0756/CyberStrikeAI) | AI 驱动的安全 agent 工作台：目标/任务驱动，记录可验证的执行证据 | Go · React | Apache-2.0 |
| [ARTEX](https://github.com/charles0756/ARTEX) | AI 自主渗透测试系统（原开发者维护分支） | Go · Next.js | AGPL-3.0 |
| [Gatyusha](https://github.com/charles0756/Gatyusha) | 面向复杂业务系统的安全推理验证系统 | TypeScript | AGPL-3.0 |
| [pentagi](https://github.com/charles0756/pentagi) | 全自主 AI Agent 系统，可执行复杂渗透测试任务 | Go | MIT |
| [sapper-v2](https://github.com/charles0756/sapper-v2) | 多智能体自主渗透测试军团（腾讯第三届智能攻防挑战赛线上初赛冠军：634 队第一，8 小时零人工干预，1B tokens 夺冠） | Python | MIT |
| [Cairn](https://github.com/charles0756/Cairn) | 通用 AI 状态空间搜索引擎，首个验证场景为自主渗透测试 | Python | AGPL-3.0 |

## 项目简介

**ARTEX** — 由 RuoJi6 持续维护的开源 AI 自主渗透测试系统，采用 Go 后端 + Next.js 前端 + PostgreSQL 架构，继承原版完整提交历史。系统基于双图设计，通过 Planner 拆分目标、多 Worker Agent 协作执行，内置资产图、探索图、流量录制、人工审批门、漏洞自动归并与复测能力。支持 Docker 一键部署、多平台预编译二进制、MCP 服务端对接，提供页面一键更新、备份迁移与权限审计，仅用于授权范围内的安全研究与技术验证。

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
