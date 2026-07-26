"""
CLI entry point for Agent Foundry Phase 01.
"""

import os
import uuid
from rich.console import Console
from rich.panel import Panel
from langchain_core.messages import HumanMessage

from requirements_team.graph import build_graph

console = Console()

def main():
    console.print(Panel("[bold blue]⚒️ Agent Foundry — Requirements Intelligence[/bold blue]\n[white]From vague intent to executable agent teams.[/white]"))
    
    # Initialize graph
    graph = build_graph()
    
    # Setup session
    session_id = str(uuid.uuid4())
    config = {"configurable": {"thread_id": session_id}}
    
    # Initial request
    user_request = console.input("[bold green]👤 요청을 입력하세요: [/bold green]")
    
    # Initial state
    initial_state = {
        "messages": [HumanMessage(content=user_request)],
        "user_request": user_request,
        "session_id": session_id
    }
    
    # Execution loop
    while True:
        # Run the graph
        # Note: In a real HITL, we'd use graph.invoke() and then handle the interrupt.
        # For this prototype, we simulate the loop by running the graph and checking the state.
        result = graph.invoke(initial_state, config=config)
        
        # Check for next question
        next_q = result.get("next_question")
        if next_q:
            console.print(f"\n[bold magenta][Interview Agent][/bold magenta] {next_q}")
            user_answer = console.input("[bold green]👤 답변: [/bold green]")
            
            # Add answer to messages and rerun
            initial_state["messages"].append(HumanMessage(content=user_answer))
        else:
            # Requirements are finalized
            console.print("\n[bold green]✓ 요구사항 분석이 완료되었습니다![/bold green]")
            spec = result.get("requirements_spec")
            if spec:
                console.print(Panel(f"[white]{spec.project_summary}[/white]\n\n[yellow]Goals:[/yellow] {spec.goals}", title="Requirements Specification"))
            break

if __name__ == "__main__":
    main()
