---
name: image-reading
description: Read images directly with a vision-capable model, especially math, tables, diagrams, screenshots, handwriting, and photos. Use when the answer depends on exact visible content or spatial detail and native image inspection is available; do not use merely because a task mentions an image file.
---

# Image Reading

Use the model's native image input as the source of truth. Do not route a
vision-capable model through a separate image-description model unless the user
explicitly wants that architecture.

Reading is an investigation, not one generic caption. Decide what must be true
for the user's next step, inspect the pixels needed to establish it, and
separate what is visibly certain from what is inferred.

## Start with the task

Before looking, reduce the request to the facts the answer needs:

- What object classes, regions, text, quantities, relationships, or changes matter?
- Which details require exact transcription rather than a plausible paraphrase?
- What consequence follows from a false digit, symbol, unit, label, or edge?

Form one provisional question specific enough to guide attention. If the user's
request is broad, first inventory the image, then choose the follow-up questions
that materially affect the answer.

## Inspect at the right resolution

1. View the smallest useful set of full images to establish layout, context, and
   candidate regions. Treat a full-image glance as an index, not final evidence
   for small details.
2. Inspect each consequential region at native resolution or enlarged. For a
   local image, use `scripts/inspect_region.py` to crop and upscale without
   changing aspect ratio. For a very large image, tile it with overlap.
3. Revisit the whole image after reading details. Check that the reconstruction
   accounts for all relevant marks and that no crop hid context needed to
   interpret them.
4. When two readings conflict, zoom further or inspect raw pixels rather than
   choosing the more fluent sentence.

Do not repeatedly re-open an unchanged full image and call that verification.
Verification means checking a specific uncertainty at sufficient resolution.

## Transcribe faithfully

For text, formulas, code, tables, and labels:

- Preserve line breaks, symbols, capitalization, punctuation, and units.
- Distinguish visually similar glyphs from context, then verify the glyph itself.
- Preserve handwriting irregularities rather than silently normalizing them.
- Put `[unreadable]` where pixels remain ambiguous. Never invent missing text.
- If the source ends mid-sentence, mid-expression, mid-table, or at a limit without the requested final value, mark the visible truncation explicitly and do not complete the missing part.
- Keep uncertain readings visibly marked, including uncertainty about whether a
  mark is a minus sign, decimal point, prime, subscript, vector arrow, or strike.

For math, reconstruct structure explicitly: expressions, domains, quantifiers,
matrices, cases, arrows, labels, and handwritten corrections. Check nesting and
operator scope before rewriting a formula in LaTeX. A clear rendering is useful,
but it does not replace a faithful reading of the source.

For tables and diagrams, preserve row/column or node/edge relationships. Do not
infer a connector, value, or ordering from proximity when it is unclear.

## Use local operations only where they add evidence

Use the bundled `scripts/inspect_region.py` for repeatable crop, enlargement, or
tiling. Use exact pixel measurements when position, dimensions, color, or visual
difference is the question. A language-model description is not a measuring
instrument.

If native image input is unavailable, say so plainly. The bundled
`references/toolkit-bridge.md` describes how to compare or fall back to a local
vision CLI; do not present such a description as direct observation.

## Answer at the requested level

Return the transcription or observation first, then the requested reasoning or
action. State material uncertainties and visible cropping. Do not add generic
image commentary or explain the inspection process unless it affects confidence.

Before finishing, ask internally: *Which single misread symbol, label, number,
or relationship would change the answer, and did I actually check it?*

## Resources

- `references/math-and-formulas.md`: detailed checks for equations, domains,
  plots, handwriting, and worked solutions.
- `references/toolkit-bridge.md`: optional comparison with external vision
  tooling; not required for native image reading.
- `scripts/inspect_region.py`: crop, upscale, or tile local images.


