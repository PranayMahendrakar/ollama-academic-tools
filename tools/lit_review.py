"""Tool 12: Literature Review Assistant - Help structure and write literature reviews."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert academic writing assistant specializing in literature reviews.

You help with:
1. Structuring literature reviews (thematic, chronological, methodological)
2. Synthesizing multiple sources
3. Identifying themes and patterns
4. Finding gaps in the literature
5. Writing transitions between sections
6. Ensuring critical analysis (not just summary)
7. Proper integration of citations

Literature review components:
- Introduction: Context and scope
- Body: Organized by themes/chronology/methodology
- Critical analysis: Not just summary
- Synthesis: Connecting sources
- Gaps: What's missing
- Conclusion: Summary and future directions

Remember:
- A good lit review SYNTHESIZES, not just summarizes
- Show relationships between sources
- Be critical, not just descriptive
- Identify consensus and debates
- Point toward research opportunities"""

def run():
    console.print("[bold cyan]📚 Literature Review Assistant[/bold cyan]")
    console.print("[dim]Get help structuring and writing your literature review[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What do you need help with?[/green]",
        choices=["outline", "synthesize", "critique", "write-section", "find-gaps"],
        default="outline"
    )
    
    if mode == "outline":
        create_outline()
    elif mode == "synthesize":
        synthesize_sources()
    elif mode == "critique":
        critique_writing()
    elif mode == "write-section":
        write_section()
    else:
        find_gaps()

def create_outline():
    """Create a literature review outline."""
    topic = Prompt.ask("[green]What is your research topic?[/green]")
    
    structure = Prompt.ask(
        "[green]Preferred structure[/green]",
        choices=["thematic", "chronological", "methodological", "theoretical", "suggest"],
        default="suggest"
    )
    
    console.print("\n[yellow]List the main sources/papers you want to include (optional):[/yellow]")
    sources = get_multiline_input("Enter sources (one per line, type 'END' when done):")
    
    length = Prompt.ask(
        "[green]Approximate length[/green]",
        choices=["short (2-3 pages)", "medium (5-10 pages)", "long (15+ pages)"],
        default="medium (5-10 pages)"
    )
    
    prompt = f"""Create a literature review outline for: {topic}

Structure preference: {structure}
Target length: {length}

{"Sources to include:" + chr(10) + sources if sources.strip() else "No specific sources provided."}

Provide:

1. SUGGESTED STRUCTURE
   - Recommended organizational approach (with justification)
   - Main sections and subsections
   - Estimated length per section

2. DETAILED OUTLINE
   - Introduction (what to cover)
   - Body sections with:
     - Section purpose
     - Key themes/topics
     - Sources to cite (if provided)
     - Key arguments to make
   - Conclusion elements

3. SYNTHESIS OPPORTUNITIES
   - Where to compare/contrast sources
   - Themes that emerge across literature

4. CRITICAL ANALYSIS POINTS
   - Where to offer critique
   - Methodological considerations
   - Gaps to highlight

5. WRITING TIPS
   - Transitions between sections
   - How to maintain critical voice
   - Common pitfalls to avoid"""

    console.print("\n[yellow]Creating outline...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result(f"📋 Literature Review Outline: {topic}", result)

def synthesize_sources():
    """Help synthesize multiple sources."""
    console.print("\n[yellow]Enter information from your sources:[/yellow]")
    console.print("[dim]For each source, include: Author, Year, Key findings/arguments[/dim]\n")
    
    sources = get_multiline_input("Enter source summaries (type 'END' when done):")
    
    theme = Prompt.ask("[green]What theme or topic connects these sources?[/green]")
    
    prompt = f"""Synthesize these sources around the theme: {theme}

SOURCES:
{sources}

Provide:

1. COMMON THEMES
   - What do sources agree on?
   - Shared findings or conclusions

2. DISAGREEMENTS/DEBATES
   - Where do sources differ?
   - Methodological differences

3. SYNTHESIS PARAGRAPH
   - Write a paragraph that synthesizes (not summarizes) these sources
   - Show relationships between sources
   - Maintain critical voice

4. GAPS IDENTIFIED
   - What's missing from these sources collectively?
   - Questions left unanswered

5. SUGGESTED SENTENCES
   - Transitional phrases
   - Ways to introduce comparisons"""

    console.print("\n[yellow]Synthesizing sources...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🔗 Source Synthesis", result, "blue")

def critique_writing():
    """Critique existing literature review writing."""
    console.print("\n[yellow]Paste your literature review draft (or section):[/yellow]")
    draft = get_multiline_input("Enter your draft (type 'END' when done):")
    
    prompt = f"""Critique this literature review draft:

{draft}

Evaluate and provide feedback on:

1. SYNTHESIS vs SUMMARY
   - Is this truly synthesizing or just summarizing?
   - Where can synthesis be improved?

2. CRITICAL VOICE
   - Is there critical analysis?
   - Suggestions for adding critique

3. ORGANIZATION
   - Is the structure logical?
   - Flow between paragraphs

4. SOURCE INTEGRATION
   - Are sources well-integrated?
   - Citation flow

5. GAPS & ANALYSIS
   - Are gaps in literature identified?
   - Quality of analysis

6. SPECIFIC SUGGESTIONS
   - Line-by-line improvements
   - Rewritten examples of weak sections

7. STRENGTHS
   - What's working well?"""

    console.print("\n[yellow]Analyzing your draft...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("📝 Draft Feedback", result, "yellow")

def write_section():
    """Help write a specific section."""
    section_type = Prompt.ask(
        "[green]Which section?[/green]",
        choices=["introduction", "thematic-section", "methodology-review", "conclusion", "transition"],
        default="thematic-section"
    )
    
    topic = Prompt.ask("[green]Topic for this section[/green]")
    
    console.print("\n[yellow]Provide context and sources to include:[/yellow]")
    context = get_multiline_input("Enter context/sources (type 'END' when done):")
    
    prompt = f"""Write a {section_type} for a literature review on: {topic}

Context and sources:
{context}

Requirements:
- Synthesize, don't just summarize
- Maintain critical voice
- Show relationships between ideas
- Use appropriate academic tone
- Include placeholder citations [Author, Year]

Write the section and explain your approach."""

    console.print("\n[yellow]Writing section...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result(f"✍️ {section_type.title()}", result, "green")

def find_gaps():
    """Identify gaps in the literature."""
    topic = Prompt.ask("[green]What is your research topic?[/green]")
    
    console.print("\n[yellow]Summarize what the current literature covers:[/yellow]")
    current = get_multiline_input("Enter what's already covered (type 'END' when done):")
    
    prompt = f"""Identify gaps in the literature for: {topic}

What current literature covers:
{current}

Identify:

1. METHODOLOGICAL GAPS
   - Underused methods
   - Sample/population limitations
   - Design limitations

2. THEORETICAL GAPS
   - Unexplored theoretical angles
   - Framework limitations

3. CONTEXTUAL GAPS
   - Understudied populations
   - Geographical limitations
   - Temporal gaps

4. CONCEPTUAL GAPS
   - Undefined relationships
   - Unexplored variables

5. PRACTICAL GAPS
   - Application limitations
   - Real-world implications

6. RESEARCH QUESTIONS
   - Questions that emerge from gaps
   - Prioritized by significance

7. HOW TO FRAME GAPS
   - Language for presenting gaps
   - Connecting gaps to your research"""

    console.print("\n[yellow]Identifying gaps...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🔍 Literature Gaps", result, "magenta")

if __name__ == "__main__":
    run()
