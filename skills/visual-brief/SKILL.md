---
name: visual-brief
description: Explain something as a diagram-first HTML page instead of a wall of text. Use whenever the user must understand, approve or choose between options - a plan, architecture, data flow, refactor, sweep or review findings, a decision with trade-offs, or anything with more than ~3 moving parts - and whenever they say "show me", "draw it", "visualize", "make an HTML", or "I don't get it". Skip it for one-line answers and simple status.
---

# Visual Brief

Pictures land faster than prose. A brief is one dark-themed HTML page: diagrams first, numbers second, words last.
The template already holds all CSS and Mermaid, so write only the content fragment. Never re-create the page shell.

## Make one

```
python <this skill's folder>/brief.py "Title" --sub "one-line context" <<'EOF'
...content fragment...
EOF
```
It saves to `docs/visuals/<date>-<slug>.html` (or the Desktop when there is no `docs` folder), opens it in the default browser and prints the path.
In chat, reply with the path and at most 3 lines. Do not repeat the brief's content.

## Rules

- **One diagram per idea.** Mermaid `flowchart` for flows and architecture, `sequenceDiagram` for who-calls-whom over time, `stateDiagram-v2` for lifecycles, `gantt` for plans, `pie` or CSS bars for proportions. Keep each to ~12 nodes or fewer. Split rather than cram.
- **Words budget:** about 80 words of prose per page, outside tables and labels. Labels of 2-5 words. No paragraphs.
- **Colour means status:** `ok` green = done or safe, `warn` amber = needs a decision, `bad` red = bug or risk. Style Mermaid nodes the same way with `classDef`.
- **Decisions go in an `ask` card** at the top: the question, the options, your recommendation.
- **Show before and after** for refactors: two small diagrams side by side in a `row`.
- **Use real names:** files, functions, ticket titles. Use `file:line` in tables.
- Cheap first: reuse the components below. No images, no JS beyond Mermaid, no hand-drawn SVG unless Mermaid can't express it.

## Components

```html
<div class="card ask"><b>Decide:</b> keep or merge the two email modules? <b>Recommend:</b> merge into mailer.py</div>

<div class="row">
  <div class="card stat"><b class="ok">-212</b><span>lines removed</span></div>
  <div class="card stat"><b class="bad">4</b><span>suspected bugs</span></div>
</div>

<h2>Data flow</h2>
<pre class="mermaid">
flowchart LR
  A[Web form] --> B[Validate] --> C[Save order] --> D[Outbox]
  D -->|publish| E[(Queue)]
  classDef bad stroke:#ff7a70,stroke-width:2px
  class D bad
</pre>

<div class="row"><div><h2>Before</h2><pre class="mermaid">...</pre></div><div><h2>After</h2><pre class="mermaid">...</pre></div></div>

<table><tr><th>Where</th><th>What</th><th>Verdict</th></tr>
<tr><td><code>outbox.py:88</code></td><td>row marked sent after failed publish</td><td><span class="tag bad">BUG</span></td></tr></table>

<p>Dead code <span class="bar" style="width:120px"></span> 120 lines</p>
```

If the brief is meant to last, the file in `docs/visuals` is the record. Mention it once so the user can commit it.
