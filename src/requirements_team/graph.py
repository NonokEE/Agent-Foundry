"""
LangGraph pipeline definition for the Requirements Intelligence team.

Graph structure:
    interview_node
        └── [parallel] tech_research_node, domain_research_node
                └── planning_node
"""

from __future__ import annotations

from langgraph.graph import StateGraph, END
from langgraph.checkpoint.memory import MemorySaver

from requirements_team.state import RequirementsState
from requirements_team.agents.interview import interview_node

# Note: Other nodes are not implemented yet, so we use placeholders for the flow.
def tech_research_node(state: RequirementsState):
    print("[Graph] Tech Research placeholder")
    return {"current_phase": "planning"}

def domain_research_node(state: RequirementsState):
    print("[Graph] Domain Research placeholder")
    return {"current_phase": "planning"}

def planning_node(state: RequirementsState):
    print("[Graph] Planning placeholder")
    return {"current_phase": "complete"}

def build_graph(checkpointer=None):
    builder = StateGraph(RequirementsState)
    
    builder.add_node("interview", interview_node)
    builder.add_node("tech_research", tech_research_node)
    builder.add_node("domain_research", domain_research_node)
    builder.add_node("planning", planning_node)

    builder.set_entry_point("interview")
    
    # Conditional edge: only move to research if requirements_spec is filled
    def should_continue(state: RequirementsState):
        if state.get("requirements_spec") is not None:
            return "research"
        return "interview"

    builder.add_conditional_edges(
        "interview",
        should_continue,
        {
            "research": ["tech_research", "domain_research"],
            "interview": END # In a real HITL, we'd stop here and wait for user input
        }
    )
    
    # Parallel research fan-in to planning
    builder.add_edge("tech_research", "planning")
    builder.add_edge("domain_research", "planning")
    builder.add_edge("planning", END)

    return builder.compile(checkpointer=checkpointer or MemorySaver())
