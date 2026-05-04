# Lecture Distilling Guide — UniAssist Pro v1.0.0

How to produce high-quality study materials from lecture slides.

---

## Structured Notes Format

Use this markdown template for each chapter:

```markdown
# Chapter [N] — [Title]

## Key Concepts

### [Concept Name]
**Definition:** [clear, concise definition from the lecture]

**Details:**
[Explanation in 2-3 sentences, using lecture terminology]

**Example:** [concrete example from the slides or a new one that illustrates the concept]

---

### [Next Concept]
...

## Formulas

| Formula | Variables | When to Use |
|---------|-----------|-------------|
| C = B × log₂(1 + SNR) | B = bandwidth (Hz), SNR = signal-to-noise ratio | Noisy channel capacity |

## Key Comparisons

| Feature | [Thing A] | [Thing B] |
|---------|-----------|-----------|
| ... | ... | ... |

## Chapter Summary
[3-5 sentence summary of the entire chapter]
```

## Concept Map Layout

Visual maps use SVG with the 2-color design system:
- Central concept in dark blue (#1F3864) with white text
- Related concepts in light blue (#D6E4F0) with dark blue text
- Connections as labeled lines (#8DB4E2)
- Keep to 8-12 nodes maximum per map for readability
- Group related concepts spatially (protocols near protocols, layers near layers)

## Flashcard Format

```markdown
## Flashcard Deck — [Topic]

### Card 1
**Q:** [question — should be answerable in 1-2 sentences]
**A:** [answer — concise, from the lecture]

### Card 2
**Q:** ...
**A:** ...
```

**Flashcard rules:**
- One concept per card
- Questions should test recall, not recognition (avoid yes/no)
- Answers should be self-contained (no "see above")
- Include formula cards for every formula in the chapter
- Aim for 15-25 cards per chapter
- Order: definitions first, then relationships, then applications
