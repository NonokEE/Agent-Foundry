"""Planning Agent — synthesises requirements and research into a WorkOrder.

Receives both RequirementsSpecification and ResearchReport and produces
a validated WorkOrder as structured output.
"""

from __future__ import annotations

# TODO(M4): Implement planning agent
#
# Responsibilities:
#   - Combine RequirementsSpecification + ResearchReport
#   - Generate WorkOrder via LLM structured output (with_structured_output)
#   - Validate output against WorkOrder schema
#   - Retry up to settings.planning.max_validation_retries on failure
#   - Record model metadata in work_order_meta


def planning_node(state):
    raise NotImplementedError("Planning agent not yet implemented (M4)")
