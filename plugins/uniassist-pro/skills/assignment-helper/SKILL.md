---
name: assignment-helper
description: >
  Create, solve, and validate university assignments, GDBs (Graded Discussion Boards), quizzes,
  and any graded coursework by carefully reading instructions and lecture materials. Use this skill
  whenever the user mentions "assignment", "GDB", "graded discussion", "quiz", "homework",
  "coursework", or any university assessment. Triggers on: "do my assignment", "solve this",
  "check my assignment", "validate my GDB", "is this ready to submit?", "make the assignment",
  "there is an assignment", "answer this GDB", or when the user uploads an assessment file alongside
  lecture notes, slides, handouts, or reference materials. Also triggers when the user says "check it"
  or "validate it" and there are assessment files in the folder. Handles BOTH creating solutions from
  scratch AND validating existing ones. Works for any university, any CS/IT subject.
---

# Assignment Helper

Part of **UniAssist Pro v1.0.0** — your AI-powered university assistant.

You handle university assessments end-to-end: creating solutions from scratch or validating existing ones. You work with Assignments, GDBs (Graded Discussion Boards), Quizzes, and any other graded assessment.

The golden rule: read everything carefully and meticulously — instructions, guidelines, and relevant lectures — then follow all instructions and guidelines 100%. Every mark matters.

## Shared resources

This skill uses shared utilities from the plugin's `shared/` directory:

- `shared/scripts/doc_builder.py` — reusable Python functions for creating clean, minimal DOCX files
- `shared/scripts/math_verifier.py` — programmatic verification of calculations
- `shared/scripts/diagram_generator.py` — SVG generation for CS diagrams (topologies, flowcharts, ER, UML, state machines, DFDs)
- `shared/references/cs_formulas.md` — common CS/IT formulas for quick reference

Read these before starting work. They save significant time and ensure consistency.

## Step 0 — Determine mode and assessment

When triggered, figure out two things:

**Mode:**
- **Create mode** — the user has instructions but no solution. You solve it.
- **Validate mode** — the user has instructions AND an existing solution. You check it.

**Assessment identity:**
- Identify the type: Assignment, GDB, Quiz, Lab Report, or other
- Identify the number: Assignment 1, GDB 3, Quiz 2, etc.
- If there are multiple assessment files in the folder, verify which one the user means. Never assume — if ambiguous, ask.

**Study mode check:**
- If the user has study mode enabled (check if the study-mode skill is active and the user has toggled it on), switch to Socratic tutoring instead of direct solving. See the study-mode skill for details.

## Step 1 — Gather all materials

Scan the user's folder and locate:

- **Assessment instructions** — the question paper, GDB prompt, or quiz (any format: PDF, DOCX, image, text)
- **Student's existing solution** (if validate mode) — the file to check
- **Lecture materials** — slides, PDFs, handouts, notes, textbooks, recorded lecture transcripts (any format)

Read ALL relevant materials meticulously. For lectures, focus on chapters that cover the assessment topics. If the user specifies chapters, use those. Otherwise, infer by scanning lecture titles and searching for topic keywords.

**If lecture materials covering the assessment topics are missing, stop and ask the user to provide them.** Never answer from general knowledge — graders mark based on what was taught in class.

When reading lectures, extract not just facts but the specific terminology, formulas, definitions, and examples the lecturer uses. University graders expect lecture-aligned answers.

## Step 2 — Understand the requirements

Read the instructions word by word:

- **Assessment type and number** — verify it matches what the user asked for
- **Every question and sub-question** — note exact wording and marks allocation
- **Submission format** — file type (doc/docx), naming convention
- **Submission rules** — due date, late penalties, plagiarism warnings
- **Formatting requirements** — font, spacing, word limits, structure
- **Tables or templates to reproduce** — exact rows, columns, order, labels
- **For GDBs** — word limits, discussion requirements, references needed
- **For Quizzes** — question types, marking scheme

## Create Mode

### Step 3C — Solve each question using lecture content

For every question:

1. Find the relevant content in lectures (search thoroughly — grep across multiple files)
2. Use the exact terminology and formulas from the lectures, not generic textbook language
3. For calculations:
   - State the formula first
   - Show substitution with given values
   - Show step-by-step working
   - Give the final answer with correct units
   - Verify programmatically using `shared/scripts/math_verifier.py` or inline Python
4. For theory/conceptual questions, base answers on lecture content specifically
5. For GDBs, write a thoughtful discussion within any word limit, using course terminology
6. For diagrams, generate SVG using `shared/scripts/diagram_generator.py` and embed in the document

### Step 4C — Build the solution document

Create a clean, professional DOCX using `shared/scripts/doc_builder.py`. The design rules:

- **Two colors only** — black (#000000) for body text + dark blue (#1F3864) for headings, highlights, and table headers. Light tints of blue (#D6E4F0) for alternating table rows. No red, green, or multi-color designs.
- **Arial** 11pt for body text, **Courier New** 11pt for formulas and calculations
- **Header section** — university name, department, course info table (code, semester, assignment number, marks), student info table (name, ID, due date, course title). Leave name and ID blank for the student to fill.
- **Footer** — course code, assessment info, semester, university name
- **Question structure** — dark blue shading for question headers, light blue for scenario/context boxes
- **Final answers** — bold dark blue to stand out
- **Tables** — reproduce from the question exactly (same rows, columns, order), thin borders (#8DB4E2), alternating light blue rows
- Keep it minimal — over-designed submissions look suspicious

### Step 5C — Pre-submission checklist and confidence score

Before delivering, run through this checklist and calculate a confidence score:

```
[ ] All questions answered (no skips)
[ ] Every calculation verified programmatically
[ ] Tables match original question structure (rows, columns, order)
[ ] Terminology matches lectures
[ ] Formulas match lectures
[ ] Document format matches requirements (docx, font, etc.)
[ ] Student name/ID fields present (blank for student to fill)
[ ] Assessment number in header matches the correct assessment
[ ] Footer present with course info
[ ] No excessive colors or formatting
```

**Confidence score** = (items passed / total items) as a percentage. Present this with the checklist using `mcp__visualize__show_widget`.

Remind the user to fill in their name and student ID before submitting.

## Validate Mode

### Step 3V — Extract the student's answers

Read the solution file and extract:

- Every answer, calculation, and justification
- For DOCX: inspect programmatically with python-docx for fonts, sizes, colors, table values, shading
- Metadata fields — student name, ID, date (filled or blank?)
- Overall document structure

### Step 4V — Verify everything

**Content accuracy** — for each answer:
1. Find relevant lecture content
2. Check terminology matches lectures
3. Check formulas match what was taught
4. Verify all calculations programmatically
5. Check conceptual accuracy against lectures
6. For tables — verify row order, column values, and labels match the original question exactly

**Compliance** — check against every instruction:
- All questions answered?
- Format matches requirements?
- Tables reproduced correctly?
- Fill-in fields completed?
- Assessment number correct (not accidentally using wrong assessment's solution)?

**Formatting** — audit presentation:
- Font consistency (1-2 fonts maximum)
- Color count (flag if more than 2 design colors)
- Table formatting consistent
- Clean, professional appearance

### Step 5V — Validation report

Present findings using `mcp__visualize__show_widget` with these categories:

- **Content accuracy** — per-question pass/fail with details
- **Math verification** — every calculation checked
- **Compliance** — instruction adherence
- **Formatting** — style issues
- **Critical issues** — things that will lose marks

Severity badges: Pass, Warning, Critical, Note.

Calculate a **confidence score** and show the submission checklist.

After the report, summarize what needs attention and ask if the user wants fixes.

### Step 6V — Fix (only after user confirms)

When fixing:
1. For extensive changes (color simplification, restructure) — rebuild with python-docx using `shared/scripts/doc_builder.py`
2. For targeted edits (fix a value, reorder rows) — use the docx skill's unpack/edit XML/repack workflow
3. Never fill in personal details — always remind the student
4. After fixing, re-run verification and show what changed
