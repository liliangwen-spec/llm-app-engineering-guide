# 从 ChatBot 到 Agent：大模型应用到底有哪些形态？

> 连载：《大模型应用工程指南》主线 01
> 对应书籍章节：[`book/00-introduction/01-llm-application-architecture.md`](../../book/00-introduction/01-llm-application-architecture.md)
> 配套示例：[`examples/application-patterns`](../../examples/application-patterns/)
> 开源项目地址：[`https://github.com/liliangwen-spec/llm-app-engineering-guide`](https://github.com/liliangwen-spec/llm-app-engineering-guide)
> 建议阅读时长：8 分钟
> 状态：图文版可发布草稿
> 计划写作日：2026-07-05

上一篇我们讲了一件事：大模型应用开发，真的不只是“调一个 API”。

模型很重要，但模型不是完整系统。真正要上线的，是模型外面那套能处理权限、上下文、知
识、工具、评测、观测和回滚的工程系统。

那下一步自然会遇到一个问题：

> 既然大模型应用不是一次 API 调用，那它到底长什么样？

很多讨论会直接跳到 Agent。但在真实项目里，最常见的问题往往不是“我要不要做 Agent”，
而是：

- 这个场景只是 ChatBot 就够了吗？
- 它需要接企业知识库吗？
- 它要不要调用业务系统？
- 它是嵌入已有产品里的 Copilot，还是独立的助手？
- 它真的需要多步骤 Agent Workflow 吗？

这一篇，我们先把常见形态画清楚。

## 先看一张形态地图

大模型应用可以粗略按“是否需要外部知识”和“是否需要执行动作”来分。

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

这张图不是严格分类，而是帮助你判断复杂度：

- 如果只是生成文本，可能 ChatBot 就够。
- 如果答案必须基于企业文档，开始进入 RAG。
- 如果要查订单、建工单、发通知，就进入 Tool Calling。
- 如果要嵌入已有业务系统，围绕页面上下文工作，就是 Copilot。
- 如果任务需要多步骤规划、执行、校验和人工确认，才考虑 Agent Workflow。

## 形态一：ChatBot

ChatBot 是最容易开始的形态。

用户输入问题，模型生成回答。它适合：

- 写作辅助。
- 通用问答。
- 头脑风暴。
- 简单客服咨询。
- 内部培训问答。

ChatBot 的优点是接入快、交互自然、试错成本低。它也是很多团队验证大模型能力的第一
站。

但它有一个明显边界：如果没有外部知识和工具，ChatBot 只能依赖模型已有知识和当前上下
文。它不知道你的订单系统、企业制度、客户资料、审批状态，也不能自己完成业务动作。

所以 ChatBot 适合做入口，但不应该被误认为完整的企业 AI 系统。

## 形态二：RAG 知识库问答

当用户问的问题必须基于企业内部文档时，就需要 RAG。

RAG 的基本思路是：

```text
用户问题 -> 检索相关文档 -> 组装上下文 -> 模型基于上下文回答 -> 给出引用
```

它适合：

- 企业制度问答。
- 产品手册问答。
- 售前资料检索。
- 内部知识库助手。
- 法务、财务、人事等专业资料查询。

RAG 的关键不是“接一个向量数据库”，而是完整链路：

- 文档解析是否可靠。
- Chunk 切分是否合理。
- 检索结果是否相关。
- 引用是否能追溯。
- 用户是否只能看到有权限的文档。
- 模型是否能在资料不足时拒答。

RAG 的系统责任比 ChatBot 多得多。它不是只让模型变聪明，而是让模型“带着证据回答”。

## 形态三：Tool Calling

RAG 解决“模型知道什么”，Tool Calling 解决“模型能做什么”。

当模型需要调用业务 API 时，就进入 Tool Calling：

- 查询订单。
- 创建工单。
- 发送通知。
- 生成报表。
- 触发审批。
- 查询库存或客户状态。

这里有一个非常重要的边界：

> 模型可以提出工具调用意图，但应用系统必须负责参数校验、权限控制、执行和审计。

比如用户说：“帮我给 A1001 订单申请退款 80 元。”

模型可以识别出：

```json
{
  "tool": "create_refund_request",
  "arguments": {
    "order_id": "A1001",
    "amount": 80,
    "reason": "用户申请退款"
  }
}
```

但能不能退款、需不需要审批、用户有没有权限、金额是否超过订单金额，这些都不能交给模
型自己决定。

这就是 Tool Calling 的工程重点：工具不是“让模型随便调用函数”，而是把业务能力用受控
方式交给模型。

## 形态四：Copilot

Copilot 不是一个独立聊天窗口，而是嵌入已有产品或工作台里的智能助手。

它通常围绕用户当前页面工作：

- 当前打开的是哪个客户？
- 用户选中了哪几条记录？
- 当前账号有什么权限？
- 当前流程走到哪一步？
- 用户下一步最可能需要什么操作？

比如在 CRM 里，Copilot 可以根据当前客户的沟通记录生成跟进建议；在工单系统里，它可
以根据当前工单内容生成回复草稿；在数据平台里，它可以把自然语言转成查询条件。

Copilot 的难点不是聊天能力，而是产品融合：

- 它要理解当前页面上下文。
- 它要尊重已有权限体系。
- 它要符合用户原来的工作流。
- 它不能打断用户，而要减少操作成本。

所以 Copilot 更像“嵌入业务流程的 AI 操作层”，而不是一个通用 ChatBot。

## 形态五：Agent Workflow

最后才是 Agent Workflow。

很多人一听 Agent，就想到“模型自己循环思考、自己调用工具、自己完成任务”。这个方向有
想象力，但在企业场景里，完全自主 Agent 往往很难直接落地。

更稳妥的是 Agent Workflow：

```text
任务输入 -> 规划 -> 检索 -> 工具调用 -> 校验 -> 人工确认 -> 最终输出
```

它适合那些天然就是多步骤的任务：

- 分析客户流失原因并生成跟进计划。
- 根据知识库和业务数据起草解决方案。
- 自动整理会议纪要并创建待办。
- 对一批工单做分类、补充信息和派单建议。
- 生成报告草稿，再由人工审核发布。

Agent Workflow 的重点不是“让模型自由发挥”，而是把复杂任务拆成可控步骤。每一步都能
记录、评测、失败恢复，必要时让人介入。

这也是为什么我更建议用“工作流式 Agent”作为企业落地起点，而不是一开始追求完全自主。

## 不同形态的系统责任

越往后，系统责任越重。

| 应用形态 | 主要价值 | 系统必须负责什么 |
| --- | --- | --- |
| ChatBot | 自然语言交互和生成 | Prompt、上下文、基础日志 |
| RAG | 基于知识回答 | 文档解析、检索、引用、权限 |
| Tool Calling | 调用业务能力 | 参数校验、权限、审计、幂等 |
| Copilot | 嵌入业务流程 | 页面上下文、产品交互、权限继承 |
| Agent Workflow | 多步骤任务执行 | 状态、规划、恢复、人工确认、评测 |

这张表可以帮你避免一个常见误区：不要用一个形态解决所有问题。

能用 ChatBot 解决的，不必强行上 Agent。必须依赖企业知识的，不要只靠模型常识。涉及
业务动作的，一定要把权限和审计放在应用系统里。

## 一个简单判断法

你可以用四个问题判断当前场景需要哪种形态：

1. 用户只是想要一段生成内容吗？先考虑 ChatBot。
2. 答案必须基于企业资料吗？考虑 RAG。
3. 系统需要查询或修改业务数据吗？考虑 Tool Calling。
4. 用户是在已有系统里工作，希望 AI 贴着当前页面帮忙吗？考虑 Copilot。
5. 任务需要多步骤执行、校验和恢复吗？再考虑 Agent Workflow。

注意，这些形态不是互斥的。

一个企业智能助手最后可能长这样：

```mermaid
flowchart TB
  ui["Copilot 入口"] --> orchestrator["Agent Workflow"]
  orchestrator --> rag["RAG 知识库"]
  orchestrator --> tools["Tool Calling"]
  orchestrator --> gateway["模型网关"]
  orchestrator --> eval["Eval / Observability"]
  rag --> answer["带引用的回答"]
  tools --> action["受控业务动作"]
  eval --> improve["反馈与迭代"]
```

ChatBot 是入口，RAG 提供知识，Tool Calling 连接业务系统，Copilot 贴近用户工作流，
Agent Workflow 负责多步骤编排。

## 今天就能做的三件事

- 把当前 AI 场景归类：ChatBot、RAG、Tool Calling、Copilot，还是 Agent Workflow？
- 画出一次请求的数据流：用户输入、模型、知识库、工具、权限和日志分别在哪里？
- 标出高风险边界：哪些地方必须校验、审计、人工确认或拒绝执行？

如果你发现自己的系统图只有“用户 -> 模型 -> 回答”，那它还只是一个 Demo。

## 配套示例

这篇文章对应一个最小可运行示例：

```bash
python examples/application-patterns/application_patterns.py "基于公司制度回答员工年假问题，并给出引用"
```

示例代码在：

[`examples/application-patterns`](../../examples/application-patterns/)

下一篇我们继续往前走：从 Demo 到生产，一个大模型应用到底要补齐哪些工程能力？
