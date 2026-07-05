# 大模型应用形态判断示例

这个示例对应公众号第 01 篇和书籍第 01 章，用一个简单规则引擎演示如何判断需求更接近
哪种大模型应用形态：

- ChatBot
- RAG
- Tool Calling
- Copilot
- Agent Workflow

它不是为了替代架构设计，而是把“先判断应用形态，再决定架构复杂度”变成一个可运行的小
例子。

## 运行

```bash
python examples/application-patterns/application_patterns.py "基于公司制度回答员工年假问题，并给出引用"
python examples/application-patterns/application_patterns.py "在 CRM 当前客户页面生成跟进建议"
python examples/application-patterns/application_patterns.py "分析一批工单，补充信息后自动派单并生成报告"
```

## 关注点

- 应用形态可以组合，不必强行二选一。
- 需要外部知识时，RAG 的系统责任会增加。
- 需要业务动作时，Tool Calling 的权限和审计必须出现。
- 多步骤任务应优先设计成可控 Workflow，而不是完全自主循环。

