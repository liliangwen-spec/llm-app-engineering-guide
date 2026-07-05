# 01. 大模型应用架构全景：从 ChatBot 到 Agent

> 状态：草稿。

## 本章目标

从架构视角理解常见大模型应用形态，并知道 ChatBot、RAG、Tool Calling、Copilot 和
Agent Workflow 之间的关系。

读完本章后，你应该能够：

- 判断一个需求更接近 ChatBot、RAG、Tool Calling、Copilot 还是 Agent Workflow。
- 画出一次大模型应用请求的核心数据流。
- 识别不同应用形态背后的系统责任。
- 避免把所有 AI 应用都简单归类为 Agent。

## 形态判断维度

判断大模型应用形态时，可以先看两个维度：

- 是否需要外部知识：如果答案必须来自企业文档、业务数据或专业资料，就不能只依赖模型
  的通用知识。
- 是否需要执行业务动作：如果系统要查询、修改或触发业务流程，就必须引入工具、权限、
  审计和人工确认。

```mermaid
quadrantChart
  title 大模型应用形态地图
  x-axis 少量外部知识 --> 大量外部知识
  y-axis 只生成内容 --> 执行业务动作
  quadrant-1 Agent Workflow
  quadrant-2 RAG 知识库问答
  quadrant-3 ChatBot
  quadrant-4 Tool Calling / Copilot
  ChatBot: [0.25, 0.25]
  RAG: [0.78, 0.35]
  ToolCalling: [0.36, 0.78]
  Copilot: [0.62, 0.72]
  AgentWorkflow: [0.82, 0.86]
```

这个图不是严格分类，而是帮助你估算复杂度。越靠右，知识治理越重要；越靠上，业务动作
治理越重要。

## 应用形态

### ChatBot

ChatBot 是最直接的形态：用户输入问题，模型生成回答。它适合开放式问答、写作辅助和简
单咨询，但如果没有知识库和工具，它只能依赖模型训练时获得的通用知识。

ChatBot 的工程重点包括：

- 会话上下文管理。
- Prompt 版本管理。
- 基础日志和错误处理。
- 内容安全和拒答策略。
- 用户反馈收集。

ChatBot 适合作为原型和入口，但不应被误认为完整的企业 AI 系统。

### RAG 知识库问答

RAG 在模型回答前先检索外部知识，把相关片段放入上下文。它适合企业制度、产品手册、内
部文档和专业资料问答。RAG 的关键不只是向量数据库，而是文档解析、切分、检索、重排、
引用和权限控制。

RAG 的工程重点包括：

- 文档解析质量。
- Chunking 策略。
- Embedding 与检索策略。
- Hybrid Search、Rerank 和 Query Rewrite。
- 引用溯源。
- 文档权限过滤。
- 无法回答时的拒答策略。

RAG 的目标不是让模型“看起来更懂”，而是让模型基于可追溯证据回答。

### Tool Calling

Tool Calling 让模型可以调用外部函数或业务 API，例如查订单、创建工单、发送通知。模
型负责理解意图和生成参数，应用系统负责校验参数、执行工具、记录审计并控制权限。

Tool Calling 的工程重点包括：

- 工具 Schema 设计。
- 参数校验。
- 权限判断。
- 幂等控制。
- 审计日志。
- 人工确认。
- 工具失败后的重试、补偿和降级。

一个重要原则是：模型可以提出工具调用意图，但工具是否能执行必须由应用系统决定。

### Copilot

Copilot 嵌入已有业务系统，通常围绕用户当前页面、选中对象、权限和工作流提供建议或自
动化操作。Copilot 的难点在于和产品交互深度耦合，而不是单纯聊天。

Copilot 的工程重点包括：

- 页面上下文抽取。
- 业务对象建模。
- 权限继承。
- UI 交互设计。
- 操作前确认。
- 与现有工作流的状态同步。

Copilot 更像嵌入业务流程的 AI 操作层，而不是一个独立聊天窗口。

### Agent Workflow

Agent Workflow 把任务拆成多个可控步骤：规划、检索、工具调用、校验、人工确认和最终
输出。它比完全自主循环更适合企业落地，因为状态、权限和失败恢复更容易管理。

Agent Workflow 的工程重点包括：

- 任务状态机。
- 规划与执行分离。
- 中间结果校验。
- 工具调用审计。
- 人工介入节点。
- 失败恢复和重跑。
- 端到端 Trace 和评测。

企业落地时，优先考虑工作流式 Agent，而不是完全开放的自主循环。

## 不同形态的系统责任

| 应用形态 | 主要价值 | 系统必须负责什么 |
| --- | --- | --- |
| ChatBot | 自然语言交互和生成 | Prompt、上下文、基础日志、内容安全 |
| RAG | 基于知识回答 | 文档解析、检索、引用、权限、拒答 |
| Tool Calling | 调用业务能力 | 参数校验、权限、审计、幂等、人工确认 |
| Copilot | 嵌入业务流程 | 页面上下文、产品交互、权限继承、状态同步 |
| Agent Workflow | 多步骤任务执行 | 状态、规划、恢复、人工确认、评测和 Trace |

这些形态可以组合。一个企业智能助手可能使用 Copilot 作为入口，用 RAG 提供知识，用
Tool Calling 连接业务系统，再用 Agent Workflow 编排多步骤任务。

## 参考架构

```text
User Interface
  -> Application API
  -> Orchestration Layer
  -> LLM Gateway
  -> Model Providers

Orchestration Layer
  -> Retrieval Service
  -> Tool Service
  -> Policy Service
  -> Evaluation and Observability
```

在这个架构里，模型不是整个系统，而是一个能力提供者。应用层负责决定什么时候调用模
型、给模型什么上下文、是否允许执行工具、如何处理结果。

更完整的企业级形态可以表示为：

```mermaid
flowchart TB
  ui["User Interface / Copilot"] --> app["Application API"]
  app --> orchestration["Orchestration Layer"]
  orchestration --> gateway["LLM Gateway"]
  gateway --> models["Model Providers"]
  orchestration --> retrieval["Retrieval Service"]
  orchestration --> tools["Tool Service"]
  orchestration --> policy["Policy Service"]
  orchestration --> eval["Evaluation and Observability"]
  retrieval --> vector["Vector DB / Search Index"]
  tools --> business["Business APIs"]
  policy --> iam["IAM / Audit"]
```

这张图强调一个事实：模型只是链路中的一环。生产系统必须同时管理知识、工具、权限、评
测和观测。

## 关键设计原则

- 模型输出进入业务系统前必须经过校验。
- 权限判断应由应用系统完成，而不是交给模型自行决定。
- 工具调用需要幂等性、审计日志和人工确认策略。
- RAG 的引用、来源和可见性要和业务权限绑定。
- Agent 状态需要可恢复，避免任务中断后无法继续。

## 形态选择问题

设计方案前，可以先问：

1. 用户只是想要一段生成内容吗？如果是，先考虑 ChatBot。
2. 答案必须基于企业资料吗？如果是，考虑 RAG。
3. 系统需要查询或修改业务数据吗？如果是，考虑 Tool Calling。
4. AI 是否嵌入已有产品页面和工作流？如果是，考虑 Copilot。
5. 任务是否需要多步骤执行、校验和恢复？如果是，再考虑 Agent Workflow。

不要因为 Agent 流行就把所有需求都做成 Agent。复杂度应该由业务目标和风险边界决定。

## 配套示例

本章对应示例：

- [`examples/application-patterns`](../../examples/application-patterns/)：用简单规则判断需求更接近
  ChatBot、RAG、Tool Calling、Copilot 还是 Agent Workflow。

运行示例：

```bash
python examples/application-patterns/application_patterns.py "在 CRM 当前客户页面生成跟进建议"
```

## 检查清单

- [ ] 是否画清楚用户、应用、模型、知识库和工具之间的数据流？
- [ ] 是否把模型调用封装在统一网关或客户端后面？
- [ ] 是否明确哪些步骤允许模型自由生成，哪些步骤必须受规则控制？
- [ ] 是否支持 trace，能看到一次回答经历了哪些检索和工具调用？
- [ ] 是否有人工确认或回滚机制处理高风险动作？
- [ ] 是否明确当前场景属于哪一种或哪几种应用形态的组合？
- [ ] 是否把权限、审计和评测放在应用系统中，而不是只依赖 Prompt？
