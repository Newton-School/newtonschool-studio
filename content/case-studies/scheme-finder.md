---
name: Welfare Scheme Finder
industry: Public sector · Information access
partner: A public technical institute and a non-profit
problem: Welfare schemes, scholarships and jobs were spread across hundreds of government sites in different formats, so the people they were meant for could not find them or tell whether they qualified.
build: A scraping and structuring pipeline across 13 states, a relational model built around eligibility, and a portal that matches each citizen's profile to the schemes they qualify for, handed over to the institute.
tags:
  - Django REST
  - Next.js
  - PostgreSQL
  - Puppeteer
  - Celery
result: Scrapers for 13 states, an eligibility-matching portal, handed over to the partner institute
image: /work/scheme-finder/cover.jpg
imageAlt: Portal showing scholarships filtered by department and state, with a scheme detail panel showing the description, apply button and related schemes.
metrics:
  - value: 13 states
    label: covered by scrapers for schemes, scholarships and jobs
  - value: 6 stages
    label: from a raw government page to an eligibility-aware record
  - value: Handed over
    label: running on the institute's servers, with code ownership transferred
order: 4
---

<aside class="callout">
  <strong>At a glance</strong>
  <p><b>Partners:</b> a public technical institute and a non-profit that supports underserved communities. <b>What we built:</b> a portal that collects government schemes, scholarships and job openings, structures them and shows each citizen what they may be eligible for. <b>Team:</b> six engineers led by a NewtonSchool Studio technical owner. <b>Delivery:</b> two versions, then a full handover of the servers and code to the institute.</p>
</aside>

## Summary

India has thousands of welfare schemes, scholarships and job programs across central, state and departmental governments. For the communities they are meant for, the problem is often not that support does not exist. It is that nobody can find it, or tell whether it applies to them.

With the institute and the non-profit, we built a portal that brings this information together. It [scrapes](https://en.wikipedia.org/wiki/Web_scraping "Explained on: Wikipedia") scheme information from government websites, turns inconsistent pages into structured records, and lets a citizen fill in a profile once to see the schemes, scholarships and jobs they may qualify for, with the documents they need and a link to the official source.

The interesting engineering problem is not scraping. It is turning messy public data into something reliable enough to make an eligibility decision on. This document explains how we approached that, what we built in each version, what is still incomplete, and how the system was handed over.

## The people it serves

The portal was built for underserved communities and the people who support them:

- **Citizens** looking for financial aid, welfare support or opportunities they are entitled to.
- **Students** looking for scholarships.
- **Job seekers** looking for government openings.
- **Social workers and community organisations** who help others find and apply for support, and need one reliable place to look.

The goal was to make education, financial aid and job opportunities easier to find.

## The problem, in plain language

Imagine trying to find a scholarship you qualify for. The information might be on a central ministry site, a state department site, a district portal or a PDF circular. Each site is organised differently. Some list eligibility as clear criteria. Most bury it in paragraphs. The same scheme appears on several sites with slightly different details. Some pages are out of date. Very few tell you plainly which documents to bring.

A person with time, internet access and confidence might piece it together. The people these schemes are meant for often have the least of all three.

So the portal had to do three things:

1. **Collect** scheme, scholarship and job information from many government sources, automatically and repeatedly.
2. **Structure** it, so that eligibility, benefits, procedures and documents become fields a computer can filter on.
3. **Match** it to a person, so a citizen sees what applies to them rather than everything that exists.

## Why this is hard

Collecting the data is the easy part. Making it reliable enough to act on is the real work.

| Difficulty | What it means in practice |
| --- | --- |
| Every state publishes differently | Each portal has its own layout, URLs, pagination and HTML. Scrapers break when a site changes |
| [Duplicates](https://en.wikipedia.org/wiki/Record_linkage "Explained on: Wikipedia") | The same scheme appears on several portals with slightly different wording |
| Conflicting information | Deadlines, eligibility rules or required documents differ between sources |
| Eligibility written as prose | Income limits, categories, occupation, age and education requirements sit inside paragraphs, not fields |
| Missing fields | Many schemes do not state income, category, geography, occupation or documents at all |
| Freshness | Schemes change, close and reopen, so data goes stale quickly |
| Many conditions at once | Eligibility can depend on state, income, category, gender, occupation, age, education and documents together |
| Trust | Automated extraction cannot guarantee accuracy, so some records need a person to check them |

## Key decisions

### Decision 1: a canonical schema first, scrapers second <span data-marker="layers"></span>

Every source is different, so we did not let any source define the data. We designed one [canonical schema](https://www.enterpriseintegrationpatterns.com/patterns/messaging/CanonicalDataModel.html "Explained on: Enterprise Integration Patterns") that reflects how government actually organises schemes, and wrote every scraper to fill that schema. Adding a new state means writing a new extractor, not redesigning the database.

<figure data-pixel="one-schema"><figcaption>Every source has its own layout. Each scraper fills the same schema.</figcaption></figure>

### Decision 2: a relational model built for eligibility <span data-marker="nodes"></span>

A keyword search would have been quicker to build and much less useful. Instead, we built the PostgreSQL model so that beneficiaries, criteria, documents, sponsors and benefits are separate entities linked to each scheme. That is what lets the portal answer "which schemes apply to an undergraduate from this group in this state" rather than "which pages mention scholarships".

### Decision 3: AI for structure, people for doubt <span data-marker="person"></span>

Turning paragraphs of eligibility text into fields is a good job for a [language model](https://en.wikipedia.org/wiki/Large_language_model "Explained on: Wikipedia"). Deciding whether a record is right is not. AI-assisted structuring converts free text into structured fields, and records the system is unsure about go to manual review in an admin panel instead of straight to citizens.

### Decision 4: let feedback reshape the filters <span data-marker="filter"></span>

The first filters followed our assumption: type, eligibility and deadlines. Feedback from the institute showed that people navigate by who runs a scheme and who it is for. The filters were rebuilt around central or state, department and beneficiary group, and later regrouped under plain, generic names because official department names meant little to users.

### Decision 5: build for handover from the start <span data-marker="handover"></span>

The portal was always going to be run by the institute, not by us. We used widely known tools, Django, Next.js, PostgreSQL and Docker, documented the system as we went, and planned the move to the institute's own infrastructure as part of the project, not as an afterthought.

<figure data-pixel="divider-scheme-finder"></figure>

## The system

### Architecture

```mermaid
flowchart LR
  subgraph Sources[Government sources]
    S1[State portals]
    S2[Department sites]
    S3[Scholarship and job pages]
  end
  Sources --> SC[Scrapers<br/>Puppeteer, BeautifulSoup]
  SC --> PL[Pipeline<br/>clean, dedupe, classify,<br/>map documents, track source]
  PL --> DB[(PostgreSQL<br/>on Amazon RDS)]
  PL -. uncertain .-> AD[Admin panel<br/>manual review]
  AD --> DB
  CB[Celery Beat and Redis<br/>scheduled scraping] --> SC
  DB --> API[Django REST API]
  API --> UI[Next.js portal]
  UI --> U[Citizens, students,<br/>job seekers, NGOs]
```

- **Scrapers.** Puppeteer drives a [headless browser](https://en.wikipedia.org/wiki/Headless_browser "Explained on: Wikipedia") for dynamic sites. BeautifulSoup parses static HTML.
- **Pipeline.** Each record moves through six stages, described below.
- **Database.** PostgreSQL on Amazon RDS holds the canonical schema.
- **API.** Django and Django REST Framework expose the data to the frontend.
- **Portal.** Next.js [renders pages on the server](https://developer.mozilla.org/en-US/docs/Glossary/SSR "Explained on: MDN"), which keeps them fast and visible to search engines.
- **Scheduling.** [Celery Beat](https://docs.celeryq.dev/en/stable/userguide/periodic-tasks.html "Explained on: Celery") with Redis as the [message broker](https://en.wikipedia.org/wiki/Message_broker "Explained on: Wikipedia") runs scraping on a schedule. The first run loads everything. Later runs pick up changes.
- **Admin panel.** Administrators add or correct schemes by hand and bulk-upload opportunities.

### The six-stage pipeline

```mermaid
flowchart LR
  E[1 Extract] --> C[2 Clean and<br/>standardise]
  C --> D[3 Deduplicate]
  D --> Q[4 Classify<br/>eligibility]
  Q --> M[5 Map<br/>documents]
  M --> F[6 Track source<br/>and freshness]
```

1. **Extract** the raw scheme, scholarship or job from each source.
2. **Clean and standardise** text, dates, names and categories into the canonical format.
3. **Deduplicate** the same scheme published on several sites.
4. **Classify eligibility**, turning free-text conditions into structured criteria, with AI assistance.
5. **Map documents**, linking each scheme to the specific documents it requires.
6. **Track source and freshness**, keeping a link to the official page and when it was last seen.

<figure data-pixel="sorting-line"></figure>

### The data model

```mermaid
erDiagram
  STATE ||--o{ DEPARTMENT : has
  DEPARTMENT ||--o{ ORGANISATION : has
  DEPARTMENT ||--o{ SCHEME : runs
  SCHEME ||--o{ CRITERIA : "eligible if"
  SCHEME ||--o{ PROCEDURE : "apply by"
  SCHEME }o--o{ BENEFICIARY : "meant for"
  SCHEME }o--o{ DOCUMENT : requires
  SCHEME }o--o{ SPONSOR : "funded by"
  SCHEME {
    text title
    text description
    datetime introduced_on
    datetime valid_upto
    string funding_pattern
    url scheme_link
  }
```

- **State, Department, Organisation** mirror how government is organised: a state has departments, and departments have implementing organisations.
- **Scheme** is the central record: title, description, responsible department, introduction and expiry dates, funding pattern and a link to the official page.
- **Beneficiary** groups such as students, farmers and women link to schemes through a [join table](https://en.wikipedia.org/wiki/Associative_entity "Explained on: Wikipedia"), so one scheme can serve several groups.
- **Criteria** hold eligibility conditions as description and value pairs.
- **Procedure** holds the steps to apply.
- **Document** lists required documents, such as an [Aadhaar](https://en.wikipedia.org/wiki/Aadhaar "Explained on: Wikipedia") card or income certificate, linked through a join table.
- **Sponsor** and **Benefit** record who funds a scheme and what kind of benefit it gives.

Every model carries a creation timestamp in Indian Standard Time, which supports freshness tracking.

<details>
  <summary>For engineers: the API</summary>

The Django [REST API](https://en.wikipedia.org/wiki/REST "Explained on: Wikipedia") exposes 16 endpoints. Listing endpoints support ordering, and scheme lists can be filtered by department or state.

| Endpoint | Purpose |
| --- | --- |
| `/api/v1/states/` | List states |
| `/api/v1/states/<id>/` | One state |
| `/api/v1/states/<id>/schemes/` | Schemes for a state |
| `/api/v1/departments/` | List departments |
| `/api/v1/organisations/` | List organisations |
| `/api/v1/schemes/` | List schemes, newest first, filterable by department |
| `/api/v1/schemes/<id>/` | One scheme with full detail |
| `/api/v1/beneficiaries/` | Beneficiary groups |
| `/api/v1/scheme-beneficiaries/` | Scheme to beneficiary links |
| `/api/v1/benefits/` | Benefit types |
| `/api/v1/criteria/` | Eligibility criteria |
| `/api/v1/procedures/` | Application steps |
| `/api/v1/documents/` | Document types |
| `/api/v1/scheme-documents/` | Scheme to document links |
| `/api/v1/sponsors/` | Sponsor types |
| `/api/v1/scheme-sponsors/` | Scheme to sponsor links |

**Simplified illustration of eligibility matching.** This is not production code. It shows why the [relational model](https://en.wikipedia.org/wiki/Relational_model "Explained on: Wikipedia") matters.

```python
def schemes_for(profile):
    return (Scheme.objects
        .filter(department__state__state_name=profile.state)
        .filter(beneficiaries__beneficiary_type__in=profile.groups)
        .exclude(valid_upto__lt=timezone.now())
        .distinct())
```

Because beneficiaries, states and validity are real fields and relations, the question becomes a query rather than a text search.
</details>

### What a citizen sees

The portal has three sections: schemes, scholarships and job openings. Each can be filtered by central or state, department and beneficiary group, and searched by keyword. Selecting a scheme opens a side panel with the description, eligibility, benefits, how to apply, required documents, a link to apply, and related schemes.

With an account, a citizen fills in an eligibility profile once, covering details such as state, category, education, [BPL](https://en.wikipedia.org/wiki/Below_Poverty_Line "Explained on: Wikipedia") card status, disability, occupation and employment. The portal then recommends schemes that match, and lets them save schemes for later.

<figure data-pixel="profile-match"><figcaption>A citizen fills in one profile, and the portal recommends the schemes that match.</figcaption></figure>

![Citizen profile with state, category, education, BPL card, disability and occupation, used to match schemes. Personal details are covered.](/work/scheme-finder/detail-eligibility-profile.jpg)

### Infrastructure

```mermaid
flowchart LR
  G[Source] --> B[Build<br/>Docker image]
  B --> R[Amazon ECR]
  R --> E[EC2<br/>pull and run containers]
  E --> N[Nginx]
  ALB[Application Load Balancer] --> N
  E --> RDS[(Amazon RDS<br/>PostgreSQL)]
  E --> CW[Celery workers<br/>and Redis]
```

The application runs in [Docker containers](https://en.wikipedia.org/wiki/Containerization_%28computing%29 "Explained on: Wikipedia") on AWS EC2. A source, build and deploy pipeline builds images and stores them in Amazon ECR. The EC2 host logs in to ECR, pulls the latest images and runs them on fixed ports behind [Nginx](https://en.wikipedia.org/wiki/Nginx "Explained on: Wikipedia"), with an Application [Load Balancer](https://en.wikipedia.org/wiki/Load_balancing_%28computing%29 "Explained on: Wikipedia") in front. Amazon RDS runs PostgreSQL. Celery workers and Redis run the scheduled scraping.

<figure data-pixel="divider-scheme-finder"></figure>

## How it was delivered

### Version 1: collect and show

The first version had a one-month target and a narrow scope: scrape schemes, scholarships and jobs, store them, and show them with filters.

- Figma wireframes, then high-fidelity designs for the schemes page and filters.
- Puppeteer scrapers for schemes, scholarships and jobs.
- The PostgreSQL database and Django REST API.
- The Next.js portal with filters, rebuilt after feedback around central or state, department and beneficiary.
- AI structuring and scheduled scraping started.
- Docker containers deployed on AWS, initially on our own account.

### Version 2: personal and manageable

The second version made the portal personal and gave administrators control.

- A full redesign with vertical filters, a side panel and a new landing page, reworked again after the institute's feedback.
- Sign-up, log-in and profile pages.
- Saved schemes, added during the version at the partners' request.
- Personalised recommendations from the profile, the Preferences feature.
- Search, with departments and beneficiaries regrouped under generic names.
- An admin panel for manual additions, corrections and bulk uploads.
- AI-based data structuring and Celery-scheduled scraping completed.
- Migration to the institute's servers and database.
- Ownership of the GitHub organisation transferred to the institute.

### Coverage, honestly stated

<figure data-pixel="state-tiles"></figure>

| Item | Status |
| --- | --- |
| States with scrapers | <span data-status="built"></span> 13 |
| States loaded into the database at the close of Version 1 | <span data-status="partial"></span> 7. The remaining six were scraped and queued for loading |
| States not yet covered | <span data-status="not-yet"></span> 17, listed in the closure report for future work |
| Analytics and reporting for administrators | <span data-status="not-yet"></span> Not completed |
| Content in regional languages | <span data-status="not-yet"></span> Not handled yet |
| Scraping PDF documents | <span data-status="not-yet"></span> Not handled yet |
| Domain mapping on the institute's infrastructure | In the institute's hands at handover |

We state this plainly because the remaining work is real, and because a portal that claims full coverage it does not have would mislead exactly the people it is meant to help.

## Handover

At handover, the platform moved to the institute's own servers and database, and ownership of the GitHub organisation was transferred to the institute. Its team received:

- An admin panel manual, so non-engineers can add, correct and bulk-upload schemes.
- A deployment guide covering the build, the container registry, EC2 setup, Nginx, the load balancer, Celery and Redis, and the database.
- Project documentation covering purpose, audience, requirements, architecture, the data model and every API endpoint.

<figure data-pixel="handover-keys"><figcaption>The institute now runs the platform on its own servers and owns the code.</figcaption></figure>

The launch focused on higher-education scholarships with the non-profit partner, including filters by income, so the first users got the most useful slice of the data first.

## Results

- **Scrapers for schemes, scholarships and jobs across 13 states.**
- **A six-stage pipeline** from a raw government page to a structured, eligibility-aware record, with AI-assisted structuring and manual review for uncertain records.
- **A relational model built for eligibility**, so citizens see what applies to them, not just what exists.
- **A personalised portal** with profiles, recommendations and saved schemes.
- **An admin panel** that lets the institute keep the data right without engineers.
- **A complete handover**: the institute runs the platform on its own infrastructure and owns the code. <span data-status="handed-over"></span>

## Lessons for engineering teams

- **Design the schema before the scrapers.** One canonical model made every new source a contained piece of work.
- **Model the question your users ask.** Relational eligibility turned search into matching.
- **Use AI where it is strong and people where it is not.** Structuring text is a model's job. Deciding a record is right needs a person when the model is unsure.
- **Let real feedback overrule your first idea.** The filters people actually used were not the ones we first designed.
- **Plan the handover from day one.** Familiar tools and steady documentation made it possible to hand the system over completely.
- **Be honest about coverage.** In public-interest software, overstating completeness does harm.

<details>
  <summary>Glossary for non-engineers</summary>

- **Scraping:** using software to read information from websites automatically.
- **Headless browser:** a web browser run by software, without a screen, used to read dynamic pages.
- **Canonical schema:** one agreed structure that all data is converted into, whatever its source.
- **Deduplication:** finding and merging records that describe the same thing.
- **Relational database:** a database where records are linked to each other, such as a scheme to its required documents.
- **API:** the interface other software uses to read or change data.
- **Message broker:** software that queues jobs so background workers can pick them up, here Redis.
- **BPL:** below poverty line, a government classification used in many welfare schemes.
</details>

## Stack

Puppeteer, BeautifulSoup, Python, Django, Django REST Framework, Next.js, PostgreSQL, Celery, Celery Beat, Redis, Docker, Nginx, AWS (EC2, RDS, Application Load Balancer, ECR), Figma.

## Further reading

These sources explain the ideas behind this project. They aren't evidence of its results. Research from other projects doesn't show how accurate this portal is.

### AI and eligibility rules

- **[AI-Powered Rules as Code: Experiments with Public Benefits Policy](https://digitalgovernmenthub.org/publications/ai-powered-rules-as-code-experiments-with-public-benefits-policy/)** (Georgetown University, 2025): tests of AI models on US benefits policy. It says people must review what the models produce.
- **[A Methodology for Using Large Language Models to Create User-Friendly Applications for Medicaid Redetermination and Other Social Services](https://pmc.ncbi.nlm.nih.gov/articles/PMC11361957/)** (Ratna and others, 2024): turning Medicaid rules from three US states into eligibility tools. It warns that AI can be wrong and that results need careful checks. Some authors worked at technology companies.
- **[OpenFisca](https://openfisca.org/en/)** (project website): an open-source tool for turning laws and benefits rules into code. It's an alternative approach, and this project doesn't use it.

### Organising and matching records

- **[Canonical Data Model](https://www.enterpriseintegrationpatterns.com/patterns/messaging/CanonicalDataModel.html)** (Enterprise Integration Patterns): using one shared data format, so each source only needs to be translated once.
- **[Splink](https://moj-analytical-services.github.io/splink/)** (UK Ministry of Justice): an open-source tool for matching records that don't share an ID. It's an example of duplicate matching, and this project doesn't list it as one of its tools.
- **[GovernmentService](https://schema.org/GovernmentService)** (Schema.org): a shared way to describe government services, including benefits. This project uses its own data structure.
- **[Many-to-many relationships](https://docs.djangoproject.com/en/5.2/topics/db/examples/many_to_many/)** (Django documentation): how Django handles links like those between schemes and the groups they serve.

### Responsible data collection

- **[RFC 9309: Robots Exclusion Protocol](https://www.rfc-editor.org/rfc/rfc9309.html)** (IETF standard): how websites use robots.txt to tell crawlers which pages to avoid. It says these rules "are not a form of access authorization", so a scraping project should also check each site's terms and access rules.
- **[Introduction to robots.txt](https://developers.google.com/search/docs/crawling-indexing/robots/intro)** (Google Search Central): how robots.txt helps stop crawlers from overloading a site, and why it doesn't keep pages private.
- **[Puppeteer](https://pptr.dev/)** (official documentation): the browser automation tool used for pages that load their content dynamically.
- **[Beautiful Soup](https://www.crummy.com/software/BeautifulSoup/bs4/doc/)** (official documentation): the Python library used to read static HTML.

### Reliable scheduling and languages

- **[Periodic Tasks](https://docs.celeryq.dev/en/stable/userguide/periodic-tasks.html)** (Celery documentation): how to schedule tasks. It advises running only one scheduler for each schedule, to avoid duplicate tasks.
- **[Tasks](https://docs.celeryq.dev/en/stable/userguide/tasks.html)** (Celery documentation): how to retry tasks, and why running one twice should be safe.
- **[Internationalization](https://nextjs.org/docs/app/guides/internationalization)** (Next.js documentation): how to offer a site in several languages. The portal didn't have regional languages at handover, so this is a useful next step.
