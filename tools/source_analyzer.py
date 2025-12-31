"""Tool 9: Source Credibility Analyzer - Evaluate source reliability and quality."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert in evaluating academic and informational source credibility.

Use the CRAAP Test framework:
- Currency: Timeliness of information
- Relevance: Importance to your needs
- Authority: Source of the information
- Accuracy: Reliability, truthfulness, correctness
- Purpose: Reason the information exists

Also evaluate:
- Peer review status
- Publication reputation
- Author credentials
- Potential bias
- Evidence quality
- Methodology (if applicable)

Scoring (1-5 for each category):
⭐ = Poor/Unreliable
⭐⭐ = Below Average
⭐⭐⭐ = Average/Acceptable
⭐⭐⭐⭐ = Good/Reliable
⭐⭐⭐⭐⭐ = Excellent/Highly Reliable

Provide overall recommendation:
✅ HIGHLY CREDIBLE - Use confidently
⚠️ MODERATELY CREDIBLE - Use with caution, verify claims
❌ LOW CREDIBILITY - Avoid or use only with strong verification"""

def run():
    console.print("[bold cyan]🔍 Source Credibility Analyzer[/bold cyan]")
    console.print("[dim]Evaluate the reliability of your sources[/dim]\n")
    
    # Get source information
    source_type = Prompt.ask(
        "[green]Source type[/green]",
        choices=["article", "website", "book", "journal", "news", "social media", "video", "other"],
        default="article"
    )
    
    console.print("\n[yellow]Enter source details:[/yellow]")
    title = Prompt.ask("[green]Title/Name of source[/green]")
    author = Prompt.ask("[green]Author(s)[/green]", default="Unknown")
    publication = Prompt.ask("[green]Publisher/Publication/Website[/green]", default="Unknown")
    date = Prompt.ask("[green]Publication date[/green]", default="Unknown")
    url = Prompt.ask("[green]URL (if applicable)[/green]", default="N/A")
    
    # Optional: paste content for deeper analysis
    console.print("\n[yellow]Optionally paste excerpt or abstract for deeper analysis:[/yellow]")
    content = get_multiline_input("Paste content (or just type 'END' to skip):")
    
    # Research context
    research_topic = Prompt.ask("\n[green]What research topic is this for?[/green]", default="General research")
    
    prompt = f"""Evaluate the credibility of this source:

SOURCE DETAILS:
- Type: {source_type}
- Title: {title}
- Author(s): {author}
- Publication: {publication}
- Date: {date}
- URL: {url}

{"CONTENT EXCERPT:" + chr(10) + content if content.strip() else "No content provided for analysis."}

RESEARCH CONTEXT: {research_topic}

Provide a comprehensive credibility analysis:

1. CRAAP TEST SCORES (rate each 1-5 with explanation):
   - Currency
   - Relevance (to {research_topic})
   - Authority
   - Accuracy
   - Purpose

2. ADDITIONAL FACTORS:
   - Publication/source reputation
   - Potential biases
   - Evidence quality (if content provided)

3. OVERALL ASSESSMENT:
   - Total credibility score (out of 25)
   - Credibility rating (Highly Credible / Moderately Credible / Low Credibility)
   - Recommendation for use

4. RED FLAGS (if any):
   - List any concerning indicators

5. SUGGESTIONS:
   - How to verify claims
   - Alternative sources to consider"""

    console.print("\n[yellow]Analyzing source credibility...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result(f"📊 Credibility Analysis: {title[:50]}...", result, "yellow")
    
    # Offer to analyze more sources
    if Prompt.ask("\n[cyan]Analyze another source?[/cyan]", choices=["y", "n"], default="n") == "y":
        run()

if __name__ == "__main__":
    run()
