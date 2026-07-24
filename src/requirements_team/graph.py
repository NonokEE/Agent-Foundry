"""LangGraph pipeline definition for the Requirements Intelligence team.

Graph structure:
    interview_node
        └── [parallel] tech_research_node, domain_research_node
                └── planning_node
"""

from __future__ import annotations

# TODO(M2+): Assemble the full graph once agent nodes are implemented.
#
# from langgraph.graph import StateGraph, END
# from langgraph.checkpoint.memory import MemorySaver
#
# from requirements_team.state import RequirementsState
# from requirements_team.agents.interview import interview_node
# from requirements_team.agents.tech_research import tech_research_node
# from requirements_team.agents.domain_research import domain_research_node
# from requirements_team.agents.planning import planning_node
#
# def build_graph(checkpointer=None):
#     builder = StateGraph(RequirementsState)
#     builder.add_node("interview", interview_node)
#     builder.add_node("tech_research", tech_research_node)
#     builder.add_node("domain_research", domain_research_node)
#     builder.add_node("planning", planning_node)
#
#     builder.set_entry_point("interview")
#     # fan-out to parallel research nodes
#     builder.add_edge("interview", "tech_research")
#     builder.add_edge("interview", "domain_research")
#     # fan-in: both must complete before planning
#     builder.add_edge("tech_research", "planning")
#     builder.add_edge("domain_research", "planning")
#     builder.add_edge("planning", END)
#
#     return builder.compile(checkpointer=checkpointer or MemorySaver())
