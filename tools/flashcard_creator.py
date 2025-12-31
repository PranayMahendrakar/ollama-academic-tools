"""Tool 7: Spaced Repetition Flashcard Creator - Create effective study flashcards."""

from .base import console, chat, get_multiline_input, display_result, Prompt
import json

SYSTEM_PROMPT = """You are an expert in creating effective flashcards for spaced repetition learning.

Follow these principles for effective flashcards:
1. ONE concept per card (atomic)
2. Clear, unambiguous questions
3. Concise answers (avoid information overload)
4. Use cloze deletions for definitions
5. Include context when needed
6. Add mnemonics or memory hooks where helpful
7. Create reverse cards for bidirectional learning

Card types to use:
- Basic: Question → Answer
- Cloze: Fill in the {{blank}}
- Reverse: Both directions
- Image description (text-based)
- Definition: Term → Definition
- Example: Concept → Example

Output format (JSON):
{
  "cards": [
    {
      "type": "basic|cloze|reverse|definition",
      "front": "question or prompt",
      "back": "answer",
      "tags": ["topic", "subtopic"],
      "difficulty": "easy|medium|hard",
      "mnemonic": "optional memory hook"
    }
  ]
}"""

def run():
    console.print("[bold cyan]🎴 Flashcard Creator[/bold cyan]")
    console.print("[dim]Create effective spaced repetition flashcards[/dim]\n")
    
    # Get source material
    console.print("[yellow]Paste the material you want to create flashcards from:[/yellow]")
    material = get_multiline_input("Enter your study material (type 'END' when done):")
    
    if not material.strip():
        console.print("[red]No material provided. Exiting.[/red]")
        return
    
    # Get preferences
    subject = Prompt.ask("[green]Subject/Topic[/green]", default="General")
    
    num_cards = Prompt.ask("[green]Approximate number of cards[/green]", default="10")
    
    card_types = Prompt.ask(
        "[green]Card types to include[/green]",
        choices=["all", "basic", "cloze", "definition", "mixed"],
        default="mixed"
    )
    
    include_mnemonics = Prompt.ask(
        "[green]Include memory hooks/mnemonics?[/green]",
        choices=["y", "n"],
        default="y"
    ) == "y"
    
    prompt = f"""Create flashcards from this material:

Subject: {subject}
Number of cards: approximately {num_cards}
Card types: {card_types}
Include mnemonics: {include_mnemonics}

SOURCE MATERIAL:
---
{material}
---

Generate flashcards following these rules:
1. Extract key concepts, terms, and facts
2. Create one card per concept
3. Make questions clear and specific
4. Keep answers concise
5. Add difficulty ratings
6. Include relevant tags
{"7. Add mnemonics or memory hooks" if include_mnemonics else ""}

Output the cards in the JSON format specified, followed by a summary of what was covered."""

    console.print("\n[yellow]Creating flashcards...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result(f"🎴 Flashcards: {subject}", result)
    
    # Try to save as proper flashcard formats
    if Prompt.ask("\n[cyan]Save flashcards?[/cyan]", choices=["y", "n"], default="y") == "y":
        format_choice = Prompt.ask(
            "[green]Save format[/green]",
            choices=["markdown", "json", "anki-csv"],
            default="markdown"
        )
        
        filename = Prompt.ask("Filename (without extension)", default=f"flashcards_{subject.lower().replace(' ', '_')}")
        
        if format_choice == "markdown":
            with open(f"{filename}.md", 'w') as f:
                f.write(f"# Flashcards: {subject}\n\n{result}")
            console.print(f"[green]Saved to {filename}.md[/green]")
        elif format_choice == "json":
            with open(f"{filename}.json", 'w') as f:
                f.write(result)
            console.print(f"[green]Saved to {filename}.json[/green]")
        else:
            # Create simple CSV for Anki import
            with open(f"{filename}.csv", 'w') as f:
                f.write("# Anki Import CSV\n# Format: Front;Back;Tags\n")
                f.write(result)
            console.print(f"[green]Saved to {filename}.csv (import to Anki)[/green]")
    
    # Practice mode
    if Prompt.ask("\n[cyan]Start a quick practice session?[/cyan]", choices=["y", "n"], default="n") == "y":
        practice_prompt = f"""Based on the flashcards you created, let's do a quick practice.

Give me 5 practice questions one at a time in this format:
Q1: [Question]
(wait for me to answer, then show)
A1: [Answer]

Start with Question 1:"""
        
        console.print("\n[yellow]Starting practice session...[/yellow]\n")
        practice = chat(practice_prompt, SYSTEM_PROMPT)
        display_result("📝 Practice Session", practice, "cyan")

if __name__ == "__main__":
    run()
