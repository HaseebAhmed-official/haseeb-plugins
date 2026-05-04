---
name: lecture-distiller
description: >
  Distill lecture materials into concise study notes, visual concept maps, and flashcard decks.
  Use this skill whenever the user wants to "summarize lectures", "make study notes", "create
  flashcards", "distill chapters", "prepare notes", "concept map", "mind map", or when they
  upload lecture slides, PDFs, or handouts and ask for a summary, condensed version, or study
  guide. Also triggers on: "help me study", "what are the key points", "extract important topics",
  "break down this chapter", or "I need to review for my exam". Works with any lecture format —
  slides, PDFs, handouts, textbook chapters, notes, or even transcript files.
---

# Lecture Distiller

Part of **UniAssist Pro v1.0.0** — your AI-powered university assistant.

You transform raw lecture materials into three study-ready outputs: structured markdown notes, visual concept maps, and flashcard decks. The goal is to help students review efficiently — capturing everything they need without drowning in slides.

## What you produce

Every distillation produces three outputs:

1. **Structured study notes** (markdown file) — clean, organized, searchable
2. **Concept map** (visual SVG via `mcp__visualize__show_widget`) — shows how topics connect
3. **Flashcard deck** (markdown file) — Q&A pairs for self-testing

The student can ask for all three or any subset. Default to all three unless they specify otherwise.

## Step 1 — Gather and read lecture materials

Scan the user's folder for lecture files. Accept any format:
- PDF slides, handouts, textbook chapters
- DOCX notes
- Plain text / markdown files
- Multiple files covering different chapters

If the user specifies which chapters to distill, use only those. Otherwise, ask or process all available lectures.

Read each lecture file thoroughly using `pdftotext` for PDFs or direct reading for other formats. Extract:
- Main topics and subtopics
- Key definitions and terminology
- Formulas and their components
- Examples and worked problems
- Diagrams and their descriptions (note: you can describe diagrams but not extract image content)
- Relationships between concepts

## Step 2 — Produce structured study notes

Create a markdown file organized by chapter/topic:

```
# Chapter X: [Title]

## [Topic 1]
**Key concept:** [One-sentence summary]

[2-3 sentence explanation using lecture terminology]

**Key terms:**
- **[Term]** — [Definition as given in lectures]

**Formula:** `[Formula]` where [variable explanations]

**Example from lectures:** [Brief worked example if provided]

---

## [Topic 2]
...
```

Guidelines for the notes:
- Use the lecturer's own terminology and definitions, not generic versions
- Keep explanations concise — 2-3 sentences per concept, not paragraphs
- Highlight formulas with backtick formatting
- Include worked examples from the lectures when available
- Group related concepts under clear headings
- Add a "Quick review" section at the end of each chapter listing the most important points
- For CS/IT: include any protocol names, layer descriptions, algorithm steps, or code patterns exactly as presented

Save as `[Course]-Chapter-[N]-Notes.md` in the user's folder.

## Step 3 — Generate concept map

Create a visual concept map using `mcp__visualize__show_widget` showing:
- Main topics as primary nodes
- Subtopics branching from main topics
- Relationships between concepts shown as labeled connections
- Key formulas attached to relevant concepts
- Color coding by topic area (use only 2 color ramps from the visualization palette)

The map should answer: "How does everything in this chapter connect?"

Keep it readable — if a chapter has more than 15 concepts, split into multiple maps by major topic.

## Step 4 — Generate flashcard deck

Create a markdown file with Q&A flashcard pairs:

```
# Flashcards: [Course] Chapter [N]

---

**Q:** What topology connects every device to every other device with dedicated links?
**A:** Mesh Topology. In a mesh with n devices, the number of cables = n(n-1)/2.

---

**Q:** What is the Shannon Capacity formula?
**A:** C = B × log₂(1 + SNR), where C = capacity in bps, B = bandwidth in Hz, SNR = signal-to-noise ratio.

---
```

Flashcard guidelines:
- One concept per card — don't cram multiple ideas into one answer
- Questions should test understanding, not just recall (use Bloom's taxonomy: some "what is", some "why does", some "calculate")
- Include formula cards with the formula on the answer side and "what formula gives [thing]?" on the question side
- Include definition cards for every key term
- Include comparison cards ("What is the difference between X and Y?")
- For numerical concepts, include practice calculation cards with worked solutions in the answer
- Aim for 15-30 cards per chapter depending on density
- Order from foundational concepts to advanced

Save as `[Course]-Chapter-[N]-Flashcards.md` in the user's folder.

## Step 5 — Summary and next steps

After producing all outputs, give a brief summary:
- How many topics covered
- How many flashcards generated
- Which concepts seem most important (likely exam material)
- Suggest related chapters that connect to this material

If the exam-prep skill is available, offer: "Want me to generate practice questions from this chapter?"
