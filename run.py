"""AgentCore entry point."""

from __future__ import annotations

import sys
from pathlib import Path

# Add project root to path so imports work
sys.path.insert(0, str(Path(__file__).resolve().parent))

# Load .env file
from dotenv import load_dotenv
load_dotenv(Path(__file__).resolve().parent / ".env")

import typer
from rich.console import Console
from rich.table import Table

from core.config import list_bots, load_bot

app = typer.Typer(help="AgentCore — lightweight multi-LLM agent framework")
console = Console()


@app.command()
def chat(bot: str = typer.Option(..., help="Bot name (e.g. researcher, coder)")):
    """Start an interactive chat session with a bot."""
    try:
        config = load_bot(bot)
    except FileNotFoundError as e:
        console.print(f"[bold red]Error:[/bold red] {e}")
        raise typer.Exit(1)

    from interfaces.cli import interactive_chat
    interactive_chat(config)


@app.command("list-bots")
def list_bots_cmd():
    """List all available bots."""
    bots = list_bots()
    if not bots:
        console.print("[dim]No bots found in bots/ directory.[/dim]")
        raise typer.Exit(0)

    table = Table(title="Available Bots")
    table.add_column("Name", style="bold cyan")
    table.add_column("Provider", style="green")
    table.add_column("Model")
    table.add_column("Tools")

    for name in bots:
        try:
            cfg = load_bot(name)
            table.add_row(
                cfg.name,
                cfg.llm.provider,
                cfg.llm.model,
                ", ".join(cfg.tools) or "-",
            )
        except Exception as e:
            table.add_row(name, f"[red]Error: {e}[/red]", "", "")

    console.print(table)


@app.command("one-shot")
def one_shot_cmd(
    bot: str = typer.Option(..., help="Bot name"),
    prompt: str = typer.Option(..., help="Prompt to send"),
):
    """Send a single prompt to a bot and print the response."""
    try:
        config = load_bot(bot)
    except FileNotFoundError as e:
        console.print(f"[bold red]Error:[/bold red] {e}")
        raise typer.Exit(1)

    from interfaces.cli import one_shot
    from rich.markdown import Markdown

    with console.status("[bold cyan]Thinking...[/bold cyan]"):
        try:
            response = one_shot(config, prompt)
        except Exception as e:
            console.print(f"[bold red]Error:[/bold red] {e}")
            raise typer.Exit(1)

    console.print(Markdown(response))


if __name__ == "__main__":
    app()
