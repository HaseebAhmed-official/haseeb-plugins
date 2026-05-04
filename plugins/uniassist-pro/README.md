# UniAssist Pro v1.0.0

AI-powered university assistant for CS/IT students.

## Install

```bash
claude plugin install https://github.com/HaseebAhmed-official/haseeb-plugins/tree/main/plugins/uniassist-pro
```

---

## What it does

UniAssist Pro helps you with the full study cycle — from solving assignments to preparing for exams. It works directly with your lecture materials so everything stays accurate to what your professor actually taught.

**4 skills included:**

1. **Assignment Helper** — Create or validate assignments, GDBs, and quizzes. Reads the instructions, cross-references your lectures, solves problems with step-by-step working, and produces clean DOCX files with a professional 2-color design.

2. **Lecture Distiller** — Turn dense lecture slides into structured study notes, visual concept maps (SVG), and flashcard decks. Great for revision.

3. **Exam Prep** — Generate practice questions from your lecture materials using Bloom's taxonomy (6 levels from basic recall to design problems). Tracks your weak areas and adapts difficulty as you improve.

4. **Study Mode** — A toggle that switches all skills into Socratic tutoring mode. Instead of giving answers, it guides you through solving problems yourself with questions and hints.

---

## How to use

### Assignment Helper

Say things like:
- "There is an assignment — solve it" (+ attach the instructions PDF and lecture slides)
- "Validate my assignment solution" (+ attach your solution and the instructions)
- "Create my GDB response for CS601 GDB 2"

### Lecture Distiller

Say things like:
- "Distill Chapter 3 into study notes"
- "Make flashcards from these lecture slides"
- "Create a concept map for network topologies"

### Exam Prep

Say things like:
- "Quiz me on Chapter 1-3"
- "Practice for my CS601 midterm"
- "Generate exam questions from these lectures"

### Study Mode

Say things like:
- "Study mode" or "Teach me" — turns on Socratic tutoring
- "Study mode off" or "Just solve it" — turns it off

---

## Design system

All documents use a minimal 2-color design:
- **Dark blue** (#1F3864) — headings, labels, answer highlights
- **Black** (#000000) — body text
- **Light blue tint** (#D6E4F0) — alternating table rows, scenario boxes
- **Fonts:** Arial (body), Courier New (formulas)

---

## What's inside

```
uniassist-pro/
├── plugin.json                  # Plugin manifest
├── README.md                    # This file
├── CHANGELOG.md                 # Version history
├── skills/
│   ├── assignment-helper/
│   │   └── SKILL.md            # Assignment creation & validation
│   ├── lecture-distiller/
│   │   ├── SKILL.md            # Lecture → study materials
│   │   └── references/
│   │       └── distilling_guide.md
│   ├── exam-prep/
│   │   ├── SKILL.md            # Adaptive practice questions
│   │   └── references/
│   │       └── blooms_question_patterns.md
│   └── study-mode/
│       └── SKILL.md            # Socratic tutoring toggle
└── shared/
    ├── scripts/
    │   ├── doc_builder.py      # DOCX generation (python-docx)
    │   ├── math_verifier.py    # Formula calculator & answer checker
    │   └── diagram_generator.py # SVG diagram generation
    └── references/
        └── cs_formulas.md      # Quick-reference formula sheet
```

---

## Requirements

- Python 3.8+
- `python-docx` package (for document generation)
- Lecture materials in PDF format (for content verification)

---

## Domain and language

- **Domain:** CS/IT (Computer Science and Information Technology)
- **Language:** English only
- **Level:** University undergraduate

---

## Version

v1.0.0 — Initial release with 4 core skills, 3 shared scripts, and formula reference.
