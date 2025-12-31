# 🎓 Ollama Academic Tools

**15 AI-Powered Academic Assistants for College Students**

A collection of simple, local LLM-powered tools built with [Ollama](https://ollama.ai) to help with studying, research, and academic writing.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Ollama](https://img.shields.io/badge/Ollama-Required-orange.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

## 📋 Tools Included

| # | Tool | Description |
|---|------|-------------|
| 1 | **Lecture Note Organizer** | Transform messy lecture notes into structured study material |
| 2 | **Concept Map Generator** | Create visual text-based concept maps |
| 3 | **Study Material Aggregator** | Combine multiple sources into unified guides |
| 4 | **Research Gap Identifier** | Find unexplored areas in research topics |
| 5 | **Thesis Statement Refiner** | Strengthen and improve thesis statements |
| 6 | **Academic Writing Coach** | Get feedback on academic writing style |
| 7 | **Flashcard Creator** | Generate spaced repetition flashcards |
| 8 | **Citation Converter** | Convert between APA, MLA, Chicago, etc. |
| 9 | **Source Credibility Analyzer** | Evaluate source reliability (CRAAP test) |
| 10 | **Interdisciplinary Connector** | Find links between different fields |
| 11 | **Exam Revision Scheduler** | Create optimized study schedules |
| 12 | **Literature Review Assistant** | Structure and write literature reviews |
| 13 | **Podcast/Lecture Summarizer** | Summarize academic audio content |
| 14 | **Journal Recommender** | Find suitable journals for publication |
| 15 | **Technical Vocabulary Builder** | Master domain-specific terminology |

## 🚀 Quick Start

### Prerequisites

1. **Install Ollama** (https://ollama.ai)
   ```bash
   # Linux
   curl -fsSL https://ollama.ai/install.sh | sh
   
   # macOS
   brew install ollama
   
   # Windows: Download from https://ollama.ai/download
   ```

2. **Pull a model** (llama3.2 recommended)
   ```bash
   ollama pull llama3.2
   ```

3. **Start Ollama**
   ```bash
   ollama serve
   ```

### Installation

```bash
# Clone or download this project
cd ollama-academic-tools

# Install Python dependencies
pip install -r requirements.txt

# Run the application
python main.py
```

## 📖 Usage

### Interactive Menu
```bash
python main.py
```

Select a tool by number from the menu. Each tool has an interactive interface that guides you through the process.

### Run Individual Tools
```bash
# Run a specific tool directly
python -m tools.lecture_organizer
python -m tools.flashcard_creator
python -m tools.citation_converter
```

## 🛠️ Tool Details

### 1. Lecture Note Organizer
Transform chaotic lecture notes into organized, structured study material.
- Identifies main topics and subtopics
- Adds clear headers and bullet points
- Highlights key concepts
- Creates summary sections

### 2. Concept Map Generator
Create text-based concept maps showing relationships between ideas.
- ASCII visual diagrams
- Hierarchical structures
- Relationship explanations
- Learning objectives

### 3. Study Material Aggregator
Combine notes from multiple sources into one comprehensive guide.
- Merges overlapping content
- Identifies unique contributions
- Creates unified narrative
- Removes redundancy

### 4. Research Gap Identifier
Find unexplored areas and research opportunities.
- Analyzes current research landscape
- Identifies methodological gaps
- Suggests research questions
- Evaluates feasibility

### 5. Thesis Statement Refiner
Improve thesis statements with iterative refinement.
- Evaluates on 5 criteria
- Provides progressive improvements
- Suggests supporting arguments
- Identifies counterarguments

### 6. Academic Writing Coach
Get detailed feedback on your academic writing.
- Evaluates clarity, conciseness, tone
- Identifies specific issues
- Provides corrections
- Offers rewritten examples

### 7. Flashcard Creator
Generate effective flashcards for spaced repetition learning.
- Multiple card types (basic, cloze, reverse)
- Memory hooks and mnemonics
- Exportable formats
- Practice mode

### 8. Citation Converter
Convert between major citation styles.
- Supports APA, MLA, Chicago, Harvard, IEEE, Vancouver
- Batch conversion
- Create new citations from details
- In-text and reference formats

### 9. Source Credibility Analyzer
Evaluate source reliability using the CRAAP test.
- Scores Currency, Relevance, Authority, Accuracy, Purpose
- Identifies red flags
- Provides recommendations
- Suggests verification steps

### 10. Interdisciplinary Connector
Discover connections between different fields.
- Finds shared concepts
- Identifies methodological bridges
- Suggests research opportunities
- Maps historical parallels

### 11. Exam Revision Scheduler
Create evidence-based study schedules.
- Spaced repetition integration
- Pomodoro technique
- Multi-exam support
- Customizable preferences

### 12. Literature Review Assistant
Help with every aspect of literature reviews.
- Create outlines
- Synthesize sources
- Identify gaps
- Write sections

### 13. Podcast/Lecture Summarizer
Create useful summaries of academic audio content.
- Key points extraction
- Terminology identification
- Discussion questions
- Flashcard generation

### 14. Journal Recommender
Find suitable journals for your research.
- Tiered recommendations
- Impact factor estimates
- Acceptance rate guidance
- Predatory journal warnings

### 15. Technical Vocabulary Builder
Master domain-specific terminology.
- Comprehensive definitions
- Etymology and memory hooks
- Vocabulary quizzes
- Term relationship mapping

## ⚙️ Configuration

### Change Default Model
Edit `tools/base.py`:
```python
DEFAULT_MODEL = "llama3.2"  # Change to your preferred model
```

### Supported Models
Any Ollama model works! Recommended:
- `llama3.2` - Best balance of speed and quality
- `llama3.1` - Larger context window
- `mistral` - Fast and efficient
- `mixtral` - Higher quality responses

## 📁 Project Structure

```
ollama-academic-tools/
├── main.py                    # Main menu interface
├── requirements.txt           # Python dependencies
├── README.md                  # This file
└── tools/
    ├── __init__.py
    ├── base.py                # Shared utilities
    ├── lecture_organizer.py   # Tool 1
    ├── concept_map.py         # Tool 2
    ├── study_aggregator.py    # Tool 3
    ├── research_gap.py        # Tool 4
    ├── thesis_refiner.py      # Tool 5
    ├── writing_coach.py       # Tool 6
    ├── flashcard_creator.py   # Tool 7
    ├── citation_converter.py  # Tool 8
    ├── source_analyzer.py     # Tool 9
    ├── interdisciplinary.py   # Tool 10
    ├── exam_scheduler.py      # Tool 11
    ├── lit_review.py          # Tool 12
    ├── podcast_summarizer.py  # Tool 13
    ├── journal_recommender.py # Tool 14
    └── vocab_builder.py       # Tool 15
```

## 🤝 Contributing

Contributions welcome! Ideas for improvements:
- Add more citation styles
- Implement persistent flashcard storage
- Add export to Anki format
- Create web interface
- Add more vocabulary quiz types

## 📝 License

MIT License - Feel free to use, modify, and share!

## 🙏 Acknowledgments

- [Ollama](https://ollama.ai) for local LLM infrastructure
- [Rich](https://github.com/Textualize/rich) for beautiful terminal UI
- All the amazing open-source LLM models

---

**Happy Studying! 📚**

*Built with ❤️ for students, by students*
