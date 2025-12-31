"""Tool 1: Lecture Note Organizer - Organize messy lecture notes into structured format."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert academic note organizer. Your task is to:
1. Take messy, unstructured lecture notes
2. Identify main topics and subtopics
3. Organize them into a clear hierarchical structure
4. Add section headers and bullet points
5. Highlight key concepts and definitions
6. Identify action items or things to review
7. Preserve all important information

Format your output as clean, well-organized markdown with:
- Clear headings (##, ###)
- Bullet points for lists
- **Bold** for key terms
- > Blockquotes for important definitions
- A summary section at the end"""

def run():
    console.print("[bold cyan]📝 Lecture Note Organizer[/bold cyan]")
    console.print("[dim]Transform messy notes into organized study material[/dim]\n")
    
    # Get subject/course
    subject = Prompt.ask("[green]What subject/course are these notes from?[/green]", default="General")
    
    # Get the messy notes
    notes = get_multiline_input("Paste your lecture notes below (type 'END' on a new line when done):")
    
    if not notes.strip():
        console.print("[red]No notes provided. Exiting.[/red]")
        return
    
    prompt = f"""Subject: {subject}

Please organize these lecture notes into a clear, structured format:

---
{notes}
---

Provide:
1. Organized notes with clear sections
2. Key concepts highlighted
3. A brief summary at the end
4. Any questions or topics that need clarification"""

    console.print("\n[yellow]Organizing your notes...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("📚 Organized Notes", result)
    
    # Offer to save
    if Prompt.ask("\n[cyan]Save to file?[/cyan]", choices=["y", "n"], default="n") == "y":
        filename = Prompt.ask("Filename", default="organized_notes.md")
        with open(filename, 'w') as f:
            f.write(f"# {subject} - Organized Notes\n\n{result}")
        console.print(f"[green]Saved to {filename}[/green]")

if __name__ == "__main__":
    run()
