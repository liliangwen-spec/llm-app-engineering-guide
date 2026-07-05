# 统一 LLM Client 示例

这个示例演示如何把模型调用封装成统一客户端，而不是把 API 调用散落在业务代码里。

它使用内置 `MockProvider`，不需要 API Key，适合理解以下工程点：

- 请求 ID
- Prompt 版本
- 超时和重试
- 错误分类
- Token、延迟和成本估算
- 普通调用和流式调用的统一接口

## 运行

普通调用：

```bash
python examples/llm-client/llm_client.py complete "为什么大模型应用不只是调 API？"
```

流式调用：

```bash
python examples/llm-client/llm_client.py stream "请用一句话解释 RAG"
```

模拟重试：

```bash
python examples/llm-client/llm_client.py retry "触发一次临时错误"
```

## 关注点

- 业务代码只依赖 `LLMClient`，不直接依赖某个模型厂商 SDK。
- Provider Adapter 可以替换成真实 API。
- 日志字段应该和评测、观测、成本统计打通。
- 真正的生产实现还需要更严格的敏感信息脱敏、并发控制和请求配额。

