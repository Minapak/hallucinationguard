"""Optional LLM and embedding hooks.

Everything in this package works without a model (rules only). When a
service passes an ``LLM`` the bank uses it for fact extraction, observation
summaries, reflection and wiki prose; results are marked ``llm:<model>``.

Trimmed copy (2026-12-21, see __init__): only what ``Wiki`` and the stores use
remains in this file; the text above describes the full module.
"""

from __future__ import annotations

import json
import re
from typing import Any, Protocol


class LLM(Protocol):
    model: str

    def complete(self, system: str, user: str, max_tokens: int = 800) -> str: ...


def parse_json_block(text: str) -> Any:
    """Parse the first JSON object in a model reply (tolerates code fences)."""
    m = re.search(r"\{.*\}", text or "", re.S)
    if not m:
        return None
    try:
        return json.loads(m.group(0))
    except json.JSONDecodeError:
        return None


