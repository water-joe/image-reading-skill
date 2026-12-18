# Optional Toolkit Bridge

Native image input is the default path for this skill. This reference is only
for an explicit comparison with, or fallback to, the
[`agent-vision-toolkit`](https://github.com/Anionex/agent-vision-toolkit).

The toolkit calls a separate multimodal model and returns text to the current
model. That architecture can be useful when the current model is text-only, but
it adds a semantic translation layer for a vision-capable model.

Reuse only the toolkit's local, deterministic operations: coarse-to-fine region selection, crop/upscale, tiling or long-screenshot chunking, and pixel checks. Keep the vision-capable model as the reader; do not treat a toolkit description as direct evidence.

For a fair comparison:

1. Use the same source image, question, output language, and acceptance rubric.
2. Do not give the native run a crop or hint derived from the toolkit answer.
3. Record the exact prompt and any external model configuration.
4. Score fidelity rather than prose fluency. For math, include glyph accuracy,
   equation structure, domain/interval accuracy, and final answer correctness.
5. Preserve full transcripts so a later reviewer can identify which layer lost
   or invented information.

The toolkit's `glance` CLI accepts a local image and a query when its
`VISION_*` configuration is set:

```bash
glance <image> -q "<question>"
glance <image> --region X1,Y1,X2,Y2 -q "<question>"
```

Use its own `SKILL.md` for `ground`, `detect`, `trace`, long-screenshot OCR, and
other workflows. Do not copy a toolkit description into this skill as if it were
the result of direct observation.

