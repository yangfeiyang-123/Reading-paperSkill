---
name: paper-share-builder
description: Use when turning an embodied AI, robotics, world-model, VLA, tactile, manipulation, or robot-learning paper into a 3-slide editable PPT/PPTX literature-share deck and a draft for the embodied-papers add-paper tracker form.
---

# Paper Share Builder

## Overview

Create two artifacts from one paper: a concise 3-slide editable literature-share deck and a field-by-field draft for the embodied-papers add-paper form. Treat the paper as the source of truth; use current metadata sources only to verify bibliographic facts and citation counts.

## Required Sub-Skills

- Use `pdf` when reading local PDFs or rendering pages.
- Use `Presentations` to build editable PPTX with artifact-tool presentation JSX.
- Use `imagegen` only for non-factual raster visuals such as a cover texture or conceptual background. Keep factual diagrams, charts, tables, and method flows editable with native PPT shapes.
- Use `openai-docs` only if the paper or request specifically asks about OpenAI products.

## Workflow

1. Collect source facts.
   - If the input is a local PDF, run `scripts/extract_pdf_facts.py <pdf> --out <json>` or use `pdftotext`/PyMuPDF directly.
   - Extract title, authors, venue/source, publication date, arXiv/DOI/OpenReview IDs, links, abstract, task, data, platform, method, baselines, metrics, results, ablations, limitations, and reusable ideas.
   - Verify current bibliographic facts from official sources when network is available. For citation counts, prefer OpenAlex or Semantic Scholar and record the source/date.

2. Route the paper into the tracker taxonomy.
   - Read `references/embodied-papers-form.md`.
   - Pick one or more research directions from the site categories. Use the first selected category as the primary direction.
   - Score relevance, novelty, evidence, inspiration, and reproducibility from 1-5 using the rubric in the reference file.

3. Write the 3-slide claim spine.
   - Read `references/three-slide-share-template.md`.
   - Slide 1 answers: why is it worth reading and where does it sit in embodied intelligence?
   - Slide 2 answers: how does the method connect perception, prediction, action, and feedback?
   - Slide 3 answers: is the evidence credible and what should our group borrow or question?
   - Each slide needs one claim title, one proof object, and one short implication.

4. Build the deck.
   - Use artifact-tool presentation JSX and export a `.pptx`; do not ship screenshots as slides.
   - Use editable shapes for architecture maps, scorecards, tables, and chart-like evidence.
   - If using imagegen, save the chosen raster asset into the deck workspace before embedding it.
   - Render previews for every slide, inspect them, and fix overflow, collisions, unreadable labels, or unsupported claims.

5. Draft the form content.
   - Return a table or Markdown section with every site field label and its proposed value.
   - Mark unknown or unverified fields as `待补全`, not as guessed facts.
   - Keep Chinese content dense and useful: 1-3 sentences per long field unless the paper genuinely needs more detail.

6. Verify before final delivery.
   - Confirm final PPTX exists, is non-empty, and has exactly 3 slides.
   - Confirm previews render without visible defects.
   - Confirm the form draft includes the score fields, categories, tags, and all long-form sections.
   - Mention any metadata source that failed or was rate-limited.

## Output Contract

Deliver:

- `*.pptx`: editable 3-slide deck.
- `paper-form-fill.md`: field-by-field add-paper form draft.
- Optional `paper-form-fill.json`: machine-readable copy using the site's keys.

Do not:

- Fill citation counts from memory.
- Use imagegen for official logos, screenshots, method figures, or measured results.
- Convert the paper into a generic summary deck; the deck must answer the three questions from the template.
