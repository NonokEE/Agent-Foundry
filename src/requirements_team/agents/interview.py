"""Interview Agent — elicits and structures user requirements.

Uses a Human-in-the-Loop pattern via LangGraph interrupt() to ask
clarifying questions until requirements are sufficiently captured.
"""

from __future__ import annotations

# TODO(M2): Implement interview agent
#
# Responsibilities:
#   - Maintain a conversational loop with the user
#   - Use interrupt() for each clarifying question
#   - Optionally search the web (Tavily) for context before asking
#   - Emit a structured completion signal when requirements are sufficient
#   - Produce a validated RequirementsSpecification
#
# Key design notes:
#   - LLM evaluates after each turn: {"continue": bool, "reason": str}
#   - Max turns enforced from config/settings.yaml (interview.max_turns)
#   - All assumptions and open questions must be explicitly recorded


def interview_node(state):
    raise NotImplementedError("Interview agent not yet implemented (M2)")
