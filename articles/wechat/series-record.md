# 微信公众号连载记录

本文件用于记录《大模型应用工程指南》公众号连载的连续性，包括选题顺序、文章状态、承
接关系、固定表达和后续更新点。

## 连载定位

- 项目名称：《大模型应用工程指南》。
- 目标读者：后端、全栈、算法工程师，AI 应用开发者，企业 AI 平台建设者，技术负责人。
- 核心承诺：帮助读者把大模型能力做成可上线、可评测、可观测、可治理的真实应用。
- 内容策略：书籍版系统完整，公众号版更短、更聚焦，更适合单篇阅读和连续订阅。

## 写作口径

- 每篇从真实工程困惑切入，少从概念定义开场。
- 每篇尽量回答一个明确问题，避免一篇文章覆盖太多主题。
- 保持“问题背景 -> 工程方法 -> 行动清单 -> 延伸阅读”的结构。
- 术语保持一致：大模型应用、模型调用、Prompt 工程化、结构化输出、RAG、Tool Calling、
  Agent Workflow、Eval、Observability、安全治理。
- 不把模型描述成完整系统，强调模型是系统中的一个组件。

## 连载台账

| 编号 | 公众号标题 | 对应章节 | 状态 | 计划写作日 | 连续性作用 |
| --- | --- | --- | --- | --- | --- |
| 00 | 大模型应用开发，真的不只是“调一个 API” | `book/00-introduction/00-why-llm-apps-are-not-just-api-calls.md` | 图文版可发布草稿，已生成 HTML | 2026-06-28 | 开篇立论：大模型应用不是单次 API 调用，而是工程系统。 |
| 01 | 从 ChatBot 到 Agent：大模型应用到底有哪些形态？ | `book/00-introduction/01-llm-application-architecture.md` | 图文版可发布草稿，已生成 HTML | 2026-07-05 | 承接第 00 篇，展开“工程系统”具体由哪些应用形态组成。 |
| 02 | 从 Demo 到生产，AI 应用要补齐哪些工程能力？ | `book/00-introduction/02-from-demo-to-production.md` | 计划中 | 待定 | 把应用形态进一步落到上线前能力清单。 |
| 03 | 闭源 API、开源模型还是混合架构？ | `book/01-model-calling/03-model-selection.md` | 计划中 | 待定 | 进入模型调用章节，讨论技术选型。 |
| 04 | 第一次模型调用，别只关心返回文本 | `book/01-model-calling/04-first-model-call.md` | 计划中 | 待定 | 讲模型调用的超时、重试、流式输出和日志。 |
| 05 | Prompt Engineering，也要像代码一样管理 | `book/01-model-calling/05-prompt-engineering-as-engineering.md` | 计划中 | 待定 | 从调用走向 Prompt 资产管理。 |
| 06 | 结构化输出：让模型结果真正进入系统 | `book/01-model-calling/06-structured-output.md` | 计划中 | 待定 | 说明模型输出如何被程序稳定消费。 |
| 07 | 为什么团队需要模型网关？ | `book/01-model-calling/07-model-gateway.md` | 计划中 | 待定 | 把单应用调用升级为组织级模型访问治理。 |
| 08 | RAG 入门：知识库问答不是“向量数据库一把梭” | `book/02-rag/08-rag-basics.md` | 计划中 | 待定 | 进入知识库主题，纠正常见简化理解。 |
| 09 | 文档解析：RAG 效果的第一道上限 | `book/02-rag/09-document-ingestion.md` | 计划中 | 待定 | 讲 RAG 前置数据质量。 |

## 第 00 篇连续性记录

- 文件：`articles/wechat/00-why-llm-apps-are-not-just-api-calls.md`
- HTML 文件：`articles/wechat/00-why-llm-apps-are-not-just-api-calls.html`
- 封面原图：`assets/images/wechat/00-why-llm-apps-cover.png`
- 微信封面裁切版：`assets/images/wechat/00-why-llm-apps-cover-wechat.png`
- 配套示例：`examples/llm-client`
- 当前状态：图文版可发布草稿，已生成 HTML。
- 计划写作日：2026-06-28。
- 文章主旨：大模型应用开发不能停留在 API 调用，需要系统性处理效果、成本、延迟、安全、
  权限、评测和观测。
- 开源项目地址：`https://github.com/liliangwen-spec/llm-app-engineering-guide`
- 图文增强：加入轻漫画小剧场、生产架构图、Demo 到生产路径图、四类工程能力映射和能力
  优先级地图。
- 固定表达：可上线、可评测、可观测、可治理。
- 读者行动：封装统一模型客户端、给关键 Prompt 加版本号、准备 20 条真实测试样例。
- 下一篇衔接：既然大模型应用不是一次 API 调用，下一篇需要画出从 ChatBot、RAG、Tool
  Calling、Copilot 到 Agent Workflow 的应用架构全景。

## 第 01 篇连续性记录

- 文件：`articles/wechat/01-llm-application-architecture.md`
- HTML 文件：`articles/wechat/01-llm-application-architecture.html`
- 配套示例：`examples/application-patterns`
- 当前状态：图文版可发布草稿，已生成 HTML。
- 计划写作日：2026-07-05。
- 文章主旨：承接第 00 篇“模型不是系统”的立论，解释 ChatBot、RAG、Tool Calling、
  Copilot 和 Agent Workflow 的边界、适用场景和系统责任。
- 固定表达：先判断应用形态，再决定架构复杂度。
- 读者行动：归类当前 AI 场景、画出一次请求的数据流、标出必须校验和审计的高风险边界。
- 下一篇衔接：从应用形态继续推进到生产化能力清单，回答“从 Demo 到生产，一个大模型应
  用到底要补齐哪些工程能力？”

## 更新规则

- 每新增或发布一篇公众号文章，都更新“连载台账”的状态和日期。
- 如果文章标题发生变化，保留编号不变，更新标题。
- 发布后补充公众号链接、发布时间和读者反馈要点。
- 每篇文章都记录“下一篇衔接”，避免连载断裂。
