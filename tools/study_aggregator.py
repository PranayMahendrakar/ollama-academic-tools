"""Tool 3: Study Material Aggregator - Combine and structure study materials."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert at synthesizing and organizing study materials. Your task is to:

1. Take multiple sources of study material (notes, textbook excerpts, articles)
2. Identify overlapping concepts and unique contributions from each source
3. Merge them into a comprehensive, non-redundant study guide
4. Organize by topics and subtopics
5. Highlight areas where sources agree or disagree
6. Create a unified narrative that's easy to study from

Output format:
- Clear topic sections with headers
- Key concepts with definitions
- Important facts and figures
- Cross-references between topics
- Summary points for each section
- A master summary at the end"""

def run():
    console.print("[bold cyan]📚 Study Material Aggregator[/bold cyan]")
    console.print("[dim]Combine multiple sources into one comprehensive guide[/dim]\n")
    
    subject = Prompt.ask("[green]What subject are you studying?[/green]")
    
    materials = []
    console.print("\n[yellow]Add your study materials. You'll enter them one at a time.[/yellow]")
    
    source_num = 1
    while True:
        console.print(f"\n[cyan]--- Source {source_num} ---[/cyan]")
        source_name = Prompt.ask(f"Source name (e.g., 'Textbook Ch.3', 'Lecture Notes')", default=f"Source {source_num}")
        
        content = get_multiline_input(f"Paste content from '{source_name}' (type 'END' when done):")
        
        if content.strip():
            materials.append({"name": source_name, "content": content})
            source_num += 1
        
        if not Prompt.ask("\n[green]Add another source?[/green]", choices=["y", "n"], default="y") == "y":
            break
    
    if not materials:
        console.print("[red]No materials provided. Exiting.[/red]")
        return
    
    # Format materials for prompt
    formatted_materials = ""
    for i, mat in enumerate(materials, 1):
        formatted_materials += f"\n### SOURCE {i}: {mat['name']}\n{mat['content']}\n"
    
    prompt = f"""Subject: {subject}
Number of sources: {len(materials)}

Please aggregate and synthesize these study materials into a comprehensive study guide:

{formatted_materials}

Create:
1. A unified study guide organized by topic
2. Highlight where sources complement each other
3. Note any contradictions or different perspectives
4. Key takeaways from each source
5. A comprehensive summary"""

    console.print("\n[yellow]Aggregating study materials...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result(f"📖 Aggregated Study Guide: {subject}", result)
    
    if Prompt.ask("\n[cyan]Save to file?[/cyan]", choices=["y", "n"], default="n") == "y":
        filename = Prompt.ask("Filename", default=f"study_guide_{subject.lower().replace(' ', '_')}.md")
        with open(filename, 'w') as f:
            f.write(f"# Comprehensive Study Guide: {subject}\n\n{result}")
        console.print(f"[green]Saved to {filename}[/green]")

if __name__ == "__main__":
    run()
