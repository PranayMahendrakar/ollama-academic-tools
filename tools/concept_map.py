"""Tool 2: Concept Map Generator - Create visual concept maps from topics."""

from .base import console, chat, display_result, Prompt

SYSTEM_PROMPT = """You are a concept mapping expert. Create clear, text-based concept maps showing relationships between ideas.

Use this ASCII format for concept maps:
```
                    [MAIN CONCEPT]
                          │
          ┌───────────────┼───────────────┐
          ▼               ▼               ▼
    [Concept A]     [Concept B]     [Concept C]
         │               │               │
    ┌────┴────┐     ┌────┴────┐     ┌────┴────┐
    ▼         ▼     ▼         ▼     ▼         ▼
 [Sub A1] [Sub A2] [Sub B1] [Sub B2] [Sub C1] [Sub C2]
```

Also provide:
1. A legend explaining relationship types (─ hierarchy, ═ association, ─ ─ weak link)
2. Brief descriptions of each concept
3. Key relationships between concepts
4. Learning objectives based on the map"""

def run():
    console.print("[bold cyan]🗺️ Concept Map Generator[/bold cyan]")
    console.print("[dim]Visualize relationships between concepts[/dim]\n")
    
    # Get the main topic
    topic = Prompt.ask("[green]Enter the main topic/concept[/green]")
    
    # Get depth preference
    depth = Prompt.ask(
        "[green]Map depth[/green]",
        choices=["basic", "detailed", "comprehensive"],
        default="detailed"
    )
    
    # Optional: specific subtopics
    subtopics = Prompt.ask(
        "[green]Any specific subtopics to include? (comma-separated, or press Enter to skip)[/green]",
        default=""
    )
    
    prompt = f"""Create a concept map for: {topic}

Depth level: {depth}
{"Subtopics to include: " + subtopics if subtopics else "Include all relevant subtopics"}

Generate:
1. An ASCII concept map showing hierarchies and relationships
2. A legend for the map symbols
3. Brief explanations of each concept (2-3 sentences)
4. Key relationships and connections to highlight
5. 3-5 learning objectives based on this concept map"""

    console.print("\n[yellow]Generating concept map...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result(f"🗺️ Concept Map: {topic}", result, "blue")
    
    # Offer to save
    if Prompt.ask("\n[cyan]Save to file?[/cyan]", choices=["y", "n"], default="n") == "y":
        filename = Prompt.ask("Filename", default=f"concept_map_{topic.lower().replace(' ', '_')}.md")
        with open(filename, 'w') as f:
            f.write(f"# Concept Map: {topic}\n\n{result}")
        console.print(f"[green]Saved to {filename}[/green]")

if __name__ == "__main__":
    run()
