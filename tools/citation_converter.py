"""Tool 8: Citation Style Converter - Convert between citation formats."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are a citation formatting expert familiar with all major citation styles.

You can convert between:
- APA 7th Edition
- MLA 9th Edition
- Chicago (Notes-Bibliography & Author-Date)
- Harvard
- IEEE
- Vancouver
- AMA
- Turabian
- CSE
- OSCOLA (legal)

For each citation conversion:
1. Parse the source information from the input
2. Convert to the target format with perfect accuracy
3. Show in-text citation format
4. Show reference list/bibliography format
5. Note any style-specific requirements

Handle these source types:
- Books (single/multiple authors, edited volumes)
- Journal articles
- Websites
- Conference papers
- Theses/dissertations
- Reports
- Videos/podcasts
- Social media

Always double-check formatting details like:
- Capitalization rules
- Punctuation
- Italics/quotes
- Author name formats
- Date formats
- DOI/URL requirements"""

CITATION_STYLES = [
    "APA 7th",
    "MLA 9th", 
    "Chicago Notes",
    "Chicago Author-Date",
    "Harvard",
    "IEEE",
    "Vancouver",
    "AMA"
]

def run():
    console.print("[bold cyan]📚 Citation Style Converter[/bold cyan]")
    console.print("[dim]Convert citations between academic formats[/dim]\n")
    
    # Get mode
    mode = Prompt.ask(
        "[green]What would you like to do?[/green]",
        choices=["convert", "create", "batch"],
        default="convert"
    )
    
    if mode == "convert":
        convert_citation()
    elif mode == "create":
        create_citation()
    else:
        batch_convert()

def convert_citation():
    """Convert existing citation to different style."""
    console.print("\n[yellow]Paste the citation(s) to convert:[/yellow]")
    citation = get_multiline_input("Enter citation(s) (type 'END' when done):")
    
    if not citation.strip():
        console.print("[red]No citation provided.[/red]")
        return
    
    # Current style
    console.print(f"\n[cyan]Available styles: {', '.join(CITATION_STYLES)}[/cyan]")
    from_style = Prompt.ask("[green]Current citation style (or 'unknown')[/green]", default="unknown")
    to_style = Prompt.ask("[green]Convert to style[/green]", default="APA 7th")
    
    prompt = f"""Convert this citation:

FROM STYLE: {from_style}
TO STYLE: {to_style}

CITATION:
{citation}

Provide:
1. Extracted source information (type, authors, title, etc.)
2. Converted reference list entry in {to_style} format
3. In-text citation format for {to_style}
4. Any notes about the conversion"""

    console.print("\n[yellow]Converting citation...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result(f"📝 Converted to {to_style}", result)

def create_citation():
    """Create a new citation from source details."""
    console.print("\n[cyan]Enter source details:[/cyan]")
    
    source_type = Prompt.ask(
        "[green]Source type[/green]",
        choices=["book", "journal", "website", "conference", "thesis", "report", "video", "other"],
        default="journal"
    )
    
    # Get details based on type
    details = {"type": source_type}
    
    details["authors"] = Prompt.ask("[green]Author(s) (comma-separated)[/green]")
    details["title"] = Prompt.ask("[green]Title[/green]")
    details["year"] = Prompt.ask("[green]Year[/green]")
    
    if source_type == "book":
        details["publisher"] = Prompt.ask("[green]Publisher[/green]")
        details["edition"] = Prompt.ask("[green]Edition (if not first)[/green]", default="")
    elif source_type == "journal":
        details["journal"] = Prompt.ask("[green]Journal name[/green]")
        details["volume"] = Prompt.ask("[green]Volume[/green]")
        details["issue"] = Prompt.ask("[green]Issue[/green]", default="")
        details["pages"] = Prompt.ask("[green]Pages[/green]")
        details["doi"] = Prompt.ask("[green]DOI[/green]", default="")
    elif source_type == "website":
        details["website"] = Prompt.ask("[green]Website name[/green]")
        details["url"] = Prompt.ask("[green]URL[/green]")
        details["access_date"] = Prompt.ask("[green]Access date[/green]")
    
    to_style = Prompt.ask("\n[green]Output style[/green]", default="APA 7th")
    
    prompt = f"""Create a citation in {to_style} format from these details:

{details}

Provide:
1. Full reference list entry
2. In-text citation (narrative and parenthetical)
3. Any additional notes"""

    console.print("\n[yellow]Creating citation...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result(f"📝 Citation in {to_style}", result)

def batch_convert():
    """Convert multiple citations at once."""
    console.print("\n[yellow]Paste all citations to convert (one per line or separated clearly):[/yellow]")
    citations = get_multiline_input("Enter citations (type 'END' when done):")
    
    if not citations.strip():
        console.print("[red]No citations provided.[/red]")
        return
    
    console.print(f"\n[cyan]Available styles: {', '.join(CITATION_STYLES)}[/cyan]")
    to_style = Prompt.ask("[green]Convert all to style[/green]", default="APA 7th")
    
    prompt = f"""Convert all these citations to {to_style} format:

{citations}

For each citation, provide:
1. Original → Converted format
2. In-text citation

List them all clearly numbered."""

    console.print("\n[yellow]Converting citations...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result(f"📚 Batch Converted to {to_style}", result)
    
    if Prompt.ask("\n[cyan]Save to file?[/cyan]", choices=["y", "n"], default="n") == "y":
        filename = Prompt.ask("Filename", default="converted_citations.md")
        with open(filename, 'w') as f:
            f.write(f"# Citations in {to_style}\n\n{result}")
        console.print(f"[green]Saved to {filename}[/green]")

if __name__ == "__main__":
    run()
