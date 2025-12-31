"""Tool 4: Research Gap Identifier - Find gaps and opportunities in research topics."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are a research methodology expert specializing in identifying research gaps. Your task is to:

1. Analyze the provided research topic and any existing literature summaries
2. Identify potential gaps in current research
3. Suggest unexplored angles and questions
4. Evaluate feasibility of researching each gap
5. Provide guidance on how to explore these gaps

For each gap identified, provide:
- Clear description of the gap
- Why it matters (significance)
- Potential research questions
- Suggested methodology approaches
- Feasibility assessment (difficulty, resources needed)
- Potential contribution to the field

Rate gaps by:
⭐ = Incremental contribution
⭐⭐ = Moderate contribution  
⭐⭐⭐ = Significant contribution"""

def run():
    console.print("[bold cyan]🔍 Research Gap Identifier[/bold cyan]")
    console.print("[dim]Discover unexplored areas in your research field[/dim]\n")
    
    # Get research area
    field = Prompt.ask("[green]What is your research field/area?[/green]")
    topic = Prompt.ask("[green]What specific topic are you investigating?[/green]")
    
    # Get existing knowledge
    console.print("\n[yellow]Provide context about what's already known (optional but helpful):[/yellow]")
    existing = get_multiline_input("Enter summary of existing research, key findings, or 'END' to skip:")
    
    # Get constraints
    level = Prompt.ask(
        "[green]What academic level?[/green]",
        choices=["undergraduate", "masters", "phd", "postdoc"],
        default="undergraduate"
    )
    
    prompt = f"""Research Field: {field}
Specific Topic: {topic}
Academic Level: {level}

{"Existing Research Summary:" + chr(10) + existing if existing.strip() else "No existing research summary provided."}

Please identify research gaps and opportunities:

1. Analyze the current state of research in this area
2. Identify 5-7 potential research gaps
3. For each gap, provide:
   - Description and significance
   - Potential research questions (2-3)
   - Suggested methodology
   - Feasibility for {level} level
   - Contribution rating (⭐ to ⭐⭐⭐)
4. Recommend the top 2-3 most promising gaps to pursue
5. Suggest next steps for exploring these gaps"""

    console.print("\n[yellow]Identifying research gaps...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result(f"🔬 Research Gaps: {topic}", result, "magenta")
    
    if Prompt.ask("\n[cyan]Save to file?[/cyan]", choices=["y", "n"], default="n") == "y":
        filename = Prompt.ask("Filename", default=f"research_gaps_{topic.lower().replace(' ', '_')}.md")
        with open(filename, 'w') as f:
            f.write(f"# Research Gap Analysis: {topic}\n\nField: {field}\n\n{result}")
        console.print(f"[green]Saved to {filename}[/green]")

if __name__ == "__main__":
    run()
