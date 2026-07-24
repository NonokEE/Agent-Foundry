"""Structured output contracts for each agent in the Requirements Intelligence pipeline.

These schemas define the interface between agents and serve as the
contract for the downstream Agent Builder in Phase 02.
"""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field


# ── Interview Agent Output ─────────────────────────────────────────────────────


class RequirementsSpecification(BaseModel):
    """Structured output of the Interview Agent."""

    # Core intent
    project_summary: str = Field(description="One-paragraph summary of what the user wants to build or accomplish.")
    problem_statement: str = Field(description="The underlying problem or need the request addresses.")

    # Scope
    goals: list[str] = Field(description="Explicit success conditions the output must satisfy.")
    non_goals: list[str] = Field(description="Things explicitly out of scope for this request.")
    target_users: list[str] = Field(description="Who will use or consume the final output.")

    # Requirements
    functional_requirements: list[str] = Field(description="What the output must do.")
    non_functional_requirements: list[str] = Field(description="Quality attributes: performance, security, usability, etc.")

    # Constraints and unknowns
    constraints: list[str] = Field(description="Hard limits: budget, tech stack, time, tooling, etc.")
    assumptions: list[str] = Field(description="Decisions made without explicit user confirmation.")
    open_questions: list[str] = Field(default_factory=list, description="Unresolved ambiguities that may affect execution.")

    # Completion signal
    deliverables: list[str] = Field(description="The concrete artifacts the user expects to receive.")
    acceptance_criteria: list[str] = Field(description="Verifiable conditions that define 'done'.")

    confidence: float = Field(ge=0.0, le=1.0, description="Interview agent's confidence that requirements are sufficiently captured.")


# ── Research Agent Outputs ─────────────────────────────────────────────────────


class TechRecommendation(BaseModel):
    name: str
    category: str = Field(description="e.g. framework, database, API, library")
    rationale: str
    alternatives: list[str] = Field(default_factory=list)


class TechResearchReport(BaseModel):
    """Output of the Tech Research Agent."""

    recommended_stack: list[TechRecommendation]
    implementation_notes: list[str]
    risks: list[str]
    sources: list[str] = Field(default_factory=list)


class DomainResearchReport(BaseModel):
    """Output of the Domain Research Agent."""

    domain_overview: str
    key_concepts: list[str]
    relevant_examples: list[str]
    ux_considerations: list[str] = Field(default_factory=list)
    sources: list[str] = Field(default_factory=list)


class ResearchReport(BaseModel):
    """Combined output passed to the Planning Agent."""

    tech: TechResearchReport
    domain: DomainResearchReport


# ── Planning Agent Output ──────────────────────────────────────────────────────


class Risk(BaseModel):
    description: str
    severity: Literal["low", "medium", "high"]
    mitigation: str


class ExecutionStep(BaseModel):
    step: int
    title: str
    description: str
    dependencies: list[int] = Field(default_factory=list, description="Step numbers this step depends on.")
    estimated_complexity: Literal["low", "medium", "high"]


class AgentRole(BaseModel):
    name: str
    responsibility: str
    required_tools: list[str] = Field(default_factory=list)
    suggested_model_tier: Literal["local", "standard", "advanced"]


class AgentTeamBlueprint(BaseModel):
    topology: Literal["sequential", "parallel", "hierarchical", "mixed"]
    agents: list[AgentRole]
    coordination_notes: str = ""


class WorkOrder(BaseModel):
    """The final output of Phase 01 and the primary input to Phase 02 (Agent Builder).

    This is NOT a deliverable — it is an execution contract.
    """

    # Context
    project_summary: str
    problem_statement: str

    # Scope
    goals: list[str]
    non_goals: list[str]
    target_users: list[str]

    # Requirements
    functional_requirements: list[str]
    non_functional_requirements: list[str]

    # Constraints and unknowns
    constraints: list[str]
    assumptions: list[str]
    open_questions: list[str]
    risks: list[Risk]

    # Output definition
    deliverables: list[str]
    acceptance_criteria: list[str]

    # Research-backed guidance
    recommended_tech_stack: list[TechRecommendation]
    domain_context: list[str]

    # Execution blueprint
    agent_team_blueprint: AgentTeamBlueprint
    execution_plan: list[ExecutionStep]

    # Meta
    complexity: Literal["low", "medium", "high"]
    confidence: float = Field(ge=0.0, le=1.0)
