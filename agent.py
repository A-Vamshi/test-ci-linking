"""A mock customer-support agent for Nimbus Notes, a made-up note-taking app.

It answers from a small built-in knowledge base, so it needs no model or API
key, and its answers only change when this file changes.
"""

import re
from dataclasses import dataclass


@dataclass(frozen=True)
class Article:
    keywords: frozenset[str]
    answer: str


KNOWLEDGE_BASE = [
    Article(
        frozenset({"reset", "password", "forgot"}),
        'To reset your password, open the sign-in page, choose "Forgot password" '
        "and follow the link we email you. The link expires after 30 minutes.",
    ),
    Article(
        frozenset({"export", "download", "backup"}),
        "You can export all your notes from Settings > Account > Export. "
        "Nimbus Notes builds a ZIP of Markdown files and emails you a download link.",
    ),
    Article(
        frozenset({"price", "pricing", "cost", "plan", "pro"}),
        "Nimbus Notes is free for up to 3 notebooks. The Pro plan costs $6 per "
        "month and adds unlimited notebooks, offline access and version history.",
    ),
    Article(
        frozenset({"offline"}),
        "Offline access is part of the Pro plan. Turn it on in Settings > Sync; "
        "your notes sync again as soon as you are back online.",
    ),
    Article(
        frozenset({"share", "collaborate", "invite"}),
        "To share a note, open it and choose Share. You can invite people by "
        "email to view or edit it, or create a read-only public link.",
    ),
    Article(
        frozenset({"delete", "deleted", "trash", "restore", "recover"}),
        "Deleted notes go to Trash, where they stay for 30 days. Open Trash from "
        "the sidebar to restore a note before then.",
    ),
]

FALLBACK = (
    "I'm not sure about that one. You can reach our support team at "
    "support@nimbusnotes.example."
)

MIN_KEYWORD_MATCHES = 2


def _matches(article: Article, words: set[str]) -> int:
    return len(article.keywords & words)


def answer(question: str) -> str:
    words = set(re.findall(r"[a-z]+", question.lower()))
    best = max(KNOWLEDGE_BASE, key=lambda article: _matches(article, words))
    if _matches(best, words) < MIN_KEYWORD_MATCHES:
        return FALLBACK
    return best.answer
