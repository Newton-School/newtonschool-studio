---
name: Case study title
industry: Industry · Project type
problem: One sentence describing the problem.
build: One sentence describing what NewtonSchool Studio built.
tags:
  - TypeScript
  - PostgreSQL
  - AWS
result: One concise result or a labelled placeholder
screen: Product area · screenshot label
order: 99
---

## What was stuck

Describe the client context, the current state and why the problem had not moved forward.

## Constraints

List the user, operating, technical, data, regulatory and timeline constraints that shaped the work.

## What we decided

Explain the important product and technical decisions. Include the alternatives considered when they help a technical reader understand the trade-off.

## The system

Describe the product, important workflows, architecture and technical boundaries. Use screenshots, diagrams and code where they provide evidence.

## How we validated it

Document the acceptance criteria, tests, evaluations, user checks and production observations used to decide that the system was ready.

## What went into production

State what was actually deployed or handed over. Mark proposed and designed work clearly.

## What changed

Report approved outcomes. Leave out figures the client hasn't approved.

## Handover

Explain what the client received and how they run the system.

<aside class="callout">
  <strong>Publication note</strong>
  <p>Add validation evidence, delivery dates, operational metrics and handover details only after client approval.</p>
</aside>

## Authoring reference

### Supported Markdown

- Headings, paragraphs, lists, links, images, and blockquotes
- Tables, task lists, and strikethrough through GitHub Flavoured Markdown
- Syntax-highlighted fenced code blocks
- Mermaid diagrams using a `mermaid` fenced code block
- Callouts using `<aside class="callout">...</aside>`
- Toggles using `<details><summary>Title</summary>...</details>`
- Local video using `<video controls src="/case-studies/example.mp4"></video>`
- Local audio using `<audio controls src="/case-studies/example.mp3"></audio>`
- Trusted embeds using an `<iframe>` with a title and HTTPS source

Store local media under `public/case-studies/` and reference it from `/case-studies/filename.ext`.

### Automatic layouts

`lib/rehype-case-format.ts` turns these patterns into designed layouts. Write plain Markdown and keep to the patterns.

| Write this | Shown as |
| --- | --- |
| Any `##` heading | A numbered section |
| The first paragraph under `## Summary` | A larger lead paragraph |
| `### Decision 1: short title` under `## Key decisions` | A numbered decision card holding everything until the next `###` |
| A table whose first column is `Option`, with ` (chosen)` after one option | Side-by-side option cards, the chosen one highlighted |
| A table whose first column is `Problem`, `Challenge` or `Issue` | Incident cards, with the last column marked as the outcome |
| A table whose first column is `When` or `Weeks` | A vertical timeline |
| A two-column table whose first column is `Difficulty` | A grid of difficulty cards |
| A bullet list under `## Results` | Result cards. Start an item with a bold phrase to make it the card's headline |
| Bullets or paragraphs that start with a bold sentence under `## Lessons…` | Numbered lesson cards |
| Paragraphs that start with a bold sentence under `## What went wrong…` | Numbered incident cards |
| A `Layer | Technology` table, or a comma-separated paragraph, under `## Stack` | Technology chips |

Any other table stays a table. Keep data and proof, such as measurements, in tables.

### Pixel art

Put a figure on its own line, with a blank line before and after it:

`<figure data-pixel="monolith"><figcaption>Say what the picture shows.</figcaption></figure>`

Spot art needs a caption, because the picture itself is hidden from screen readers. Interactive explainers, such as `five-roses`, have their own text. An unknown name stops the build. Don't put a figure between the paragraphs in a "What went wrong" or "Lessons" section, because it splits the cards. The names are in `scripts/case-art/spots.py` and `components/case-art/index.tsx`.

### Links

- **Explain a term:** add a title that starts with `Explained on:`, such as `[queueing theory](https://en.wikipedia.org/wiki/Queueing_theory "Explained on: Wikipedia")`. It gets a dotted underline. Link a term only where it first appears, and read the page to check that it covers the right meaning.
- **Show a source:** use a normal link.
- **Further reading:** end the study with sources that explain its ideas. Don't explain what they don't cover, or compare them with our project.
- Don't put links in headings, stack lists or the first column of an `Option` table.
- In web addresses, write `(` as `%28` and `)` as `%29`.

### Client-facing wording and private details

- **Write with confidence.** Clients read these pages. Describe what we built, decided, fixed and achieved.
- **Leave out gaps and disclaimers.** Don't write "we didn't", "not yet", "not confirmed" or "from project records". Don't list limits, open risks or past corrections. If a problem was fixed, say so. If not, leave it out.
- **Only publish claims we can support.** If we can't support a claim, leave it out instead of adding a disclaimer. Never call something fixed or measured unless it is.
- **Don't say whether work is live.** Don't use "Live" labels, "went live" or "now runs on". Use "built" or "delivered" instead. You can still name features such as live tracking.
- **Keep project stages clear.** Use `proposed` or `designed` for ideas and plans, and describe what they offer.
- **Don't label evidence.** If it's on the page, it's our work.
- **Don't mention our source code.** Leave out our repositories, code links, commit IDs, file paths, download steps and commands that need our code. Links to other organisations' projects are fine.
- **Check what each number counts** before publishing it.
- **Use only recorded alternatives.** If there aren't any, leave that part out.
- **Add a date:** put `updated: "2026-12-01"` in the details at the top of the file, and keep the quotation marks.
- **Describe new diagrams:** add `accTitle:` and `accDescr:` below the first line of each Mermaid diagram.

### Shared marks

Add these as empty tags. An unknown name stops the build.

| Tag | Where to put it | Names |
| --- | --- | --- |
| `<span data-marker="lock"></span>` | At the end of a `### Decision` heading | fork, layers, loop, shield, person, filter, coins, lock, nodes, handover, repeat, rules, label, check |
| `<span data-incident="fixed"></span>` | In any cell of an incident row | fixed, improved |
| `<span data-timeline="launch"></span>` | In the first cell of a timeline row | start, build, launch, plan, before |
| `<span data-status="built"></span>` | Before or after the text it describes | built, designed, proposed, handed-over |
| `<figure data-pixel="divider-zuvees"></figure>` | On its own line before a `##` heading, about twice in each study | divider- followed by the study's file name |

- Say "fixed" only when the problem is gone, and "improved" when it happens less often or costs less. Leave out partly fixed and open problems.
- Incidents without a tag are marked "Fixed" only when the section heading says "how we fixed it". Otherwise, they have no mark.
- Timeline rows without a tag use "build", or "plan" in a `Weeks` table.

```mermaid
flowchart LR
  Input --> Service --> Result
```

```ts
export const example = "Syntax-highlighted code";
```

<aside class="callout">
  <strong>Callout title</strong>
  <p>Use callouts for constraints, decisions, or publication notes.</p>
</aside>

<details>
  <summary>Expandable section</summary>

  Add supporting detail here.
</details>
