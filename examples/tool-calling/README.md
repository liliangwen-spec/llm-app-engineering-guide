# Tool Calling 示例

这个示例演示一个可控的工具调用流程：

```text
用户输入 -> 规划工具调用 -> 参数校验 -> 权限/策略检查 -> 执行工具 -> 审计日志
```

示例不依赖真实模型，而是用一个简单规划器模拟模型输出的 tool call。这样读者可以先理解
工程流程，再替换成真实模型的工具调用能力。

## 运行

```bash
python examples/tool-calling/tool_calling_demo.py "帮我查询订单 A1001"
python examples/tool-calling/tool_calling_demo.py "我要申请订单 A1001 退款 80 元，原因是重复付款"
```

## 关注点

- 模型只提出要调用哪个工具和参数。
- 应用系统负责参数校验、权限检查和执行。
- 高风险动作应该进入人工确认或审批流程。
- 每次工具调用都应该有审计日志。

