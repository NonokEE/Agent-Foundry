# ADR-001: Sequential Pipeline with Parallel Research

**Status:** Accepted  
**Date:** 2026-07-24

## Context

The Requirements Intelligence pipeline needs to orchestrate three distinct
phases — interview, research, and planning — each with different interaction
patterns and resource requirements.

## Decision

Use a **sequential pipeline** (LangGraph `StateGraph`) where:

1. `Interview Agent` runs first with Human-in-the-Loop (`interrupt()`)
2. `Tech Research` and `Domain Research` run in **parallel** (LangGraph `Send()` or fan-out edges)
3. `Planning Agent` runs last once both research nodes complete

## Rationale

- **Predictability over flexibility**: The 3-phase sequence has a fixed
  dependency order. A Supervisor pattern adds routing overhead with no benefit.
- **Parallel research**: Tech and domain research are independent, so
  parallelising them reduces latency without complicating the graph.
- **interrupt() support**: Sequential graphs with a checkpointer cleanly
  support pausing and resuming mid-interview.

## Consequences

- Phase order is fixed. Dynamic re-routing is not supported in Phase 01.
- A checkpointer (MemorySaver or SqliteSaver) is required for the
  Human-in-the-Loop interview loop.
- The graph must handle the fan-in from two parallel research nodes before
  invoking the planning node.
