"""Tool 10: Interdisciplinary Connection Finder - Discover links between different fields."""

from .base import console, chat, display_result, Prompt

SYSTEM_PROMPT = """You are an expert at finding interdisciplinary connections and cross-field insights.

Your role is to:
1. Identify unexpected connections between different academic fields
2. Find shared concepts, methods, or theories across disciplines
3. Discover how insights from one field can inform another
4. Suggest interdisciplinary research opportunities
5. Explain complex relationships in accessible terms

For each connection found, provide:
- Clear explanation of the link
- How each field approaches the concept
- Potential for knowledge transfer
- Real-world examples or applications
- Suggested readings or researchers at the intersection

Categories of connections to explore:
- Methodological: Shared research methods
- Theoretical: Common theoretical frameworks
- Applied: Practical applications across fields
- Historical: Parallel developments
- Conceptual: Similar core concepts with different names"""

def run():
    console.print("[bold cyan]🔗 Interdisciplinary Connection Finder[/bold cyan]")
    console.print("[dim]Discover surprising links between different fields[/dim]\n")
    
    # Get fields/topics
    mode = Prompt.ask(
        "[green]What would you like to explore?[/green]",
        choices=["connect-fields", "find-applications", "explore-topic"],
        default="connect-fields"
    )
    
    if mode == "connect-fields":
        explore_field_connections()
    elif mode == "find-applications":
        find_applications()
    else:
        explore_topic_across_fields()

def explore_field_connections():
    """Find connections between two or more fields."""
    console.print("\n[cyan]Enter the fields/disciplines you want to connect:[/cyan]")
    field1 = Prompt.ask("[green]First field[/green]")
    field2 = Prompt.ask("[green]Second field[/green]")
    field3 = Prompt.ask("[green]Third field (optional, press Enter to skip)[/green]", default="")
    
    fields = [field1, field2]
    if field3:
        fields.append(field3)
    
    depth = Prompt.ask(
        "[green]Analysis depth[/green]",
        choices=["overview", "detailed", "deep-dive"],
        default="detailed"
    )
    
    prompt = f"""Find interdisciplinary connections between: {', '.join(fields)}

Analysis depth: {depth}

Please identify:

1. SHARED CONCEPTS (concepts that appear in multiple fields)
   - Name the concept
   - How each field interprets/uses it
   - Potential for knowledge transfer

2. METHODOLOGICAL BRIDGES
   - Research methods used across these fields
   - How methods from one could benefit another

3. THEORETICAL CONNECTIONS
   - Common theoretical frameworks
   - Complementary theories that could combine

4. HISTORICAL PARALLELS
   - Similar developments or discoveries
   - Scientists/scholars who worked across these fields

5. EMERGING INTERSECTIONS
   - New research areas at the intersection
   - Recent papers or discoveries bridging these fields

6. PRACTICAL APPLICATIONS
   - Real-world problems requiring multiple perspectives
   - Career paths at the intersection

7. SUGGESTED EXPLORATION
   - Key papers/books at the intersection
   - Researchers working in interdisciplinary space
   - Conferences or journals bridging these fields"""

    console.print("\n[yellow]Finding interdisciplinary connections...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result(f"🔗 Connections: {' ↔ '.join(fields)}", result, "magenta")

def find_applications():
    """Find how concepts from one field apply to another."""
    from_field = Prompt.ask("[green]Source field (where the concept is from)[/green]")
    concept = Prompt.ask("[green]Concept/method/theory[/green]")
    to_field = Prompt.ask("[green]Target field (where to apply it)[/green]")
    
    prompt = f"""Explore how "{concept}" from {from_field} can be applied to {to_field}:

1. CONCEPT EXPLANATION
   - What is {concept} in {from_field}?
   - Core principles and mechanisms

2. TRANSLATION POTENTIAL
   - How might this concept translate to {to_field}?
   - What adaptations would be needed?

3. POTENTIAL APPLICATIONS
   - Specific problems in {to_field} this could address
   - Existing work at this intersection

4. CHALLENGES
   - Barriers to applying this concept
   - Different assumptions between fields

5. CASE STUDIES
   - Examples where similar transfers have worked
   - Researchers who have done this

6. NEXT STEPS
   - How to explore this connection further
   - Resources for learning more"""

    console.print("\n[yellow]Analyzing cross-field application...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result(f"🔗 {concept}: {from_field} → {to_field}", result, "cyan")

def explore_topic_across_fields():
    """See how different fields approach the same topic."""
    topic = Prompt.ask("[green]Topic to explore[/green]")
    
    console.print("\n[cyan]Enter fields to compare (comma-separated):[/cyan]")
    fields_input = Prompt.ask("[green]Fields[/green]", default="psychology, biology, sociology, economics")
    fields = [f.strip() for f in fields_input.split(',')]
    
    prompt = f"""Explore how different disciplines approach "{topic}":

Fields to examine: {', '.join(fields)}

For each field, explain:
1. How does this field define/frame {topic}?
2. What methods does it use to study it?
3. Key findings or theories
4. Limitations of this perspective

Then provide:

5. SYNTHESIS
   - Common themes across fields
   - Unique contributions from each
   - Contradictions or debates

6. INTEGRATED UNDERSTANDING
   - How combining perspectives enriches understanding
   - Questions best answered by interdisciplinary approach

7. RESEARCH OPPORTUNITIES
   - Gaps that interdisciplinary research could fill
   - Methodological innovations possible"""

    console.print("\n[yellow]Exploring topic across disciplines...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result(f"🌐 {topic} Across Disciplines", result, "blue")

if __name__ == "__main__":
    run()
