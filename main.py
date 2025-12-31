#!/usr/bin/env python3
"""
Ollama Academic Tools - 15 AI-Powered Academic Assistants
Run: python main.py
"""

import sys
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt, IntPrompt

console = Console()

TOOLS = {
    1: ("Lecture Note Organizer", "tools.lecture_organizer", "Organize messy lecture notes into structured format"),
    2: ("Concept Map Generator", "tools.concept_map", "Generate text-based concept maps from topics"),
    3: ("Study Material Aggregator", "tools.study_aggregator", "Combine and structure study materials"),
    4: ("Research Gap Identifier", "tools.research_gap", "Find gaps in research topics"),
    5: ("Thesis Statement Refiner", "tools.thesis_refiner", "Improve and strengthen thesis statements"),
    6: ("Academic Writing Coach", "tools.writing_coach", "Get feedback on academic writing style"),
    7: ("Flashcard Creator", "tools.flashcard_creator", "Create spaced repetition flashcards"),
    8: ("Citation Converter", "tools.citation_converter", "Convert between citation styles"),
    9: ("Source Credibility Analyzer", "tools.source_analyzer", "Analyze source reliability"),
    10: ("Interdisciplinary Connector", "tools.interdisciplinary", "Find connections between fields"),
    11: ("Exam Revision Scheduler", "tools.exam_scheduler", "Create optimized study schedules"),
    12: ("Literature Review Assistant", "tools.lit_review", "Help structure literature reviews"),
    13: ("Podcast Summarizer", "tools.podcast_summarizer", "Summarize academic podcasts/lectures"),
    14: ("Journal Recommender", "tools.journal_recommender", "Recommend journals for publication"),
    15: ("Vocabulary Builder", "tools.vocab_builder", "Build technical vocabulary"),
}

def show_menu():
    console.clear()
    console.print(Panel.fit(
        "[bold cyan]🎓 Ollama Academic Tools[/bold cyan]\n"
        "[dim]15 AI-Powered Tools for College Students[/dim]",
        border_style="cyan"
    ))
    
    table = Table(show_header=True, header_style="bold magenta")
    table.add_column("#", style="cyan", width=4)
    table.add_column("Tool", style="green", width=30)
    table.add_column("Description", style="dim")
    
    for num, (name, _, desc) in TOOLS.items():
        table.add_row(str(num), name, desc)
    
    table.add_row("0", "Exit", "Quit the application")
    console.print(table)
    console.print()

def run_tool(choice: int):
    if choice == 0:
        console.print("[yellow]Goodbye! Happy studying! 📚[/yellow]")
        sys.exit(0)
    
    if choice not in TOOLS:
        console.print("[red]Invalid choice. Please try again.[/red]")
        return
    
    name, module_path, _ = TOOLS[choice]
    console.print(f"\n[bold green]Starting {name}...[/bold green]\n")
    
    try:
        module = __import__(module_path, fromlist=['run'])
        module.run()
    except ImportError as e:
        console.print(f"[red]Error loading module: {e}[/red]")
    except Exception as e:
        console.print(f"[red]Error running tool: {e}[/red]")
    
    console.print("\n[dim]Press Enter to return to menu...[/dim]")
    input()

def main():
    # Check Ollama connection
    try:
        import ollama
        ollama.list()
        console.print("[green]✓ Ollama connected successfully[/green]\n")
    except Exception as e:
        console.print(f"[red]✗ Ollama not running. Please start Ollama first.[/red]")
        console.print(f"[dim]Run: ollama serve[/dim]\n")
        console.print(f"[dim]Error: {e}[/dim]")
        sys.exit(1)
    
    while True:
        show_menu()
        try:
            choice = IntPrompt.ask("Select a tool", default=0)
            run_tool(choice)
        except KeyboardInterrupt:
            console.print("\n[yellow]Goodbye![/yellow]")
            break

if __name__ == "__main__":
    main()
