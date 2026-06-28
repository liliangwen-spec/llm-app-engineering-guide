# 05. Prompt Engineering 工程化：模板、变量、版本和测试

> 状态：草稿。

## 本章目标

把 Prompt 从临时文本变成可维护、可测试、可评审和可回滚的工程资产。

## Prompt 是接口

Prompt 不只是写给模型看的说明，它也是应用和模型之间的接口。接口一旦不稳定，业务行为
就会不稳定。工程团队应该像管理代码一样管理关键 Prompt。

## 模板化

把固定指令、变量和上下文分开：

```text
system instruction
task instruction
input variables
retrieved context
output format
safety rules
```

模板化的好处是：

- 避免在代码中散落大段 Prompt。
- 支持变量校验。
- 支持版本对比和回滚。
- 方便评审和测试。

## 变量设计

Prompt 变量要有明确含义和边界。常见变量包括：

- `user_question`
- `conversation_summary`
- `retrieved_context`
- `user_role`
- `output_schema`
- `locale`

变量进入 Prompt 前应完成转义、长度限制和敏感信息检查。

## 版本管理

关键 Prompt 建议带版本号，例如：

```text
rag_answer_v1
rag_answer_v2
ticket_classifier_v3
```

日志中记录 Prompt 版本后，才能回答这些问题：

- 哪个版本导致效果变差？
- 某个用户反馈对应哪个 Prompt？
- 是否可以按灰度比例发布新版本？

## 测试方式

Prompt 测试可以从轻到重分为：

- 快照测试：固定输入下输出是否保持基本结构。
- Schema 测试：结构化字段是否完整。
- 规则测试：是否遵守拒答、引用和长度要求。
- 评测集测试：在真实样例上计算通过率。
- 人工评审：对边界案例做定性判断。

## 常见问题

- 指令过多，模型无法稳定遵守。
- 示例和规则互相冲突。
- 把权限判断写在 Prompt 里，而不是应用层。
- 没有记录版本，无法复盘效果变化。
- 没有测试集，只靠主观感觉调 Prompt。

## 检查清单

- [ ] Prompt 是否独立于业务代码管理？
- [ ] 是否定义了输入变量和输出格式？
- [ ] 是否有版本号和变更说明？
- [ ] 是否有覆盖核心场景的测试样例？
- [ ] 是否记录 Prompt 版本到模型调用日志？

