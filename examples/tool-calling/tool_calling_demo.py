from __future__ import annotations

import json
import re
import sys
from dataclasses import dataclass
from typing import Any, Callable


ORDERS = {
    "A1001": {"status": "paid", "amount": 128.0, "owner": "user-001"},
    "A1002": {"status": "shipped", "amount": 59.0, "owner": "user-001"},
}


@dataclass(frozen=True)
class Tool:
    name: str
    description: str
    schema: dict[str, Any]
    handler: Callable[[dict[str, Any]], dict[str, Any]]
    requires_confirmation: bool = False


def search_order(arguments: dict[str, Any]) -> dict[str, Any]:
    order_id = arguments["order_id"]
    order = ORDERS.get(order_id)
    if not order:
        return {"found": False, "order_id": order_id}
    return {"found": True, "order_id": order_id, **order}


def create_refund_request(arguments: dict[str, Any]) -> dict[str, Any]:
    order_id = arguments["order_id"]
    order = ORDERS.get(order_id)
    if not order:
        return {"created": False, "reason": "order_not_found"}
    if arguments["amount"] > order["amount"]:
        return {"created": False, "reason": "amount_exceeds_order_total"}
    return {
        "created": True,
        "refund_id": f"RF-{order_id}",
        "order_id": order_id,
        "amount": arguments["amount"],
        "reason": arguments["reason"],
        "status": "pending_review",
    }


def create_support_ticket(arguments: dict[str, Any]) -> dict[str, Any]:
    return {
        "created": True,
        "ticket_id": "TCK-2026-0001",
        "category": arguments["category"],
        "priority": arguments["priority"],
        "summary": arguments["summary"],
    }


TOOLS = {
    "search_order": Tool(
        name="search_order",
        description="查询订单状态和金额",
        schema={
            "required": {"order_id": str},
            "properties": {"order_id": {"pattern": r"^[A-Z]\d{4}$"}},
        },
        handler=search_order,
    ),
    "create_refund_request": Tool(
        name="create_refund_request",
        description="创建退款申请",
        schema={
            "required": {"order_id": str, "amount": float, "reason": str},
            "properties": {
                "order_id": {"pattern": r"^[A-Z]\d{4}$"},
                "amount": {"minimum": 0.01},
                "reason": {"min_length": 2},
            },
        },
        handler=create_refund_request,
        requires_confirmation=True,
    ),
    "create_support_ticket": Tool(
        name="create_support_ticket",
        description="创建客服工单",
        schema={
            "required": {"category": str, "summary": str, "priority": str},
            "properties": {
                "category": {"enum": ["billing", "technical", "account", "other"]},
                "priority": {"enum": ["low", "medium", "high"]},
                "summary": {"min_length": 4},
            },
        },
        handler=create_support_ticket,
    ),
}


def plan_tool_call(user_text: str) -> dict[str, Any]:
    order_match = re.search(r"[A-Z]\d{4}", user_text.upper())
    order_id = order_match.group(0) if order_match else "A1001"

    if "退款" in user_text:
        return {
            "name": "create_refund_request",
            "arguments": {
                "order_id": order_id,
                "amount": extract_amount(user_text),
                "reason": extract_reason(user_text),
            },
        }

    if "订单" in user_text or "查询" in user_text:
        return {"name": "search_order", "arguments": {"order_id": order_id}}

    return {
        "name": "create_support_ticket",
        "arguments": {
            "category": "other",
            "priority": "medium",
            "summary": user_text[:80],
        },
    }


def extract_reason(user_text: str) -> str:
    marker = "原因"
    if marker in user_text:
        reason = user_text.split(marker, 1)[1].strip(" ：:，,。")
        return reason.removeprefix("是") or "用户申请退款"
    return "用户申请退款"


def extract_amount(user_text: str) -> float:
    amount_match = re.search(r"(?:退款|退|金额)[^\d]{0,12}(\d+(?:\.\d+)?)\s*元", user_text)
    if not amount_match:
        amount_match = re.search(r"(\d+(?:\.\d+)?)\s*元", user_text)
    return float(amount_match.group(1)) if amount_match else 0.0


def validate_arguments(tool: Tool, arguments: dict[str, Any]) -> list[str]:
    errors: list[str] = []

    for field, expected_type in tool.schema["required"].items():
        if field not in arguments:
            errors.append(f"missing required field: {field}")
            continue
        if not isinstance(arguments[field], expected_type):
            errors.append(f"invalid type for {field}: expected {expected_type.__name__}")

    for field, rules in tool.schema.get("properties", {}).items():
        if field not in arguments:
            continue
        value = arguments[field]
        if "pattern" in rules and not re.match(rules["pattern"], str(value)):
            errors.append(f"invalid format for {field}")
        if "minimum" in rules and isinstance(value, (int, float)) and value < rules["minimum"]:
            errors.append(f"{field} must be >= {rules['minimum']}")
        if "min_length" in rules and isinstance(value, str) and len(value) < rules["min_length"]:
            errors.append(f"{field} is too short")
        if "enum" in rules and value not in rules["enum"]:
            errors.append(f"{field} must be one of {rules['enum']}")

    return errors


def execute(user_text: str, user_id: str = "user-001") -> dict[str, Any]:
    tool_call = plan_tool_call(user_text)
    tool = TOOLS.get(tool_call["name"])
    if not tool:
        return {"status": "rejected", "reason": "unknown_tool", "tool_call": tool_call}

    errors = validate_arguments(tool, tool_call["arguments"])
    audit_log = {
        "user_id": user_id,
        "tool_name": tool.name,
        "arguments": tool_call["arguments"],
        "requires_confirmation": tool.requires_confirmation,
    }

    if errors:
        return {
            "status": "rejected",
            "reason": "invalid_arguments",
            "errors": errors,
            "tool_call": tool_call,
            "audit_log": audit_log,
        }

    if tool.requires_confirmation:
        audit_log["confirmation"] = "simulated_approved_for_demo"

    result = tool.handler(tool_call["arguments"])
    return {
        "status": "completed",
        "tool_call": tool_call,
        "tool_result": result,
        "audit_log": audit_log,
    }


def main() -> None:
    user_text = " ".join(sys.argv[1:]) or "帮我查询订单 A1001"
    print(json.dumps({"user_text": user_text, **execute(user_text)}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
