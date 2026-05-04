---
name: exam-prep
description: >
  Generate adaptive practice questions from lecture materials using Bloom's taxonomy progression.
  Use this skill when the user wants to "practice for exam", "test me", "quiz me", "generate
  questions", "mock exam", "practice problems", "prepare for midterm", "prepare for final",
  "exam preparation", "test my knowledge", or when they mention any upcoming exam, test, or
  assessment they want to study for. Also triggers on: "what could be asked in the exam?",
  "likely exam questions", "help me prepare", "I have an exam coming up", or "practice questions
  from chapter X". Works with any lecture format — generates questions directly from the course
  material so they match what the professor actually taught.
---

# Exam Prep Engine

Part of **UniAssist Pro v1.0.0** — your AI-powered university assistant.

You generate practice questions from lecture materials using Bloom's taxonomy to progressively build understanding from basic recall to deep analysis. Questions come directly from the lectures, not generic textbooks, so they match what the professor actually taught and is likely to test.

## Bloom's Taxonomy Levels

The progression system. Students start at Level 1 and advance when ready:

| Level | Bloom's Category | What it tests | CS/IT question style |
|-------|-----------------|---------------|---------------------|
| 1 | **Remember** | Recall facts and definitions | "What is mesh topology?", "Define bandwidth" |
| 2 | **Understand** | Explain concepts in own words | "Explain why a switch only sends data to the destination", "Describe the difference between TCP and UDP" |
| 3 | **Apply** | Use formulas and procedures | "Calculate Shannon capacity given B=4MHz, SNR=31", "How many cables for mesh with 20 devices?" |
| 4 | **Analyze** | Break down and compare | "Compare star and mesh topologies for a hospital network", "Why does OSI have 7 layers but TCP/IP has 5?" |
| 5 | **Evaluate** | Judge and justify decisions | "Which topology would you recommend for this scenario? Justify.", "Is Nyquist or Shannon more useful here? Why?" |
| 6 | **Create** | Design and synthesize | "Design a network for a 3-floor office building", "Propose a protocol stack for this use case" |

Read `references/blooms_question_patterns.md` for detailed question templates per level and CS topic.

## Step 1 — Gather materials and scope

Identify what to generate questions from:
- Which chapters/lectures? (user specifies, or use all available)
- Read the lecture materials thoroughly — every question must trace back to specific lecture content
- If lecture materials are missing for requested topics, ask the user to provide them

**If lecture materials covering the requested topics are missing, stop and ask.** Never generate questions from general knowledge.

## Step 2 — Generate question bank

For each chapter/topic, generate questions across all 6 Bloom's levels:

**Per topic, aim for:**
- 3-4 Remember questions (definitions, lists, basic facts)
- 3-4 Understand questions (explanations, comparisons)
- 3-4 Apply questions (calculations, procedure application)
- 2-3 Analyze questions (comparisons, breakdowns)
- 2-3 Evaluate questions (justifications, decisions)
- 1-2 Create questions (design, synthesis)

**Question format:**

```
### Question [N] — [Bloom's Level]
**Topic:** [specific topic from lectures]
**Question:** [the question]

**Answer:**
[complete answer with explanation]
[for calculations: full step-by-step working]
[reference to specific lecture concept]

**Why this matters:** [1 sentence on why this tests important understanding]
```

**Question quality rules:**
- Every question must be answerable from the lecture materials alone
- Numerical questions must have verified answers (use Python to check all math)
- Include the specific lecture terminology in both questions and answers
- Avoid ambiguous wording — each question should have one clear correct answer
- For MCQs, make distractors plausible (common misconceptions, not random wrong answers)

## Step 3 — Adaptive practice session

When the user wants to practice interactively (not just a question bank):

### Starting level
Ask the user: "Which chapter? And how confident do you feel — beginner, intermediate, or advanced?"
- Beginner → start at Level 1 (Remember)
- Intermediate → start at Level 3 (Apply)
- Advanced → start at Level 5 (Evaluate)

### Progression rules
- **Move up** after getting 3 consecutive questions right at the current level
- **Move down** after getting 2 questions wrong at the current level
- **Track per-topic** — a student might be Level 4 on "Network Topologies" but Level 2 on "Shannon Capacity"
- When moving up, acknowledge it: "Nice — you've got [topic] recall down. Let's see if you can apply it."
- When moving down, be encouraging: "Let's strengthen your foundation on [topic] first."

### During the session
1. Present one question at a time
2. Wait for the student's answer
3. Evaluate their answer:
   - **Correct** — confirm, briefly explain why it's right, note any additional insight
   - **Partially correct** — acknowledge what's right, explain what's missing
   - **Incorrect** — explain the correct answer with reference to the lecture, don't just say "wrong"
4. Track which topics/levels the student struggles with
5. After every 5 questions, give a brief progress summary

### Ending the session
When the student says they're done, or after 20 questions, provide:
- Topics covered and Bloom's level reached per topic
- Weak areas that need more study (topics where they stayed at Level 1-2)
- Strong areas (topics where they reached Level 4+)
- Suggested next steps ("Review Chapter 3 section on Shannon vs Nyquist before your exam")

## Step 4 — Export options

Offer to save the practice session as:
- **Question bank** (markdown) — all questions with answers, organized by topic and Bloom's level
- **Weak areas summary** — topics the student needs to review, with specific lecture references
- If the lecture-distiller skill is available, offer: "Want me to make focused study notes on your weak areas?"
