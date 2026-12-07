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
| [Cairn](https://github.com/charles0756/Cairn) | 通用 AI 状态空间搜索引擎，首个验证场景为自主渗透测试 | Python | AGPL-3.0 |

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
