"""Domain Research Agent — investigates domain context and examples.

Runs in parallel with tech_research after the Interview Agent
produces a RequirementsSpecification.
"""

from __future__ import annotations

# TODO(M3): Implement domain research agent
#
# Responsibilities:
#   - Parse RequirementsSpecification for domain / subject matter
#   - Generate targeted Tavily search queries
#   - Synthesise results into DomainResearchReport
#   - Surface UX patterns and relevant examples


def domain_research_node(state):
    raise NotImplementedError("Domain research agent not yet implemented (M3)")
