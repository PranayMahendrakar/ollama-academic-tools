"""Tool 11: Exam Revision Scheduler - Create optimized study schedules."""

from .base import console, chat, display_result, Prompt
from datetime import datetime, timedelta

SYSTEM_PROMPT = """You are an expert study planner using evidence-based learning techniques.

Incorporate these principles:
1. SPACED REPETITION: Review material at increasing intervals
2. INTERLEAVING: Mix different subjects/topics
3. ACTIVE RECALL: Schedule practice tests and self-quizzing
4. POMODORO TECHNIQUE: 25-50 min study blocks with breaks
5. SLEEP & REST: Account for rest and sleep for memory consolidation
6. DIFFICULTY BALANCING: Tackle hard topics when energy is high
7. REVIEW SESSIONS: Include cumulative review sessions

Schedule components:
- Study blocks (topic, duration, activity type)
- Breaks (short 5-10 min, long 15-30 min)
- Review sessions
- Practice tests
- Rest periods
- Buffer time for overflow

Format schedules clearly with:
📚 Study Block
☕ Break
📝 Practice Test
🔄 Review Session
😴 Rest/Sleep"""

def run():
    console.print("[bold cyan]📅 Exam Revision Scheduler[/bold cyan]")
    console.print("[dim]Create an optimized study schedule[/dim]\n")
    
    # Get exam details
    console.print("[yellow]Enter your exam details:[/yellow]\n")
    
    num_exams = int(Prompt.ask("[green]How many exams are you preparing for?[/green]", default="1"))
    
    exams = []
    for i in range(num_exams):
        console.print(f"\n[cyan]--- Exam {i+1} ---[/cyan]")
        exam = {
            "subject": Prompt.ask("[green]Subject[/green]"),
            "date": Prompt.ask("[green]Exam date (e.g., Dec 15)[/green]"),
            "difficulty": Prompt.ask("[green]Difficulty[/green]", choices=["easy", "medium", "hard"], default="medium"),
            "topics": Prompt.ask("[green]Main topics (comma-separated)[/green]"),
            "confidence": Prompt.ask("[green]Your confidence level[/green]", choices=["low", "medium", "high"], default="medium")
        }
        exams.append(exam)
    
    # Get available time
    console.print("\n[cyan]--- Your Availability ---[/cyan]")
    start_date = Prompt.ask("[green]When do you want to start? (e.g., today, Dec 1)[/green]", default="today")
    hours_per_day = Prompt.ask("[green]Hours available per day for studying[/green]", default="4")
    
    preferred_time = Prompt.ask(
        "[green]When do you study best?[/green]",
        choices=["morning", "afternoon", "evening", "flexible"],
        default="flexible"
    )
    
    # Study preferences
    console.print("\n[cyan]--- Study Preferences ---[/cyan]")
    session_length = Prompt.ask(
        "[green]Preferred study session length[/green]",
        choices=["25 min (Pomodoro)", "45 min", "60 min", "90 min"],
        default="45 min"
    )
    
    include_weekends = Prompt.ask(
        "[green]Study on weekends?[/green]",
        choices=["yes", "light", "no"],
        default="yes"
    )
    
    # Format exam info for prompt
    exam_info = "\n".join([
        f"- {e['subject']}: Date={e['date']}, Difficulty={e['difficulty']}, "
        f"Topics={e['topics']}, Confidence={e['confidence']}"
        for e in exams
    ])
    
    prompt = f"""Create a comprehensive exam revision schedule:

EXAMS:
{exam_info}

AVAILABILITY:
- Start date: {start_date}
- Hours per day: {hours_per_day}
- Best study time: {preferred_time}
- Session length: {session_length}
- Weekends: {include_weekends}

Create a detailed schedule including:

1. OVERVIEW
   - Days until each exam
   - Priority ranking
   - Recommended study hours per subject

2. WEEKLY SCHEDULE
   - Day-by-day breakdown
   - Specific time blocks
   - Topics for each session
   - Break times

3. DAILY SCHEDULE TEMPLATE
   - Morning/afternoon/evening structure
   - Break schedule
   - Review periods

4. SPACED REPETITION PLAN
   - When to review each topic
   - Practice test schedule

5. FINAL WEEK STRATEGY
   - Last-minute review plan
   - What to focus on
   - Day before exam routine

6. TIPS
   - Subject-specific study advice
   - Warning signs of burnout
   - Adjustment recommendations

Use emojis to make the schedule easy to scan:
📚 Study Block | ☕ Break | 📝 Practice Test | 🔄 Review | 😴 Rest"""

    console.print("\n[yellow]Creating your personalized study schedule...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("📅 Your Study Schedule", result, "green")
    
    # Save option
    if Prompt.ask("\n[cyan]Save schedule to file?[/cyan]", choices=["y", "n"], default="y") == "y":
        filename = Prompt.ask("Filename", default="study_schedule.md")
        with open(filename, 'w') as f:
            f.write(f"# Exam Revision Schedule\n\n")
            f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d')}\n\n")
            f.write(result)
        console.print(f"[green]Saved to {filename}[/green]")

if __name__ == "__main__":
    run()
