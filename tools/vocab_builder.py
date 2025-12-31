"""Tool 15: Technical Vocabulary Builder - Build domain-specific vocabulary."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert vocabulary teacher specializing in academic and technical terminology.

For each term, provide:
1. DEFINITION: Clear, precise definition
2. ETYMOLOGY: Word origin (helpful for memory)
3. CONTEXT: How it's used in the field
4. EXAMPLES: Example sentences showing usage
5. RELATED TERMS: Synonyms, antonyms, related concepts
6. COMMON MISTAKES: Frequent misuses or confusions
7. MEMORY HOOK: Mnemonic or memorable association

Difficulty levels:
🟢 Foundational - Basic terms every student should know
🟡 Intermediate - Important for deeper understanding
🔴 Advanced - Specialized or technical usage

Learning modes:
- Explore: Learn terms from a topic
- Define: Get definitions for specific terms
- Quiz: Test knowledge
- Connect: See relationships between terms"""

def run():
    console.print("[bold cyan]📖 Technical Vocabulary Builder[/bold cyan]")
    console.print("[dim]Master domain-specific terminology[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What would you like to do?[/green]",
        choices=["explore", "define", "quiz", "connect", "generate-list"],
        default="explore"
    )
    
    if mode == "explore":
        explore_vocabulary()
    elif mode == "define":
        define_terms()
    elif mode == "quiz":
        vocabulary_quiz()
    elif mode == "connect":
        connect_terms()
    else:
        generate_term_list()

def explore_vocabulary():
    """Explore vocabulary from a topic."""
    field = Prompt.ask("[green]What field/subject?[/green]")
    topic = Prompt.ask("[green]Specific topic within that field[/green]")
    
    level = Prompt.ask(
        "[green]Your current level[/green]",
        choices=["beginner", "intermediate", "advanced"],
        default="intermediate"
    )
    
    num_terms = Prompt.ask("[green]How many terms to learn?[/green]", default="10")
    
    prompt = f"""Generate a vocabulary lesson for {field} - {topic}

Level: {level}
Number of terms: {num_terms}

For each term, provide:

📚 TERM: [Term Name]
🔹 Definition: Clear, precise definition
🔹 Etymology: Word origin
🔹 In Context: How it's used in {field}
🔹 Example: Sentence using the term
🔹 Related: Connected terms
🔹 Memory Hook: Memorable association
🔹 Difficulty: 🟢/🟡/🔴

Organize terms from fundamental to advanced.

At the end, provide:
- Quick reference table (term | short definition)
- Tips for remembering these terms
- Suggested next topics to explore"""

    console.print("\n[yellow]Building vocabulary lesson...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result(f"📖 Vocabulary: {topic}", result)
    
    # Save as study material
    if Prompt.ask("\n[cyan]Save as study material?[/cyan]", choices=["y", "n"], default="y") == "y":
        filename = Prompt.ask("Filename", default=f"vocab_{topic.lower().replace(' ', '_')}.md")
        with open(filename, 'w') as f:
            f.write(f"# Vocabulary: {field} - {topic}\n\n{result}")
        console.print(f"[green]Saved to {filename}[/green]")

def define_terms():
    """Get definitions for specific terms."""
    field = Prompt.ask("[green]What field are these terms from?[/green]")
    
    console.print("\n[yellow]Enter terms to define (one per line):[/yellow]")
    terms_input = get_multiline_input("Enter terms (type 'END' when done):")
    
    if not terms_input.strip():
        console.print("[red]No terms provided.[/red]")
        return
    
    detail_level = Prompt.ask(
        "[green]Detail level[/green]",
        choices=["brief", "standard", "comprehensive"],
        default="standard"
    )
    
    prompt = f"""Define these {field} terms with {detail_level} detail:

TERMS:
{terms_input}

For each term:
{"- Brief definition (1-2 sentences)" if detail_level == "brief" else ""}
{"- Definition, context, and example" if detail_level == "standard" else ""}
{"- Full treatment: definition, etymology, context, examples, related terms, common mistakes, memory hook" if detail_level == "comprehensive" else ""}

Flag any terms that:
- Have multiple meanings in different contexts
- Are commonly confused with other terms
- Are field-specific vs. general usage"""

    console.print("\n[yellow]Looking up definitions...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("📚 Definitions", result, "green")

def vocabulary_quiz():
    """Quiz on vocabulary terms."""
    field = Prompt.ask("[green]What field to quiz on?[/green]")
    
    quiz_type = Prompt.ask(
        "[green]Quiz type[/green]",
        choices=["definition-match", "fill-blank", "true-false", "mixed"],
        default="mixed"
    )
    
    difficulty = Prompt.ask(
        "[green]Difficulty[/green]",
        choices=["easy", "medium", "hard"],
        default="medium"
    )
    
    num_questions = Prompt.ask("[green]Number of questions[/green]", default="10")
    
    # Option to provide specific terms
    console.print("\n[dim]You can provide specific terms to quiz, or let me generate[/dim]")
    specific_terms = get_multiline_input("Enter specific terms (optional, type 'END' to skip):")
    
    prompt = f"""Create a vocabulary quiz:

Field: {field}
Quiz type: {quiz_type}
Difficulty: {difficulty}
Questions: {num_questions}
{"Specific terms to include: " + specific_terms if specific_terms.strip() else "Generate appropriate terms for the field"}

Create the quiz with:

1. QUESTIONS
   - Number each question clearly
   - Mix question types if "mixed" selected
   - Include difficulty indicator (🟢🟡🔴)

2. ANSWER KEY (separate section)
   - Correct answers
   - Brief explanations

Format for self-study:
- Clear spacing between questions
- Answer key at the end (so user can cover it)"""

    console.print("\n[yellow]Generating quiz...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result(f"📝 Vocabulary Quiz: {field}", result, "yellow")

def connect_terms():
    """Show relationships between terms."""
    field = Prompt.ask("[green]What field?[/green]")
    
    console.print("\n[yellow]Enter terms to connect (at least 2):[/yellow]")
    terms = get_multiline_input("Enter terms (type 'END' when done):")
    
    if not terms.strip():
        console.print("[red]No terms provided.[/red]")
        return
    
    prompt = f"""Show how these {field} terms are connected:

TERMS:
{terms}

Provide:

1. CONCEPT MAP (text-based)
   - Show hierarchical relationships
   - Indicate connection types

2. RELATIONSHIPS
   - How each term relates to others
   - Parent/child relationships
   - Contrasts and comparisons

3. IN CONTEXT
   - How these terms work together in practice
   - Example paragraph using multiple terms

4. LEARNING PATH
   - Which terms to learn first
   - Prerequisites and progressions"""

    console.print("\n[yellow]Mapping term relationships...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🔗 Term Connections", result, "cyan")

def generate_term_list():
    """Generate a comprehensive term list for a topic."""
    field = Prompt.ask("[green]What field?[/green]")
    topic = Prompt.ask("[green]Specific topic[/green]")
    
    purpose = Prompt.ask(
        "[green]What's this list for?[/green]",
        choices=["exam-prep", "research", "general-knowledge", "teaching"],
        default="exam-prep"
    )
    
    prompt = f"""Generate a comprehensive vocabulary list for:

Field: {field}
Topic: {topic}
Purpose: {purpose}

Create:

1. ESSENTIAL TERMS (must know)
   - 10-15 foundational terms
   - Brief definitions

2. IMPORTANT TERMS (should know)
   - 10-15 intermediate terms
   - Brief definitions

3. ADVANCED TERMS (good to know)
   - 5-10 specialized terms
   - Brief definitions

4. QUICK REFERENCE TABLE
   | Term | Definition | Difficulty |
   Format for easy studying

5. STUDY TIPS
   - How to learn these efficiently
   - Common patterns or roots
   - Mnemonics for difficult terms"""

    console.print("\n[yellow]Generating term list...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result(f"📋 Vocabulary List: {topic}", result, "blue")
    
    if Prompt.ask("\n[cyan]Save term list?[/cyan]", choices=["y", "n"], default="y") == "y":
        filename = Prompt.ask("Filename", default=f"termlist_{topic.lower().replace(' ', '_')}.md")
        with open(filename, 'w') as f:
            f.write(f"# Vocabulary List: {field} - {topic}\n\n{result}")
        console.print(f"[green]Saved to {filename}[/green]")

if __name__ == "__main__":
    run()
