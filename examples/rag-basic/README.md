# 最小 RAG 知识库问答示例

这个示例演示一个不依赖外部服务的最小 RAG 流程：

```text
用户问题 -> 本地文档检索 -> 片段选择 -> 带引用的回答
```

它使用 Python 标准库实现一个轻量检索器，适合理解 RAG 的工程流程。真实生产系统可以把
其中的检索部分替换成 Embedding、向量数据库、Hybrid Search 或 Rerank。

## 运行

```bash
python examples/rag-basic/rag_basic.py "RAG 系统为什么需要引用？"
```

也可以不传参数运行默认问题：

```bash
python examples/rag-basic/rag_basic.py
```

## 关注点

- 文档需要带 `doc_id`、标题和正文。
- 检索和生成应拆开，方便独立调试。
- 回答应包含引用来源，而不是只输出自然语言。
- 无法找到相关内容时要明确拒答。

