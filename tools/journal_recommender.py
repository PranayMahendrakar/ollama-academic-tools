"""Tool 14: Journal Publication Recommender - Find suitable journals for your research."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert academic publishing advisor with knowledge of academic journals across disciplines.

When recommending journals, consider:
1. SCOPE & FIT: Does the journal publish this type of research?
2. IMPACT FACTOR: Journal reputation and citation metrics
3. ACCEPTANCE RATE: How selective is the journal?
4. REVIEW TIME: How long from submission to decision?
5. OPEN ACCESS: Publication model and fees
6. AUDIENCE: Who reads this journal?
7. INDEXING: Where is the journal indexed?

Categories of journals to consider:
- Top-tier/flagship journals (high impact, very selective)
- Strong discipline journals (respected, moderate selectivity)
- Specialized/niche journals (focused scope)
- Interdisciplinary journals (cross-field research)
- Open access journals (broader accessibility)
- Regional journals (geographic focus)

For each recommendation, provide:
- Journal name
- Publisher
- Scope fit assessment
- Typical impact factor range
- Estimated acceptance rate
- Approximate review time
- Open access options
- Why it's a good fit
- Potential concerns"""

def run():
    console.print("[bold cyan]📰 Journal Publication Recommender[/bold cyan]")
    console.print("[dim]Find the right journal for your research[/dim]\n")
    
    # Get research details
    console.print("[yellow]Tell me about your research:[/yellow]\n")
    
    field = Prompt.ask("[green]Primary field/discipline[/green]")
    subfield = Prompt.ask("[green]Subfield or specialty[/green]", default="General")
    
    title = Prompt.ask("[green]Paper title (working title is fine)[/green]")
    
    console.print("\n[yellow]Enter your abstract or paper summary:[/yellow]")
    abstract = get_multiline_input("Enter abstract (type 'END' when done):")
    
    # Research characteristics
    methodology = Prompt.ask(
        "[green]Research type[/green]",
        choices=["empirical-quantitative", "empirical-qualitative", "theoretical", "review", "mixed-methods", "case-study", "meta-analysis"],
        default="empirical-quantitative"
    )
    
    novelty = Prompt.ask(
        "[green]Novelty level[/green]",
        choices=["groundbreaking", "significant", "incremental", "replication"],
        default="significant"
    )
    
    # Preferences
    console.print("\n[cyan]--- Your Preferences ---[/cyan]")
    
    priority = Prompt.ask(
        "[green]What's most important to you?[/green]",
        choices=["impact-factor", "fast-review", "acceptance-chance", "open-access", "balanced"],
        default="balanced"
    )
    
    open_access = Prompt.ask(
        "[green]Open access preference[/green]",
        choices=["required", "preferred", "no-preference", "avoid-fees"],
        default="no-preference"
    )
    
    timeline = Prompt.ask(
        "[green]Publication timeline[/green]",
        choices=["urgent (< 3 months)", "normal (3-6 months)", "flexible (6+ months)"],
        default="normal (3-6 months)"
    )
    
    career_stage = Prompt.ask(
        "[green]Career stage[/green]",
        choices=["undergraduate", "masters", "phd-student", "postdoc", "faculty", "industry"],
        default="phd-student"
    )
    
    prompt = f"""Recommend journals for this research paper:

RESEARCH DETAILS:
- Field: {field}
- Subfield: {subfield}
- Title: {title}
- Methodology: {methodology}
- Novelty: {novelty}

ABSTRACT:
{abstract if abstract.strip() else "Not provided"}

AUTHOR PREFERENCES:
- Priority: {priority}
- Open Access: {open_access}
- Timeline: {timeline}
- Career Stage: {career_stage}

Please provide:

1. TOP RECOMMENDATIONS (5-7 journals)
   For each journal:
   - 📰 Journal Name (Publisher)
   - 🎯 Scope Fit: [Excellent/Good/Moderate]
   - 📊 Impact Factor Range: [approximate]
   - ✅ Acceptance Rate: [approximate %]
   - ⏱️ Review Time: [typical duration]
   - 💰 Open Access: [options and fees]
   - 👍 Why Recommended
   - ⚠️ Considerations

2. TIERED STRATEGY
   - Tier 1 (Reach): High-impact, worth trying
   - Tier 2 (Target): Good fit, reasonable chance
   - Tier 3 (Safety): Higher acceptance rate

3. JOURNALS TO AVOID
   - Predatory journals in this field
   - Red flags to watch for

4. SUBMISSION TIPS
   - How to tailor for top choices
   - Cover letter suggestions
   - Timing considerations

5. ALTERNATIVE VENUES
   - Conferences to consider
   - Preprint servers
   - Special issues to watch for"""

    console.print("\n[yellow]Finding suitable journals...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result(f"📰 Journal Recommendations: {title[:40]}...", result, "blue")
    
    # Save option
    if Prompt.ask("\n[cyan]Save recommendations?[/cyan]", choices=["y", "n"], default="y") == "y":
        filename = Prompt.ask("Filename", default="journal_recommendations.md")
        with open(filename, 'w') as f:
            f.write(f"# Journal Recommendations\n\n")
            f.write(f"**Paper:** {title}\n")
            f.write(f"**Field:** {field} / {subfield}\n\n")
            f.write(result)
        console.print(f"[green]Saved to {filename}[/green]")

if __name__ == "__main__":
    run()
