# Changelog

All notable changes to UniAssist Pro will be documented in this file.
Format follows [Semantic Versioning](https://semver.org/).

---

## [1.0.0] — 2026-05-04

### Added

**Skills**
- **assignment-helper** — Create and validate CS/IT assignments, GDBs, and quizzes with programmatic verification, confidence scoring, and submission checklist
- **lecture-distiller** — Transform lecture slides into structured notes, visual concept maps (SVG), and flashcard decks
- **exam-prep** — Adaptive practice questions using Bloom's taxonomy (6 levels), per-topic difficulty tracking, progress summaries
- **study-mode** — Socratic tutoring toggle with progressive hint system (3 hints before revealing answers)

**Shared Scripts**
- **doc_builder.py** — AssignmentDoc class for generating professional DOCX files with 2-color minimal design (dark blue + black, light blue tint for alternating rows)
- **math_verifier.py** — Calculator and verifier for CS/IT formulas: mesh cables, Shannon capacity, Nyquist bit rate, SNR conversion, wavelength, transmission time, and more
- **diagram_generator.py** — SVG generator for mesh, star, bus, and ring topologies; TCP/IP stack; OSI model; generic flowcharts

**References**
- CS/IT formula quick-reference sheet
- Bloom's taxonomy question patterns for CS topics
- Lecture distilling guide with templates for notes, concept maps, and flashcards

**Infrastructure**
- plugin.json manifest
- README with usage guide
- 2-color design system (Arial + Courier New, #1F3864 + #000000 + #D6E4F0)
