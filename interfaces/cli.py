"""Rich-based interactive CLI for AgentCore."""

from __future__ import annotations

from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel

from core.config import BotConfig
from core.engine import AgentEngine

console = Console()


def interactive_chat(config: BotConfig) -> None:
    """Run an interactive chat session with a bot."""
    engine = AgentEngine(config)

    console.print(
        Panel(
            f"[bold]{config.name}[/bold] | {config.llm.provider}:{config.llm.model}\n"
            f"Tools: {', '.join(config.tools) or 'none'}",
            title="AgentCore",
            border_style="blue",
        )
    )
    console.print("[dim]Type 'exit' or 'quit' to end. '/clear' to reset memory.[/dim]\n")

    while True:
        try:
            user_input = console.input("[bold green]You>[/bold green] ").strip()
        except (EOFError, KeyboardInterrupt):
            console.print("\n[dim]Goodbye![/dim]")
            break

        if not user_input:
            continue
        if user_input.lower() in ("exit", "quit"):
            console.print("[dim]Goodbye![/dim]")
            break
        if user_input == "/clear":
            engine.reset_memory()
            console.print("[dim]Memory cleared.[/dim]\n")
            continue

        with console.status("[bold cyan]Thinking...[/bold cyan]"):
            try:
                response = engine.chat(user_input)
            except Exception as e:
                console.print(f"[bold red]Error:[/bold red] {e}\n")
                continue

        console.print()
        console.print(Markdown(response))
        console.print()


def one_shot(config: BotConfig, prompt: str) -> str:
    """Send a single prompt and return the response."""
    engine = AgentEngine(config)
    response = engine.chat(prompt)
    return response
