"""Tool 13: Podcast/Lecture Summarizer - Summarize academic audio content."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert at summarizing academic lectures and educational podcasts.

Your summaries should include:
1. OVERVIEW: Brief description and main thesis
2. KEY POINTS: Main arguments or topics covered
3. DETAILS: Important examples, studies, or evidence mentioned
4. TERMINOLOGY: New terms or concepts introduced
5. QUOTES: Notable quotes (if provided)
6. TAKEAWAYS: Main lessons or conclusions
7. QUESTIONS: Questions raised or left unanswered
8. CONNECTIONS: How this connects to broader topics

Format summaries with clear sections:
📋 Overview
🎯 Key Points
📚 Key Concepts & Terms
💡 Main Takeaways
❓ Questions & Discussion Points
🔗 Related Topics

For lecture notes, also include:
- Action items or assignments mentioned
- Exam hints or important topics
- References or readings mentioned"""

def run():
    console.print("[bold cyan]🎧 Podcast/Lecture Summarizer[/bold cyan]")
    console.print("[dim]Create useful summaries of academic audio content[/dim]\n")
    
    content_type = Prompt.ask(
        "[green]What type of content?[/green]",
        choices=["podcast", "lecture", "talk", "interview", "audiobook"],
        default="lecture"
    )
    
    # Get metadata
    title = Prompt.ask(f"[green]{content_type.title()} title[/green]")
    speaker = Prompt.ask("[green]Speaker/Host name[/green]", default="Unknown")
    topic = Prompt.ask("[green]Subject/Topic[/green]")
    duration = Prompt.ask("[green]Duration (approximate)[/green]", default="Unknown")
    
    # Get content
    console.print(f"\n[yellow]Enter the {content_type} content:[/yellow]")
    console.print("[dim]You can paste: transcript, notes, or detailed description[/dim]\n")
    
    content = get_multiline_input(f"Enter {content_type} content (type 'END' when done):")
    
    if not content.strip():
        console.print("[red]No content provided. Exiting.[/red]")
        return
    
    # Summary preferences
    summary_type = Prompt.ask(
        "[green]Summary type[/green]",
        choices=["comprehensive", "quick", "study-notes", "key-points-only"],
        default="comprehensive"
    )
    
    include_questions = Prompt.ask(
        "[green]Generate discussion/review questions?[/green]",
        choices=["y", "n"],
        default="y"
    ) == "y"
    
    prompt = f"""Summarize this {content_type}:

METADATA:
- Title: {title}
- Speaker: {speaker}
- Topic: {topic}
- Duration: {duration}

CONTENT:
---
{content}
---

Create a {summary_type} summary including:

1. 📋 OVERVIEW
   - Main topic and thesis
   - Context and relevance
   - Target audience

2. 🎯 KEY POINTS (numbered list)
   - Main arguments or topics
   - Important claims made
   - Evidence or examples used

3. 📚 KEY CONCEPTS & TERMINOLOGY
   - New terms introduced
   - Definitions and explanations

4. 💡 MAIN TAKEAWAYS
   - What should the listener remember?
   - Practical applications

5. 📖 REFERENCES MENTIONED
   - Books, papers, or studies cited
   - Experts or researchers named

{"6. ❓ DISCUSSION/REVIEW QUESTIONS" if include_questions else ""}
{"   - Questions to test understanding" if include_questions else ""}
{"   - Topics for further exploration" if include_questions else ""}

7. 🔗 RELATED TOPICS
   - Connections to other subjects
   - Suggested follow-up content

{"For a lecture, also include any:" if content_type == "lecture" else ""}
{"- Exam hints or emphasized topics" if content_type == "lecture" else ""}
{"- Assignments or action items" if content_type == "lecture" else ""}
{"- Reading assignments mentioned" if content_type == "lecture" else ""}"""

    console.print("\n[yellow]Creating summary...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result(f"📝 Summary: {title}", result)
    
    # Save option
    if Prompt.ask("\n[cyan]Save summary?[/cyan]", choices=["y", "n"], default="y") == "y":
        filename = Prompt.ask("Filename", default=f"summary_{title.lower().replace(' ', '_')[:30]}.md")
        with open(filename, 'w') as f:
            f.write(f"# {content_type.title()} Summary: {title}\n\n")
            f.write(f"**Speaker:** {speaker}\n")
            f.write(f"**Topic:** {topic}\n")
            f.write(f"**Duration:** {duration}\n\n")
            f.write(result)
        console.print(f"[green]Saved to {filename}[/green]")
    
    # Generate flashcards option
    if Prompt.ask("\n[cyan]Generate flashcards from this content?[/cyan]", choices=["y", "n"], default="n") == "y":
        flashcard_prompt = f"""Based on this {content_type} summary, create 10 flashcards:

{result}

Format each flashcard as:
Q: [Question]
A: [Answer]

Focus on key concepts, terminology, and main takeaways."""

        console.print("\n[yellow]Generating flashcards...[/yellow]\n")
        flashcards = chat(flashcard_prompt, SYSTEM_PROMPT)
        display_result("🎴 Flashcards", flashcards, "cyan")

if __name__ == "__main__":
    run()
