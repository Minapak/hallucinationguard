"""Shared memory layer for SwiftQuantum services — the wiki part only.

This copy is trimmed for HallucinationGuard (2026-12-21): it keeps ``Wiki``
(ingest / query / lint) and the stores it runs on. ``MemoryBank`` and
everything only it used (recall scoring, fact extraction, model clients,
time-range parsing, profile types) were removed here; they live on in the
original module. Pure Python; SQLAlchemy is optional. Attribution: NOTICE.md.
"""

from .store import InMemoryStore, MemoryStore, SQLStore, WikiPage, create_tables
from .types import MemoryUnit
from .wiki import IngestReport, LintIssue, Wiki, WikiHit, slugify

__version__ = "1.0.0"

__all__ = [
    "InMemoryStore", "MemoryStore", "SQLStore", "WikiPage", "create_tables", "MemoryUnit",
    "IngestReport", "LintIssue", "Wiki", "WikiHit", "slugify",
]
