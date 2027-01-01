---
title: "Grounded answer user experience"
type: specification
status: in-progress
phase: 1
claimed_by: "unclaimed"
updated: 2027-01-01
tags: [abrid, web, accessibility, citations]
---

# Grounded answer user experience

The first screen offers a plain-language French question field and examples about advertising SMS. Each question stands on its own. Keep the user’s submitted question visible, show progress, and return either a short explanation or a clear reason that available evidence cannot answer.

## Answer and source presentation

- Label the explanatory text **Explication**. Keep official references adjacent to the claims they support. Number each distinct source locator and give each link a screen-reader name that includes the source title. Show original page links in a **Sources officielles** section.
- Display edition date separately from current applicability. Cite the instrument number, article and PDF page span. Label CNDP guidance as regulator interpretation. Show the edition badge only when the applicable dated edition is in the cited answer.
- When the answer contract supplies a verified verbatim passage and reuse has been approved, present it in a separate `blockquote` labelled **Texte officiel**, with its article, page and language. Keep paraphrases in the explanation. The SMS client currently shows an explanation and links to the source pages.
- An abstention should identify an uncovered topic, uncertain applicability, advice boundary or unsupported jurisdiction when known, with zero source links unless the source supports the specific uncertainty statement. A transport error keeps the question available to retry. While the current-law gate is closed, freshness requests receive a refusal.

## Interaction and language

- Use a visible keyboard focus ring, an accessible name and description for the question field, touch-sized submit/reset controls, and logical tab order. Enter submits. Shift+Enter adds a line break and IME composition keypresses do not submit. The conversation has a labelled live log.
- Let the answer cards and references reflow at 320 and 390 CSS px, with readable text and no horizontal page scrolling. Apply 4.5:1 for normal text, 3:1 for large text and meaningful control boundaries, visible keyboard focus, and 24 px minimum inline citation targets. [WCAG 2.2](https://www.w3.org/TR/WCAG22/)
- Keep French UI labels and source labels left-to-right in this release. User questions and answer text use automatic direction, horizontal spacing uses logical properties where relevant, and structured source language metadata remains a prerequisite for Arabic/RTL release.
- Send only the current question. Reset clears the visible thread and restores input focus. Provider routing is disabled on the legal endpoint.

## Local verification · 2027-01-01

The nested landing-page branch `work/french-legal-ux` commit `c991b2a` contains `pages/legal.html` and `scripts/legal.js`. The existing document-chat work remains separate. Edge checks at 320, 390 and 1440 CSS px tested page reflow, keyboard focus and Tab order, edition badge, three official page links, accessible citation names and 24 px targets, current-law refusal, reset and question-only payloads. Tests used the tracked shared stylesheet and the real local FastAPI route. The four demo tests passed.

Computed normal-text contrast on reference colour pairs included 13.57:1 for the question text, 7.90:1 for muted text on the panel reference colour, 6.67:1 for numbered citation links and 7.14:1 for the send icon. A full WCAG audit, manual screen-reader run, real-device review and Arabic layout validation remain open.
