from __future__ import annotations

import json
import math
import re
import sys
from dataclasses import dataclass
from typing import Iterable


@dataclass(frozen=True)
class Document:
    doc_id: str
    title: str
    text: str


DOCUMENTS = [
    Document(
        doc_id="rag-001",
        title="RAG 基本流程",
        text=(
            "RAG 会先根据用户问题检索外部知识库，再把相关片段放入模型上下文。"
            "一个典型流程包括文档解析、切分、检索、重排、生成和引用。"
        ),
    ),
    Document(
        doc_id="rag-002",
        title="引用与可追溯性",
        text=(
            "企业知识库问答需要提供引用，因为用户需要知道答案依据来自哪里。"
            "引用可以帮助人工复核、定位错误片段，并满足审计和合规要求。"
        ),
    ),
    Document(
        doc_id="rag-003",
        title="权限过滤",
        text=(
            "RAG 系统在检索阶段就应该执行权限过滤，避免模型看到用户无权访问的文档。"
            "权限不应只写在 Prompt 中，而应由应用系统和检索服务共同保证。"
        ),
    ),
    Document(
        doc_id="rag-004",
        title="评测方法",
        text=(
            "RAG 评测需要拆开看检索质量和生成质量。检索可以评估命中率、召回率和引用准确性，"
            "生成可以评估答案是否忠实于上下文。"
        ),
    ),
]


TOKEN_RE = re.compile(r"[A-Za-z0-9_]+|[\u4e00-\u9fff]")
SENTENCE_RE = re.compile(r"(?<=[。！？.!?])")
STOPWORDS = {"rag", "系", "统", "为", "什", "么", "的", "了", "和", "是", "在", "需", "要"}


def tokenize(text: str) -> list[str]:
    tokens = [token.lower() for token in TOKEN_RE.findall(text)]
    filtered = [token for token in tokens if token not in STOPWORDS]
    return filtered or tokens


def build_idf(documents: Iterable[Document]) -> dict[str, float]:
    docs = list(documents)
    doc_count = len(docs)
    frequencies: dict[str, int] = {}
    for doc in docs:
        for token in set(tokenize(doc.text + " " + doc.title)):
            frequencies[token] = frequencies.get(token, 0) + 1
    return {
        token: math.log((doc_count + 1) / (frequency + 1)) + 1
        for token, frequency in frequencies.items()
    }


def score_document(query_tokens: set[str], document: Document, idf: dict[str, float]) -> float:
    doc_tokens = tokenize(document.title + " " + document.text)
    if not query_tokens or not doc_tokens:
        return 0.0

    term_frequency: dict[str, int] = {}
    for token in doc_tokens:
        term_frequency[token] = term_frequency.get(token, 0) + 1

    score = 0.0
    for token in query_tokens:
        score += term_frequency.get(token, 0) * idf.get(token, 1.0)
    return score / math.sqrt(len(doc_tokens))


def retrieve(query: str, top_k: int = 2) -> list[tuple[Document, float]]:
    query_tokens = set(tokenize(query))
    idf = build_idf(DOCUMENTS)
    ranked = [
        (document, score_document(query_tokens, document, idf))
        for document in DOCUMENTS
    ]
    return [
        item
        for item in sorted(ranked, key=lambda item: item[1], reverse=True)[:top_k]
        if item[1] > 0
    ]


def split_sentences(text: str) -> list[str]:
    return [part.strip() for part in SENTENCE_RE.split(text) if part.strip()]


def select_evidence_sentences(query: str, documents: list[Document]) -> list[str]:
    query_tokens = set(tokenize(query))
    candidates: list[tuple[str, int]] = []
    for document in documents:
        for sentence in split_sentences(document.text):
            overlap = len(query_tokens.intersection(tokenize(sentence)))
            candidates.append((f"{sentence}（来源：{document.doc_id}）", overlap))

    selected = [
        sentence
        for sentence, overlap in sorted(candidates, key=lambda item: item[1], reverse=True)
        if overlap > 0
    ]
    return selected[:3]


def answer(query: str) -> dict[str, object]:
    retrieved = retrieve(query)
    if not retrieved:
        return {
            "answer": "没有在当前知识库中找到足够相关的内容，建议补充资料或转人工确认。",
            "citations": [],
        }

    documents = [document for document, _score in retrieved]
    evidence = select_evidence_sentences(query, documents)
    return {
        "answer": " ".join(evidence),
        "citations": [
            {
                "doc_id": document.doc_id,
                "title": document.title,
                "score": round(score, 4),
            }
            for document, score in retrieved
        ],
    }


def main() -> None:
    query = " ".join(sys.argv[1:]) or "RAG 系统为什么需要引用？"
    print(json.dumps({"query": query, **answer(query)}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
