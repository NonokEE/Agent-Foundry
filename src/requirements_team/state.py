"""Shared LangGraph state for the Requirements Intelligence pipeline."""

from __future__ import annotations

from datetime import datetime
from typing import Annotated

from langgraph.graph import MessagesState
from pydantic import BaseModel, Field

from requirements_team.schemas.outputs import (
    RequirementsSpecification,
    ResearchReport,
    WorkOrder,
)


class DocMeta(BaseModel):
    """Metadata attached to each agent output."""

    created_at: datetime = Field(default_factory=datetime.utcnow)
    model_used: str = ""
    token_count: int | None = None


class PipelineError(BaseModel):
    phase: str
    message: str
    occurred_at: datetime = Field(default_factory=datetime.utcnow)


class RequirementsState(MessagesState):
    """Single source of truth passed between all nodes in the graph."""

    # ── Session ────────────────────────────────────────────────────
    session_id: str = ""
    model_profile: str = "default"

    # ── User input ─────────────────────────────────────────────────
    user_request: str = ""

    # ── Phase 1 — Interview ────────────────────────────────────────
    requirements_spec: RequirementsSpecification | None = None
    requirements_meta: DocMeta | None = None
    next_question: str | None = None

    # ── Phase 2 — Research ────────────────────────────────────────
    research_report: ResearchReport | None = None
    research_meta: DocMeta | None = None

    # ── Phase 3 — Planning ────────────────────────────────────────
    work_order: WorkOrder | None = None
    work_order_meta: DocMeta | None = None

    # ── Diagnostics ───────────────────────────────────────────────
    current_phase: str = "interview"
    errors: list[PipelineError] = Field(default_factory=list)
