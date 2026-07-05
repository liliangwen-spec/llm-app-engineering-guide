from __future__ import annotations

import json
import sys
import time
import uuid
from dataclasses import asdict, dataclass
from typing import Iterable, Protocol


class LLMProvider(Protocol):
    name: str

    def complete(self, request: "LLMRequest") -> str:
        ...

    def stream(self, request: "LLMRequest") -> Iterable[str]:
        ...


@dataclass(frozen=True)
class LLMRequest:
    user_input: str
    system_prompt: str = "你是一个严谨的大模型应用工程助手。"
    model: str = "mock-small"
    prompt_version: str = "demo_prompt_v1"
    timeout_seconds: float = 3.0


@dataclass(frozen=True)
class LLMUsage:
    input_tokens: int
    output_tokens: int
    estimated_cost: float


@dataclass(frozen=True)
class LLMResponse:
    request_id: str
    provider: str
    model: str
    prompt_version: str
    text: str
    latency_ms: int
    usage: LLMUsage
    retries: int
    status: str = "ok"


class LLMClientError(Exception):
    error_type = "unknown_error"
    retryable = False


class TemporaryProviderError(LLMClientError):
    error_type = "temporary_provider_error"
    retryable = True


class TimeoutLLMError(LLMClientError):
    error_type = "timeout"
    retryable = True


class MockProvider:
    name = "mock-provider"

    def __init__(self) -> None:
        self.fail_next = False

    def complete(self, request: LLMRequest) -> str:
        if self.fail_next:
            self.fail_next = False
            raise TemporaryProviderError("simulated temporary provider failure")
        if "RAG" in request.user_input or "rag" in request.user_input:
            return "RAG 会先检索外部知识，再让模型基于证据回答。"
        return "大模型应用不是一次 API 调用，而是一套包含调用、评测、观测和治理的工程系统。"

    def stream(self, request: LLMRequest) -> Iterable[str]:
        text = self.complete(request)
        for word in text:
            yield word


class LLMClient:
    def __init__(self, provider: LLMProvider, max_retries: int = 2) -> None:
        self.provider = provider
        self.max_retries = max_retries

    def complete(self, request: LLMRequest) -> LLMResponse:
        request_id = str(uuid.uuid4())
        started_at = time.perf_counter()
        retries = 0

        while True:
            try:
                text = self._call_with_timeout(request)
                latency_ms = int((time.perf_counter() - started_at) * 1000)
                return LLMResponse(
                    request_id=request_id,
                    provider=self.provider.name,
                    model=request.model,
                    prompt_version=request.prompt_version,
                    text=text,
                    latency_ms=latency_ms,
                    usage=estimate_usage(request, text),
                    retries=retries,
                )
            except LLMClientError as exc:
                if not exc.retryable or retries >= self.max_retries:
                    raise
                retries += 1

    def stream(self, request: LLMRequest) -> Iterable[str]:
        for token in self.provider.stream(request):
            yield token

    def _call_with_timeout(self, request: LLMRequest) -> str:
        started_at = time.perf_counter()
        text = self.provider.complete(request)
        elapsed = time.perf_counter() - started_at
        if elapsed > request.timeout_seconds:
            raise TimeoutLLMError("model call exceeded timeout")
        return text


def estimate_tokens(text: str) -> int:
    return max(1, len(text) // 2)


def estimate_usage(request: LLMRequest, output_text: str) -> LLMUsage:
    input_tokens = estimate_tokens(request.system_prompt + request.user_input)
    output_tokens = estimate_tokens(output_text)
    estimated_cost = round((input_tokens * 0.000001) + (output_tokens * 0.000002), 6)
    return LLMUsage(
        input_tokens=input_tokens,
        output_tokens=output_tokens,
        estimated_cost=estimated_cost,
    )


def response_to_json(response: LLMResponse) -> str:
    return json.dumps(asdict(response), ensure_ascii=False, indent=2)


def main() -> None:
    mode = sys.argv[1] if len(sys.argv) > 1 else "complete"
    user_input = " ".join(sys.argv[2:]) or "为什么大模型应用不只是调 API？"

    provider = MockProvider()
    client = LLMClient(provider=provider)
    request = LLMRequest(user_input=user_input)

    if mode == "retry":
        provider.fail_next = True
        print(response_to_json(client.complete(request)))
        return

    if mode == "stream":
        for chunk in client.stream(request):
            print(chunk, end="", flush=True)
        print()
        return

    if mode == "complete":
        print(response_to_json(client.complete(request)))
        return

    raise SystemExit(f"unknown mode: {mode}")


if __name__ == "__main__":
    main()

