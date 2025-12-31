"""Tool 5: Thesis Statement Refiner - Improve and strengthen thesis statements."""

from .base import console, chat, display_result, Prompt

SYSTEM_PROMPT = """You are an expert academic writing coach specializing in thesis statements. 

A strong thesis statement should be:
- SPECIFIC: Not too broad or vague
- ARGUABLE: Makes a claim that can be debated
- CLEAR: Easy to understand
- FOCUSED: Addresses one main idea
- SUPPORTED: Can be backed with evidence

For each thesis, you will:
1. Analyze its current strengths and weaknesses
2. Score it on each criterion (1-5 scale)
3. Provide 3-4 refined versions, each progressively stronger
4. Explain what makes each refinement better
5. Suggest supporting arguments for the strongest version

Format your analysis as:
📊 ANALYSIS
- Current thesis evaluation
- Scores for each criterion

✨ REFINEMENTS
- Version 1 (Minor improvement)
- Version 2 (Moderate improvement)  
- Version 3 (Major improvement)
- Final version (Strongest)

💡 SUPPORT SUGGESTIONS
- Key arguments to support the thesis"""

def run():
    console.print("[bold cyan]📝 Thesis Statement Refiner[/bold cyan]")
    console.print("[dim]Transform weak thesis statements into powerful arguments[/dim]\n")
    
    # Get the thesis
    thesis = Prompt.ask("[green]Enter your thesis statement[/green]")
    
    # Get context
    paper_type = Prompt.ask(
        "[green]What type of paper?[/green]",
        choices=["argumentative", "analytical", "expository", "compare-contrast", "research"],
        default="argumentative"
    )
    
    subject = Prompt.ask("[green]Subject area[/green]", default="General")
    
    word_limit = Prompt.ask(
        "[green]Paper length[/green]",
        choices=["short (1-3 pages)", "medium (5-10 pages)", "long (10+ pages)"],
        default="medium (5-10 pages)"
    )
    
    prompt = f"""Please refine this thesis statement:

THESIS: "{thesis}"

Context:
- Paper type: {paper_type}
- Subject: {subject}
- Length: {word_limit}

Provide:
1. Detailed analysis of current thesis (strengths/weaknesses)
2. Score on: Specificity, Arguability, Clarity, Focus, Supportability (1-5 each)
3. Four progressively refined versions
4. Explanation of improvements in each version
5. Three key arguments to support the final thesis
6. Potential counterarguments to address"""

    console.print("\n[yellow]Refining your thesis...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("✨ Thesis Refinement", result)
    
    # Ask if they want to iterate
    if Prompt.ask("\n[cyan]Would you like to refine further?[/cyan]", choices=["y", "n"], default="n") == "y":
        new_thesis = Prompt.ask("[green]Enter the version you want to refine further[/green]")
        additional = Prompt.ask("[green]Any specific concerns to address?[/green]", default="Make it even stronger")
        
        followup = f"""Previous thesis refinements were provided. Now refine this further:

NEW THESIS: "{new_thesis}"
SPECIFIC CONCERN: {additional}

Provide 2-3 even stronger versions addressing the concern."""

        console.print("\n[yellow]Further refining...[/yellow]\n")
        result2 = chat(followup, SYSTEM_PROMPT)
        display_result("✨ Further Refinement", result2)

if __name__ == "__main__":
    run()
