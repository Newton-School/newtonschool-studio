# NewtonSchool Studio

Single-page marketing website for NewtonSchool Studio, an engineering studio based in Bengaluru, India that takes hard product and technical problems through to production software.

The site presents NewtonSchool Studio's problem-led positioning, delivery system, production work, engagements, engineering coverage, technical notes, FAQs, and booking flow. Its primary conversion goal is a 20-minute scoping call. The secondary action is downloading the one-page PDF.

## Features

- Responsive layouts for mobile, tablet, and desktop
- Light and dark themes with saved browser preference
- Newton School's Grauity brand colors and semantic surface tokens
- Sticky desktop navigation and mobile booking bar
- Reusable cards for problem states, delivery forces, case studies, packages, technical notes, and FAQs
- Accessible headings, controls, focus states, and image descriptions
- Reduced-motion support
- Line-based architecture illustration and labelled screenshot placeholders
- Downloadable NewtonSchool Studio one-page PDF
- Markdown-powered case studies with automatic preview routes
- Mermaid diagrams, syntax-highlighted code, media, embeds, callouts, and toggles
- Centralized content for copy updates

## Technology

- Next.js 16 with the App Router
- React 19
- TypeScript
- Tailwind CSS and PostCSS
- Plain CSS for the project-specific visual system and responsive layouts
- Headless Chrome for generating the downloadable PDF from HTML

## Getting started

Install dependencies:

```bash
npm install
```

Start the development server:

```bash
npm run dev
```

Open [http://localhost:3000](http://localhost:3000).

## Analytics

The production build loads the NewtonSchool Studio Google Tag Manager container:

```bash
GTM-TMJX9LXH
```

Analytics is disabled during local development so developer visits do not affect reporting. `NEXT_PUBLIC_GOOGLE_TAG_MANAGER_ID` can override the production container when needed. The value is included at build time because this site is statically exported. After changing the container ID, rebuild, deploy, and purge the CDN cache. Publishing tag changes inside the same GTM container does not require another deployment or cache purge.

For free visitor reporting, create a Google Analytics 4 property and add its Google tag inside GTM. GA4 provides the reporting interface directly; Looker Studio can be connected to the same GA4 property when a custom dashboard is needed.

## Available scripts

```bash
npm run dev
```

Starts the local development server.

```bash
npm run build
```

Creates an optimized production build using Next.js and webpack.

```bash
npm start
```

Runs the production build locally.

```bash
npm run lint
```

Runs TypeScript validation without emitting files.

## Project structure

```text
app/
  globals.css          Global tokens, themes, components, and responsive styles
  layout.tsx           Root layout and page metadata
  page.tsx             Home page route
components/
  studio-page.tsx      Page sections and reusable UI components
content/
  case-studies/       Markdown source files for case studies
  site.ts              Editable site copy and structured content
public/
  newtonschool-studio-one-pager.pdf
scripts/
  one-pager/           HTML source, assets and build script for the one-page PDF
```

## Editing content

Most general marketing copy and structured content lives in [`content/site.ts`](content/site.ts). Update this file to change:

- Problem states and AI-era positioning
- Delivery forces and evidence gates
- Packages, outcomes, and pricing
- Representative and full technology coverage
- Studio Lab notes
- FAQs

Layout and interactive behavior live in [`components/studio-page.tsx`](components/studio-page.tsx). Theme variables and responsive styles live in [`app/globals.css`](app/globals.css).

## Writing case studies

Case studies live in [`content/case-studies/`](content/case-studies). Each published `.md` file automatically creates:

- A card in the homepage Work section
- A static preview route at `/work/<filename>`
- Page metadata derived from its front matter

Copy [`content/case-studies/_template.md`](content/case-studies/_template.md) to create a case study. Files beginning with `_` are ignored by the site.

Every case study requires this front matter:

```yaml
---
name: Case study title
industry: Industry · Project type
problem: One sentence describing the problem.
build: One sentence describing what was built.
tags:
  - TypeScript
  - PostgreSQL
result: A concise result or labelled placeholder
screen: Product area · screenshot label
order: 10
---
```

The renderer supports standard Markdown plus:

- GitHub Flavoured Markdown tables, task lists, and strikethrough
- Syntax-highlighted fenced code blocks
- Mermaid diagrams in `mermaid` fenced code blocks
- `<aside class="callout">` callouts
- `<details>` and `<summary>` expandable sections
- Images, HTML video and audio elements
- Trusted iframe embeds

Store local media under `public/case-studies/` and reference it with `/case-studies/filename.ext`. Raw HTML is supported because case studies are trusted, repository-controlled source files. Do not render untrusted user-submitted Markdown through this pipeline.

## Design system

The interface follows Newton School's [Grauity design system](https://grauity.newtonschool.co/):

- Brand blue `#0673F9` for primary actions and links
- Mona Sans as the preferred sans-serif typeface with system fallbacks
- Semantic light and dark surfaces
- Thin neutral borders
- 8px control radius
- Visible focus states
- Restrained motion that respects `prefers-reduced-motion`

## Regenerating the one-page PDF

The one-pager is authored as HTML in [`scripts/one-pager/`](scripts/one-pager/) (`onepager.html` plus its logos and fonts) and rendered to A4 PDF with headless Chrome. It requires Google Chrome or Chromium (set `CHROME_BIN` to use a non-standard install):

```bash
npm run one-pager
```

The generated file is written to:

```text
public/newtonschool-studio-one-pager.pdf
```

## Current placeholders

The following items require confirmed production information before launch:

- Cal.com or Calendly booking embed
- Code and IP ownership policy
- Support and warranty terms
- Client approval for names, project details, and published metrics
- Approved product screenshots for case-study cards

Placeholders are labelled in the interface so they cannot be mistaken for confirmed content.

## Validation

The initial implementation has been checked at these viewport widths:

- 375px mobile
- 768px tablet
- 1440px desktop

Both light and dark themes were reviewed. The production build and TypeScript validation pass successfully.
