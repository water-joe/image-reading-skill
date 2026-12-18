# Math and Formula Reading

Use this reference when the image contains an equation, inequality, graph,
geometry, handwritten derivation, or worked solution.

## Build a reading checklist

Identify what the image actually supplies:

- question or statement
- known values, constraints, and domain
- formula or expression
- graph axes, scales, labels, and marked points
- worked steps or corrections
- answer choices

Do not let surrounding notes in a Markdown file substitute for reading the
image itself. The file may explain what the user was thinking, but the image is
the visual evidence.

## Protect mathematically meaningful glyphs

Verify these at high resolution before using an expression:

- minus sign vs. fraction bar, dash, or underline
- centered dot vs. decimal point
- \(x\), \(\times\), and a handwritten cross
- prime marks, superscripts, subscripts, and ellipses
- parentheses, absolute-value bars, floor/ceiling bars, and set braces
- \(\in\), \(\ni\), \(\subset\), \(\le\), \(\ge\), and approximate signs
- arrows indicating implication, convergence, or transformation
- \(\pi\), \(n\), \(h\), and handwritten letters with similar strokes
- indexing limits, especially \(n\to\infty\), \(x\to0^+\), and \(x\to0^-\)

Read the full local token before converting it into LaTeX. A symbol can be
correct in isolation but wrong once its operator scope is taken into account.

## Reconstruct structure

- Keep numerator and denominator boundaries explicit.
- Keep limits attached to the correct operator.
- Keep case braces aligned with their conditions.
- Mark domains and intervals with their open/closed endpoints.
- For sums/products, verify the index and both bounds.
- For matrices, verify row and column alignment.
- For graphs, separate visual facts (shape, intercepts, asymptotes) from inferred
  mathematical claims.

Translate to LaTeX only after the visual reading is stable. Do not silently fix
a suspicious formula just because a standard problem seems intended; label the
uncertainty or state both plausible readings.

## Verify worked solutions

Check each equation transition, not only the final answer. A solution may be
mathematically valid yet differ from the image because a line was skipped,
reordered, or misread. Quote the source's conclusion and note contradictions
between the image and accompanying notes.

Check the image boundary before completing a solution. If the source stops mid-derivation, mid-sentence, or before the requested final value, state where it is truncated and do not supply the missing step or answer.

## Before answering

Re-check the one or two symbols or conditions that would change the result.
For a limit, domain, inverse function, or piecewise expression, explicitly verify
the boundary points and the scope of every piece.

