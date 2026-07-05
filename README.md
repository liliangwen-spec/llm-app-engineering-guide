# 大模型应用工程指南

> 从 API 调用到 Agent 系统，从 RAG 知识库到生产化部署，一本面向开发者和技术负责人的大模型应用开发开源书。

[![License: CC BY-SA 4.0](https://img.shields.io/badge/Book%20License-CC%20BY--SA%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-sa/4.0/)
[![Code License: Apache-2.0](https://img.shields.io/badge/Code%20License-Apache--2.0-blue.svg)](LICENSE-CODE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)
[![Status](https://img.shields.io/badge/status-writing-orange.svg)](#roadmap)

## 项目简介

**《大模型应用工程指南》** 是一本开源的实战型技术书，目标是系统梳理大模型应用开发从 Demo 到生产的完整路径。

这不是一本只讲 Prompt 的教程，也不是某个框架的使用手册，而是一本围绕真实工程问题展开的开发指南：

- 如何选择模型、封装模型调用、控制成本和延迟？
- 如何构建可维护的 Prompt、结构化输出和模型网关？
- 如何搭建企业知识库、优化 RAG、处理权限和引用溯源？
- 如何让模型调用工具、接入 MCP，并设计可控的 Agent Workflow？
- 如何做评测、观测、安全治理和生产化部署？

本书希望帮助开发者建立一套完整的大模型应用工程方法论。

## 项目定位

一句话：

> 帮助开发者把大模型能力做成可上线、可评测、可观测、可治理的真实应用。

本项目会同时提供：

- 开源电子书
- 配套代码示例
- 架构图和流程图
- 工程模板
- 评测数据集样例
- 上线前 Checklist
- 微信公众号同步文章

## 适合读者

本书适合以下读者：

- 后端、全栈、算法工程师
- AI 应用开发者
- 企业内部 AI 平台建设者
- 技术负责人、架构师、研发管理者
- 希望系统理解 RAG、Agent、MCP、Eval、LLM Observability 的产品和工程人员

默认读者具备基础编程经验，熟悉一种后端语言即可。示例代码会优先使用 Python，并尽量保持框架无关。

## 你将学到什么

读完本书，你将能够：

- 设计一个生产级大模型应用的整体架构
- 封装统一的 LLM Client 和模型网关
- 构建支持权限、引用和评测的 RAG 知识库
- 设计安全可控的 Tool Calling 系统
- 理解并实践 MCP Server / Client
- 构建可恢复、可观测、可人工介入的 Agent Workflow
- 建立 Prompt、RAG、Agent 的评测体系
- 监控 Token、成本、延迟、错误率和工具调用链路
- 处理 Prompt Injection、越权访问和敏感数据泄露等安全问题
- 将 Demo 推进到可维护、可部署、可治理的生产系统

## 目录

> 当前目录仍在持续更新中，欢迎通过 Issue 或 PR 参与讨论。

### 第 0 章：开篇与技术全景

- [00. 为什么大模型应用开发不只是“调 API”？](book/00-introduction/00-why-llm-apps-are-not-just-api-calls.md)
- [01. 大模型应用架构全景：从 ChatBot 到 Agent](book/00-introduction/01-llm-application-architecture.md)
- [02. 从 Demo 到生产：大模型应用的工程化能力清单](book/00-introduction/02-from-demo-to-production.md)

### 第 1 章：模型调用与基础工程

- [03. 如何选择大模型：闭源 API、开源模型与混合架构](book/01-model-calling/03-model-selection.md)
- [04. 第一次模型调用：Chat、Responses、Streaming 与错误处理](book/01-model-calling/04-first-model-call.md)
- [05. Prompt Engineering 工程化：模板、变量、版本和测试](book/01-model-calling/05-prompt-engineering-as-engineering.md)
- [06. 结构化输出：让模型返回可被程序稳定消费的数据](book/01-model-calling/06-structured-output.md)
- [07. 模型网关：多模型路由、限流、重试、审计与成本统计](book/01-model-calling/07-model-gateway.md)

### 第 2 章：RAG 与知识库应用

- [08. RAG 入门：企业知识库问答的基本架构](book/02-rag/08-rag-basics.md)
- [09. 文档解析：PDF、Word、网页、表格和图片如何进入知识库](book/02-rag/09-document-ingestion.md)
- 10. Chunking 策略：知识库效果好坏的第一道分水岭
- 11. Embedding 与向量数据库选型
- 12. 高级 RAG：Hybrid Search、Rerank 与 Query Rewrite
- 13. Agentic RAG：让模型自己决定该查什么、怎么查
- 14. RAG 评测：检索质量、生成质量和引用准确性

### 第 3 章：Tool Calling 与 MCP

- 15. Tool Calling 入门：让模型不只会说，还会做
- 16. 工具系统设计：如何把企业 API 安全地交给大模型
- 17. MCP 入门：大模型应用的工具和上下文协议
- 18. MCP 工程实践：如何设计企业内部 MCP Server
- 19. 工具调用安全：权限、审计、幂等和人工确认

### 第 4 章：Agent 与工作流编排

- 20. Agent 到底是什么？别把 Agent 简化成自动循环调用模型
- 21. Agent Workflow：比完全自主 Agent 更适合企业落地
- 22. LangGraph / 工作流式 Agent 编排实践
- 23. 多 Agent 协作：Planner、Executor、Critic 与 Reviewer
- 24. A2A 协议：Agent 之间如何跨系统协作

### 第 5 章：多模态与 Copilot 形态

- 25. 多模态应用开发：文本、图片、语音和文档如何统一处理
- 26. 实时语音 Agent：从 ChatBot 到 Voice Agent
- 27. AI Copilot：如何把大模型嵌入已有 SaaS / 后台系统

### 第 6 章：评测、可观测性与质量保障

- 28. 为什么大模型应用必须做 Eval
- 29. Prompt 评测：从主观感觉到回归测试
- 30. RAG 评测：拆开看检索、上下文和答案
- 31. Agent 评测：如何测试一个会调用工具的 AI 系统
- 32. LLM Observability：Trace、Token、Cost、Latency 与 Error

### 第 7 章：安全、合规与治理

- 33. LLM 应用安全：Prompt Injection、数据泄露和越权工具调用
- 34. 企业级权限与数据治理：AI 不能看到它不该看的东西
- 35. 内容安全、审计日志与人类兜底机制

### 第 8 章：部署、成本与生产化

- 36. 私有化部署：vLLM、量化、GPU 与推理服务
- 37. 成本优化：从 Token 到模型路由的系统性降本
- 38. 从 Demo 到生产：AI 应用上线前的最终检查清单
- 39. 构建一个企业智能助手平台：完整项目复盘

## 阅读路线

如果你是第一次接触大模型应用开发，建议按顺序阅读：

```text
模型调用 -> Prompt -> 结构化输出 -> RAG -> Tool Calling -> Agent -> Eval -> Observability -> Security -> Deployment
```

如果你已经有工程经验，可以按目标选择路线：

| 目标 | 推荐章节 |
| --- | --- |
| 快速做一个 AI 应用原型 | 第 1、2、3 章 |
| 做企业知识库问答 | 第 2、6、7 章 |
| 做能调用业务系统的智能助手 | 第 3、4、7 章 |
| 做生产级 AI 应用平台 | 第 1、6、7、8 章 |
| 做内部技术培训 | 第 0、1、2、3、6 章 |

## 配套代码

配套代码位于 `examples/` 和 `apps/` 目录。

计划包含以下示例：

- [`examples/llm-client`](examples/llm-client/)：统一模型调用封装
- [`examples/application-patterns`](examples/application-patterns/)：大模型应用形态判断
- `examples/structured-output`：结构化输出与 Schema 校验
- [`examples/rag-basic`](examples/rag-basic/)：最小 RAG 知识库问答
- `examples/rag-advanced`：Hybrid Search + Rerank + Query Rewrite
- [`examples/tool-calling`](examples/tool-calling/)：工具调用与参数校验
- `examples/mcp-server`：最小 MCP Server 示例
- `examples/agent-workflow`：可控 Agent 工作流
- `examples/eval-suite`：评测数据集和自动化评测脚本
- `apps/enterprise-assistant`：企业智能助手参考实现

## 仓库结构

```text
llm-app-engineering-guide/
├── README.md
├── LICENSE
├── LICENSE-CODE
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── book/
│   ├── 00-introduction/
│   ├── 01-model-calling/
│   ├── 02-rag/
│   ├── 03-tool-calling-and-mcp/
│   ├── 04-agent-workflow/
│   ├── 05-multimodal-and-copilot/
│   ├── 06-evaluation-and-observability/
│   ├── 07-security-and-governance/
│   └── 08-deployment-and-production/
├── examples/
│   ├── application-patterns/
│   ├── llm-client/
│   ├── structured-output/
│   ├── rag-basic/
│   ├── rag-advanced/
│   ├── tool-calling/
│   ├── mcp-server/
│   ├── agent-workflow/
│   └── eval-suite/
├── apps/
│   └── enterprise-assistant/
├── articles/
│   └── wechat/
├── assets/
│   ├── diagrams/
│   └── images/
├── templates/
│   ├── chapter-template.md
│   ├── wechat-article-template.md
│   ├── prompt-review-checklist.md
│   ├── rag-quality-checklist.md
│   ├── agent-security-checklist.md
│   ├── eval-dataset-template.csv
│   └── production-readiness-checklist.md
└── website/
```

## 本地阅读

你可以直接在 GitHub 上阅读 [`book/`](book/) 目录中的 Markdown 文件，或从
[`book/README.md`](book/README.md) 进入章节索引。

## 公众号连载

本项目会同步维护适合微信公众号发布的文章版本。书籍版内容放在 [`book/`](book/)；公众
号版内容放在 [`articles/wechat/`](articles/wechat/)。

两种版本的定位不同：

- 书籍版：系统、完整，偏工程文档和长期阅读。
- 公众号版：更短、更聚焦，适合单篇传播和连续订阅。

公众号连载的选题顺序、文章状态和上下篇衔接记录在
[`articles/wechat/series-record.md`](articles/wechat/series-record.md)。

后续建议按“主线连载 + 工程短文”推进：主线连载跟随书籍目录每周发布 1 篇，工程短文围
绕示例代码、Checklist 和常见问题补充发布。

后续计划支持：

- GitHub Pages 在线阅读
- MkDocs / Docusaurus 文档站点
- PDF / EPUB 导出
- 微信公众号文章同步

## Roadmap

### Milestone 1：内容 MVP

- [x] 完成前 10 篇核心章节
- [x] 发布最小 RAG 示例
- [x] 发布 Tool Calling 示例
- [x] 发布 Prompt Review Checklist
- [x] 建立 Issue 模板和贡献指南

### Milestone 2：工程化增强

- [x] 建立公众号连载目录
- [x] 建立章节模板和公众号文章模板
- [x] 发布首篇公众号文章样例
- [ ] 完成前 10 篇公众号文章改写
- [ ] 建立公众号文章合集索引

### Milestone 3：工程示例增强

- [x] 完成统一 LLM Client 示例
- [x] 完成应用形态判断示例
- [ ] 完成 MCP 示例
- [ ] 完成 Agent Workflow 示例
- [ ] 完成 Eval Suite 示例
- [ ] 增加生产化部署章节
- [ ] 建立在线文档站点

### Milestone 4：社区化运营

- [ ] 增加案例征集入口
- [ ] 增加企业实践访谈
- [ ] 开放章节共创计划
- [ ] 发布年度大模型应用工程报告
- [ ] 推出英文摘要版本

## 如何贡献

欢迎以下类型的贡献：

- 修正文档错误
- 补充技术细节
- 提交真实业务案例
- 增加代码示例
- 改进架构图和流程图
- 翻译章节内容
- 提交评测样例和 Checklist

参与方式：

1. Fork 本仓库
2. 创建新的分支
3. 修改内容或代码
4. 提交 Pull Request
5. 在 PR 中说明修改动机和影响范围

详细规范请查看 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 贡献者

感谢所有为本项目贡献内容、代码、案例和建议的朋友。

<a href="https://github.com/YOUR_GITHUB_USERNAME/llm-app-engineering-guide/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=YOUR_GITHUB_USERNAME/llm-app-engineering-guide" />
</a>

## 交流与反馈

你可以通过以下方式参与讨论：

- 提交 Issue：反馈错误、提出建议或申请新章节
- 提交 PR：参与内容和代码共建
- 关注公众号：获取连载文章和更新说明
- 加入读者群：参与选题讨论和案例共创

> 公众号和读者群信息将在项目正式发布后补充。

## 引用本项目

如果本项目对你的文章、课程、内部培训或技术方案有帮助，欢迎引用：

```bibtex
@misc{llm_app_engineering_guide,
  title        = {大模型应用工程指南},
  author       = {YOUR_NAME},
  year         = {2026},
  howpublished = {\url{https://github.com/YOUR_GITHUB_USERNAME/llm-app-engineering-guide}},
  note         = {An open-source guide to building production-ready LLM applications}
}
```

## 许可证

本项目采用双许可证：

- 书籍内容、图表和文档：建议使用 [CC BY-SA 4.0](LICENSE)
- 示例代码：建议使用 [Apache License 2.0](LICENSE-CODE)

这意味着：

- 你可以自由阅读、分享、修改和再发布本书内容
- 再发布或改编时需要注明来源
- 基于本书内容的改编版本需要使用相同协议开放
- 示例代码可以在遵守 Apache-2.0 的前提下用于学习、研究和商业项目

如果你希望限制商业转载，可以将书籍内容许可证调整为 CC BY-NC-SA 4.0。请在正式发布前根据自己的目标确认许可证选择。

## Star History

如果这个项目对你有帮助，欢迎 Star、Watch 或分享给更多正在做大模型应用开发的朋友。

[![Star History Chart](https://api.star-history.com/svg?repos=YOUR_GITHUB_USERNAME/llm-app-engineering-guide&type=Date)](https://star-history.com/#YOUR_GITHUB_USERNAME/llm-app-engineering-guide&Date)
