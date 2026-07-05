from __future__ import annotations

import json
import sys
from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class PatternAdvice:
    pattern: str
    confidence: str
    why: str
    system_responsibilities: list[str]


PATTERN_RESPONSIBILITIES = {
    "ChatBot": ["prompt_versioning", "conversation_context", "basic_logging", "content_safety"],
    "RAG": ["document_ingestion", "retrieval", "citation", "permission_filtering", "refusal_policy"],
    "Tool Calling": ["tool_schema", "argument_validation", "authorization", "audit_log", "idempotency"],
    "Copilot": ["page_context", "workflow_state", "permission_inheritance", "inline_confirmation"],
    "Agent Workflow": ["task_state", "planning", "step_validation", "human_approval", "trace_and_recovery"],
}


KEYWORDS = {
    "RAG": ["制度", "文档", "知识库", "资料", "引用", "手册", "政策", "检索"],
    "Tool Calling": ["查询", "创建", "发送", "退款", "审批", "派单", "修改", "更新", "通知"],
    "Copilot": ["页面", "当前客户", "CRM", "后台", "工作台", "选中", "表单", "系统里"],
    "Agent Workflow": ["多步骤", "一批", "自动派单", "生成报告", "分析", "补充信息", "计划", "执行"],
}


def classify(requirement: str) -> list[PatternAdvice]:
    matches: list[PatternAdvice] = []

    for pattern, words in KEYWORDS.items():
        hits = [word for word in words if word.lower() in requirement.lower()]
        if hits:
            matches.append(
                PatternAdvice(
                    pattern=pattern,
                    confidence="high" if len(hits) >= 2 else "medium",
                    why=f"命中关键词：{', '.join(hits)}",
                    system_responsibilities=PATTERN_RESPONSIBILITIES[pattern],
                )
            )

    if not matches:
        matches.append(
            PatternAdvice(
                pattern="ChatBot",
                confidence="medium",
                why="没有明显外部知识、业务动作或多步骤任务信号，可先按生成式对话入口处理。",
                system_responsibilities=PATTERN_RESPONSIBILITIES["ChatBot"],
            )
        )

    if len(matches) > 1 and not any(item.pattern == "Agent Workflow" for item in matches):
        patterns = " + ".join(item.pattern for item in matches)
        matches.append(
            PatternAdvice(
                pattern="Composite Application",
                confidence="medium",
                why=f"需求同时包含多个应用形态：{patterns}",
                system_responsibilities=[
                    "orchestration",
                    "cross_component_trace",
                    "permission_boundary",
                    "fallback_strategy",
                ],
            )
        )

    return matches


def main() -> None:
    requirement = " ".join(sys.argv[1:]) or "基于公司制度回答员工年假问题，并给出引用"
    result = {
        "requirement": requirement,
        "advice": [asdict(item) for item in classify(requirement)],
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

