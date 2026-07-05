# 微信公众号连载

本目录用于沉淀《大模型应用工程指南》的公众号文章版本。目标是把书籍章节拆成适合连续
阅读和传播的文章，同时把读者引导回 GitHub 仓库查看完整内容、示例代码和 Checklist。

## 连载记录

- [连载台账与连续性记录](series-record.md)

## 文章列表

| 编号 | 标题 | Markdown | HTML |
| --- | --- | --- | --- |
| 00 | 大模型应用开发，真的不只是“调一个 API” | [Markdown](00-why-llm-apps-are-not-just-api-calls.md) | [HTML](00-why-llm-apps-are-not-just-api-calls.html) |
| 01 | 从 ChatBot 到 Agent：大模型应用到底有哪些形态？ | [Markdown](01-llm-application-architecture.md) | [HTML](01-llm-application-architecture.html) |

## 发布节奏

建议按两条线推进：

- 主线连载：每周 1 篇，跟随书籍目录顺序发布。
- 工程短文：每周 0 到 1 篇，围绕示例代码、Checklist 或常见问题展开。

早期优先发布前 10 篇核心章节，形成稳定读者预期。每 4 到 6 篇可以做一次合集索引。

## 命名约定

```text
articles/wechat/<number>-<short-topic>.md
articles/wechat/<number>-<short-topic>.html
```

示例：

```text
articles/wechat/00-why-llm-apps-are-not-just-api-calls.md
articles/wechat/00-why-llm-apps-are-not-just-api-calls.html
```

其中 Markdown 文件用于版本管理和内容审阅，HTML 文件用于复制到微信公众号编辑器。

## 单篇结构

每篇公众号文章建议包含：

- 标题：比书籍章节更有问题感。
- 导语：说明这篇文章解决什么真实工程困惑。
- 场景：用一个 Demo 到生产的例子引入。
- 方法：提炼 3 到 5 个核心观点。
- 行动清单：给读者可以马上检查的事项。
- 延伸阅读：链接到书籍章节、示例代码或模板。

## 发布前检查

- [ ] 标题适合单篇传播，但没有制造误导。
- [ ] 文章能在 5 到 8 分钟内读完。
- [ ] 至少包含一个工程场景或反例。
- [ ] 技术结论和对应书籍章节一致。
- [ ] 已添加 GitHub 章节、示例或模板链接。
- [ ] 没有内部数据、客户信息、密钥或未授权截图。
