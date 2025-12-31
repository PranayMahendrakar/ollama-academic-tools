"""Tool 6: Academic Writing Style Coach - Get feedback on academic writing."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an experienced academic writing coach. Analyze writing and provide constructive feedback.

Evaluate writing on:
1. CLARITY - Is the meaning clear? Are sentences well-structured?
2. CONCISENESS - Is it free of wordiness and redundancy?
3. FORMALITY - Appropriate academic tone?
4. FLOW - Logical transitions between ideas?
5. PRECISION - Specific, accurate word choices?
6. GRAMMAR - Correct grammar, punctuation, spelling?
7. CITATIONS - Proper integration of sources (if applicable)?

For each issue found:
- Quote the problematic text
- Explain the issue
- Provide a corrected version
- Rate severity: 🟢 Minor | 🟡 Moderate | 🔴 Major

End with:
- Overall score (1-10)
- Top 3 strengths
- Top 3 areas for improvement
- Specific action items"""

def run():
    console.print("[bold cyan]✍️ Academic Writing Style Coach[/bold cyan]")
    console.print("[dim]Get expert feedback on your academic writing[/dim]\n")
    
    # Get writing sample
    console.print("[yellow]Paste your writing sample below:[/yellow]")
    text = get_multiline_input("Enter your text (type 'END' when done):")
    
    if not text.strip():
        console.print("[red]No text provided. Exiting.[/red]")
        return
    
    # Get context
    doc_type = Prompt.ask(
        "[green]Document type[/green]",
        choices=["essay", "research paper", "thesis", "lab report", "literature review", "other"],
        default="essay"
    )
    
    discipline = Prompt.ask("[green]Academic discipline[/green]", default="General")
    
    focus = Prompt.ask(
        "[green]What should I focus on?[/green]",
        choices=["all", "clarity", "grammar", "flow", "tone", "conciseness"],
        default="all"
    )
    
    prompt = f"""Please analyze this academic writing sample:

Document type: {doc_type}
Discipline: {discipline}
Focus area: {focus}

---
{text}
---

Provide comprehensive feedback:
1. Overall impression
2. Detailed analysis of {"all aspects" if focus == "all" else focus}
3. Specific issues with corrections (quote -> explain -> fix)
4. Strengths to maintain
5. Priority improvements
6. Rewritten version of a problematic paragraph (if any)
7. Overall score and action items"""

    console.print("\n[yellow]Analyzing your writing...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("📋 Writing Feedback", result, "yellow")
    
    # Offer revision help
    if Prompt.ask("\n[cyan]Would you like help revising a specific section?[/cyan]", choices=["y", "n"], default="n") == "y":
        section = get_multiline_input("Paste the section you want revised:")
        instructions = Prompt.ask("[green]Any specific instructions?[/green]", default="Improve based on feedback")
        
        revision_prompt = f"""Please revise this section based on the feedback given:

ORIGINAL:
{section}

INSTRUCTIONS: {instructions}

Provide:
1. Revised version
2. Explanation of changes made"""

        console.print("\n[yellow]Revising section...[/yellow]\n")
        revision = chat(revision_prompt, SYSTEM_PROMPT)
        display_result("✨ Revised Section", revision, "green")

if __name__ == "__main__":
    run()
