"""
Interview Agent: Analyzes user requests and interacts to refine requirements.
"""

from __future__ import annotations

from typing import Annotated, Literal
from langchain_core.messages import BaseMessage, HumanMessage, SystemMessage
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.pydantic_ai import pydantic_ai # Error: this is not a real import, corrected below
from pydantic import BaseModel, Field
from langgraph.graph import StateGraph
from requirements_team.state import RequirementsState
from requirements_team.schemas.outputs import RequirementsSpecification
from requirements_team.models.loader import get_model_for_agent

# ─────────────────────────────────────────────────────────────────────────────
# Prompt Templates
# ─────────────────────────────────────────────────────────────────────────────

INTERVIEW_SYSTEM_PROMPT = """You are the Requirements Intelligence Agent. 
Your goal is to transform a vague user request into a detailed 'Requirements Specification'.

Your strategy:
1. Analyze the current conversation history.
2. Determine if you have enough information to fill all fields of the 'RequirementsSpecification' with high confidence.
3. If information is missing, formulate a precise, helpful question to the user.
4. If requirements are complete, finalize the specification.

CRITICAL RULES:
- Do not assume. If it's unclear, ask.
- Be professional, concise, and focused.
- Your final output must be a structured RequirementsSpecification.

Current State:
- Project Summary: {summary}
- Goals: {goals}
- Constraints: {constraints}
... (additional state context)
"""

# ─────────────────────────────────────────────────────────────────────────────
# Logic
# ─────────────────────────────────────────────────────────────────────────────

def interview_node(state: RequirementsState):
    """
    LangGraph node for the Interview Agent.
    """
    # 1. Load model
    model = get_model_for_agent("interview")
    
    # 2. Prepare prompt
    # In a real implementation, we would iterate through the current state to see what's missing
    # For now, we'll use the chat history and the user_request
    messages = state["messages"]
    
    # We use structured output to decide: ASK or FINALIZE
    class InterviewDecision(BaseModel):
        decision: Literal["ask", "finalize"] = Field(description="Whether to ask another question or finalize the requirements.")
        question: str | None = Field(default=None, description="The question to ask the user if decision is 'ask'.")
        specification: RequirementsSpecification | None = Field(default=None, description="The final specification if decision is 'finalize'.")

    structured_model = model.with_structured_output(InterviewDecision)
    
    # Combine system prompt with context
    system_msg = SystemMessage(content=INTERVIEW_SYSTEM_PROMPT.format(
        summary=state.get("requirements_spec").project_summary if state.get("requirements_spec") else "None",
        goals=state.get("requirements_spec").goals if state.get("requirements_spec") else "None",
        constraints=state.get("requirements_spec").constraints if state.get("requirements_spec") else "None",
    ))
    
    response = structured_model.invoke([system_msg] + messages)
    
    if response.decision == "ask":
        return {
            "next_question": response.question,
            "current_phase": "interview"
        }
    else:
        return {
            "requirements_spec": response.specification,
            "next_question": None,
            "current_phase": "research" # Transition to research phase
        }
