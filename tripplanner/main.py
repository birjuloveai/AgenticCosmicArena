"""
Trip Planner — Main Entry Point
Multi-turn session with persistent memory.
"""

import os
import sys
from dotenv import load_dotenv
from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown
from rich.prompt import Prompt
from rich.table import Table

load_dotenv()
console = Console()


def check_api_key():
    if not os.environ.get("ANTHROPIC_API_KEY"):
        console.print("[red]Error:[/red] ANTHROPIC_API_KEY not set.")
        console.print("Copy .env.example to .env and add your key.")
        sys.exit(1)


def print_banner():
    console.print(Panel.fit(
        "[bold cyan]SFO Trip Planner[/bold cyan]\n"
        "[dim]Anthropic Workshop — Forward Deployed Engineers[/dim]\n"
        "[dim]March 23–29, 2026 · San Francisco, CA[/dim]",
        border_style="cyan",
    ))


def print_memory(session):
    """Display current trip notes stored in memory."""
    if not session.trip_notes:
        console.print("[dim]No trip notes saved yet.[/dim]\n")
        return

    table = Table(title="Trip Memory", border_style="yellow", show_lines=True)
    table.add_column("#", style="dim", width=3)
    table.add_column("Saved Note")
    for i, note in enumerate(session.trip_notes, 1):
        table.add_row(str(i), note)
    console.print(table)
    console.print()


def run_demo(session):
    """Run a set of demo queries to showcase multi-turn memory."""
    demo_queries = [
        "What's the weather forecast for SF during our trip (March 23-29)?",
        "Find hotels near Anthropic HQ in SoMa for 4 guests, check-in March 23, check-out March 29. Save the best option to memory.",
        "Based on the hotel you saved, build a full itinerary for our team of 5 for the week.",
    ]

    for query in demo_queries:
        console.print(f"\n[bold yellow]Query:[/bold yellow] {query}")
        console.print("[dim]─" * 60 + "[/dim]")

        try:
            result = session.chat(query, verbose=True)
            console.print(Markdown(result))
        except Exception as e:
            console.print(f"[red]Error:[/red] {e}")

        console.print()

    # Show what got saved to memory
    if session.trip_notes:
        print_memory(session)


def run_interactive(session):
    """Interactive REPL with multi-turn conversation and memory."""
    console.print(
        "\n[dim]Multi-turn conversation — context is kept across queries.[/dim]\n"
        "[dim]Commands: /memory  /clear  /quit[/dim]\n"
    )

    while True:
        # Show memory count in prompt when notes exist
        note_hint = f" [dim]({len(session.trip_notes)} notes)[/dim]" if session.trip_notes else ""
        try:
            query = Prompt.ask(f"[bold cyan]You{note_hint}[/bold cyan]")
        except (KeyboardInterrupt, EOFError):
            console.print("\n[dim]Goodbye![/dim]")
            break

        query = query.strip()

        if not query:
            continue

        if query.lower() in ("/quit", "/exit", "quit", "exit", "q"):
            console.print("[dim]Goodbye![/dim]")
            break

        if query.lower() == "/memory":
            print_memory(session)
            continue

        if query.lower() == "/clear":
            session.clear()
            console.print("[dim]Session cleared — history and memory reset.[/dim]\n")
            continue

        try:
            result = session.chat(query, verbose=True)
            console.print(f"\n[bold green]Agent:[/bold green]")
            console.print(Markdown(result))
            console.print()
        except Exception as e:
            console.print(f"[red]Error:[/red] {e}\n")


if __name__ == "__main__":
    check_api_key()
    print_banner()

    from agent import TripPlannerSession
    session = TripPlannerSession()

    mode = sys.argv[1] if len(sys.argv) > 1 else "interactive"

    if mode == "demo":
        run_demo(session)
    else:
        run_interactive(session)
