---
name: University ERP
industry: Higher education · University ERP
partner: A private university
problem: A private university ran attendance, fees, hostel, gate passes, academics and helpdesk as separate, mostly manual processes, with no reliable trail on sensitive actions.
build: One ERP with 25+ modules on a modular monolith, with automated attendance and late fees, KYC and e-sign, payments, and role-based access with an audit log on every sensitive action.
tags:
  - Node.js
  - Express
  - PostgreSQL
  - MongoDB
  - AWS
result: 80% less manual admin work, 99.8% uptime
image: /work/university-erp/cover.jpg
imageAlt: Student dashboard with the module sidebar, campus feed, request status and admin console. Personal details are covered.
metrics:
  - value: 80%
    label: less manual administrative work
  - value: 99.8%
    label: uptime over six months in production
  - value: <200ms
    label: API response time at the 95th percentile
  - value: 100+
    label: documented REST API endpoints
order: 2
updated: "2026-12-01"
---

<aside class="callout">
  <strong>At a glance</strong>
  <p><b>Client:</b> a private university in India. <b>What we built:</b> the university's ERP, covering academics, attendance, fees, hostel, gate passes, mess, helpdesk, identity and documents, plus a learning management system and a rebuilt web frontend. <b>Duration:</b> about one year for the backend, with the frontend rebuild, LMS and fee portals delivered through 2025. <b>Shape:</b> one Node.js application with 25+ modules and 100+ REST endpoints on AWS, and a React and TypeScript frontend. <b>Outcome:</b> 80% less manual administrative work, 99.8% uptime and sub-200ms responses at the 95th percentile.</p>
</aside>

## Two-minute engineering summary

- **Problem:** campus work was split across separate, mostly manual processes, with no reliable history of sensitive changes.
- **Solution:** one application with separate modules, plus scheduled jobs for repetitive work.
- **Main decision:** one application was simpler to run than many small services.
- **Most useful lesson:** expect outside services to send updates late, more than once or out of order.

**You'll learn** how to choose between one application and many services, handle repeated payment updates, make scheduled jobs safer and check performance results.

**Before you start:** it helps to know the basics of APIs and databases. New terms link to short explanations.

## Summary

The university needed one system to run the campus. Its operations were spread across spreadsheets, paper registers and separate tools, and the people running them spent their days reconciling those sources by hand.

We built an [ERP](https://en.wikipedia.org/wiki/Enterprise_resource_planning "Explained on: Wikipedia") that now handles the daily life of the university: who attended which lecture, who paid which fee and when, who left campus and when they came back, which documents a student has verified, and who is allowed to change any of it. It is built as a [modular monolith](https://shopify.engineering/deconstructing-monolith-designing-software-maximizes-developer-productivity "Explained on: Shopify Engineering"), one application with clear internal boundaries, because that gave the university the reliability of a single system without the cost of running a fleet of [microservices](https://en.wikipedia.org/wiki/Microservices "Explained on: Wikipedia") before it needed one.

This document explains the problem, the decisions we made, how the system works, what went wrong along the way and how we fixed it. It is written so that an administrator can follow the story and an engineer can learn from the design.

## The problem, in plain language

A university is a small city. It admits students, teaches them, houses them, feeds them, lets them in and out of the gates, collects fees, answers their complaints and keeps records that regulators and parents care about. Each of those jobs has its own team, its own rules and, before the ERP, its own way of keeping records.

That created five kinds of daily friction.

1. **Attendance was recorded by hand.** Faculty took attendance on paper or in local sheets, and someone had to compile it. Errors were common, and students and parents found out late.
2. **Fees were reconciled manually.** Payments arrived through gateways, bank transfers and offline channels. Staff matched them to students by hand and calculated late fees every cycle.
3. **Onboarding stalled on documents.** Every new student had to submit and verify identity and academic documents. Checking them took time, and the checks were not always consistent.
4. **Departments did not share data.** Hostel, gate pass, finance and academics each kept their own records, so a simple question like "is this student allowed to leave campus tonight?" meant asking several people.
5. **Sensitive actions left no trail.** When someone changed a fee, approved a gate pass or edited a student record, there was often no reliable log of who did it and why.

The university did not need another tool. It needed one backbone that every department could rely on, that kept data consistent, controlled who could do what, recorded every sensitive action, and kept running as the university grew.

## Why this is hard

On paper, an ERP is a set of forms on top of a database. In practice, three things make it difficult.

**Everything is connected.** A fee depends on a student's program and semester. A gate pass depends on hostel status and attendance. A scholarship changes the fee. When modules are built separately, these connections become manual work. When they are built together carelessly, a change in one module breaks another.

**The outside world is unreliable.** Identity verification, e-signatures, document retrieval and payments all happen in other companies' systems. They respond late, respond twice, fail halfway or disagree with your own records. The ERP has to stay correct even when they misbehave.

**People use it every day.** Students check attendance, pay fees and request gate passes at all hours. Downtime during a fee deadline or at the hostel gate is not an inconvenience. It stops the university.

## Constraints

- **One small team.** A pod of student engineers led by a technical owner, without a dedicated operations team.
- **Modules released as they were finished.** Each one was delivered in turn, so new work had to ship without interrupting existing work.
- **Regulated data.** Identity documents, [Aadhaar](https://en.wikipedia.org/wiki/Aadhaar "Explained on: Wikipedia")-based [KYC](https://en.wikipedia.org/wiki/Know_your_customer "Explained on: Wikipedia") and financial records had to be stored and accessed carefully.
- **Different permissions everywhere.** Students, faculty, wardens, finance staff and administrators each needed different access in each module.
- **A university budget.** Infrastructure costs had to stay modest and predictable.

## Key decisions

### Decision 1: a modular monolith, not microservices <span data-marker="fork"></span>

We built the ERP as one deployable application divided into modules with clear boundaries, rather than as many small services talking over the network.

| Option | What it would have meant |
| --- | --- |
| Microservices | Independent scaling per module, but network calls between modules, service discovery, authentication between services, transactions that span services, and many deployments to run and monitor. |
| Modular monolith (chosen) | One codebase and one deployment, transactions that stay inside one database, simpler operations, and modules that can still be extracted later if one needs to scale on its own. |

For a university with tens of thousands of requests a day, the extra moving parts of microservices would have cost more than they returned. The modular monolith gave us one place to enforce rules like "every fee change is logged", while keeping each module's code separate enough that a team could work on hostel logic without touching finance.

<figure data-pixel="monolith"><figcaption>One building, many rooms: every module has its own space, but there is only one application to run.</figcaption></figure>

**A different approach fits when:** parts of the system need to be released, scaled or kept running separately, and the team can support several services.

### Decision 2: a strict layered structure inside every module <span data-marker="layers"></span>

Every module follows the same layers:

```mermaid
flowchart LR
  accTitle: Layers inside each module
  accDescr: Requests pass through routes, controllers, services and repositories. Middleware handles authentication, logging and security.
  R[Routes<br/>endpoints and validation] --> C[Controllers<br/>request and response]
  C --> S[Services<br/>business rules]
  S --> Re[Repositories<br/>database access]
  M[Middleware<br/>auth, logging, security] -.-> R
```

Routes define the endpoints, controllers handle requests, services hold the business rules and repositories talk to the database. Cross-cutting concerns such as authentication, logging and security live in middleware. Because every module looks the same, a new engineer can find their way around any module after learning one.

**A different approach fits when:** a module is small enough for a simpler structure to be easier to understand.

### Decision 3: automate the repetitive work on a schedule <span data-marker="loop"></span>

The most expensive manual work happened on a fixed rhythm: attendance every day, late fees every night, hostel check-ins every evening. Instead of building screens to make that work faster, we removed it with scheduled jobs.

| Job | When it runs | What it does |
| --- | --- | --- |
| Attendance marking | 6:00 PM daily | Marks students absent where attendance was not recorded, updates records and notifies students and parents. A grace period and a manual override protect against wrong marks. |
| Late fee calculation | 12:30 AM nightly | Evaluates overdue payments against configurable fee rules, applies penalties, generates a report and sends reminders. Scholarship students follow their own rules. |
| Late check-in tracking | 9:30 PM daily | Reads gate pass data, identifies students who returned late, updates records and notifies wardens and parents. |

These three jobs are the main source of the 80% reduction in manual administrative work.

<figure data-pixel="campus-evening"></figure>

**A different approach fits when:** a decision needs human judgement, can't easily be undone or must happen immediately.

### Decision 4: treat every external integration as unreliable <span data-marker="shield"></span>

KYC, e-signatures, document retrieval and payments all depend on outside providers. We built each integration with the assumption that it would fail sometimes: [webhooks](https://en.wikipedia.org/wiki/Webhook "Explained on: Wikipedia") are validated, every request has a tracked status, retries use [exponential backoff](https://en.wikipedia.org/wiki/Exponential_backoff "Explained on: Wikipedia"), and every call is logged so a failure can be traced and replayed.

<figure data-pixel="callbacks"><figcaption>Callbacks can arrive late, twice or out of order. Each request has a tracked status, so it can still reach one final state.</figcaption></figure>

**A different approach fits when:** an action can't safely be repeated. Check what happened with the provider before trying again.

<figure data-pixel="divider-university-erp"></figure>

## The system

### Modules

The ERP has more than 25 modules. Grouped by what they do:

- **Core:** authentication with [JWT](https://en.wikipedia.org/wiki/JSON_Web_Token "Explained on: Wikipedia"), [role-based access control](https://en.wikipedia.org/wiki/Role-based_access_control "Explained on: Wikipedia"), user management and the student information system.
- **Academics:** schools and departments, programs, courses, sections, lectures with recurring schedules, and the academic calendar.
- **Student life:** attendance (lecture-wise, with QR code attendance through the campus camera integration and attendance analytics), gate pass and exit management, hostel room allocation, mess, room booking, clubs, notice board, directory, complaints and the help centre.
- **Finance:** fee structures per program and semester, payment tracking against transaction references, offline payment verification, fines, scholarships, late fees, and separate fee portals for students and administrators.
- **Identity and documents:** Aadhaar-based KYC and e-signatures for student undertakings through an outside provider, verified document retrieval through [DigiLocker](https://en.wikipedia.org/wiki/DigiLocker "Explained on: Wikipedia"), and face-recognition campus access.
- **Administration:** faculty management and workload, infrastructure and maintenance requests, digital undertakings with student and parent e-signatures, program manager tools, system-wide settings and feature flags, approvals and reporting.
- **Learning:** a learning management system with student and faculty interfaces, recurring lecture scheduling and a unified calendar.

![Gate pass history with out time, in time, location, reason and status for each exit. The student's name is covered.](/work/university-erp/detail-gatepass-history.jpg)

### The frontend and the learning management system

The backend was only half of what people touch. In 2025 the web frontend was rebuilt as a second version in React and TypeScript, with a shared component library for data tables, notices, profile views and headings, so every module looks and behaves the same way. Students see their attendance, fees, notices and requests in one dashboard. Administrators get searchable, sortable, paginated tables built for thousands of records.

On top of that we built a learning management system. It started in July 2025 with requirements and wireframes, worked through with the university's academic team and an external design studio, and the student and faculty interfaces followed in August. Around it:

- **Recurring lectures.** Faculty schedule a lecture once and it repeats, with bulk actions and search.
- **A unified calendar.** Agenda and calendar views of lectures and events, with overlap detection so two events cannot quietly collide.
- **Attendance analytics.** A dashboard with filters by status, so faculty and program managers can see patterns, not just records.
- **Program manager tools.** A separate mode for program managers to move between their own view and the programs they run.
- **Fee portals.** An admin module for fee structures, payment processing, payment records and scholarships, and a student portal with payment history and live fee status. Fee collection was delivered in December 2025.

In November 2025 the codebase moved from its first architecture to a second, refactored version, to keep it maintainable as modules kept arriving.

### Real university rules the system had to encode

An ERP succeeds or fails on the rules nobody writes down until something breaks. A few that came out of working sessions with the university:

- **Document approval needs a way back.** Students had no option to re-upload a rejected document, and a rejection needed a clear message. Approval now ends in one confirmation email when everything is verified, and rejections are communicated with a path to fix them.
- **Student status changes access.** Dropped, suspended, rusticated and terminated students need different access. A suspension blocks email and ERP access for a set period, without deleting the student.
- **Default passwords are a risk.** New students could not all start with the same password, so onboarding was changed to issue credentials safely when students arrive on campus.
- **Not everything needs approval.** Requests that do not need sign-off became simple choices, so administrators only review what matters.

None of these is technically hard. All of them matter more to the university than any framework choice.

### Architecture

```mermaid
flowchart TB
  accTitle: University ERP system at a glance
  accDescr: Students, faculty, wardens, finance and administrators reach one ERP application through Route 53, CloudFront and a load balancer. The application runs on EC2 and stores data in PostgreSQL, MongoDB, Redis and S3. EventBridge runs scheduled Lambda jobs. The application connects to KYC and e-sign, DigiLocker, payment providers, campus cameras and the admissions CRM.
  U([Students, faculty,<br/>wardens, finance,<br/>administrators]) --> EDGE[Route 53, CloudFront,<br/>Application Load Balancer]
  EDGE --> APP[ERP application on EC2<br/>Node.js, Express, Prisma<br/>Academics, attendance<br/>Fees, hostel, gate pass<br/>Mess, KYC]
  APP --> PG[(PostgreSQL on RDS<br/>relational records)]
  APP --> MG[(MongoDB<br/>flexible documents)]
  APP --> RD[(Redis<br/>report cache)]
  APP --> S3[(S3<br/>documents)]
  EB[EventBridge schedules] --> L[Lambda jobs<br/>images, notifications<br/>reports, clean-up]
  APP <--> Outside
  subgraph Outside[Outside services]
    direction TB
    DG[KYC and e-sign] ~~~ DL[DigiLocker] ~~~ PGW[Payment providers] ~~~ KC[Campus cameras] ~~~ CRM[Admissions CRM]
  end
  classDef ours stroke:#0673f9,stroke-width:2px
  classDef ext stroke-dasharray:5 4
  class EDGE,APP,L ours
  class DG,DL,PGW,KC,CRM ext
```

**Two databases, chosen deliberately.** PostgreSQL holds the relational core: students, programs, courses, sections, attendance, fee structures, payments and gate passes, where consistency and joins matter. MongoDB holds records whose shape varies, where forcing a rigid schema would add friction.

**Documents never get a permanent public link.** Identity and academic documents live in S3. Instead of storing permanent URLs, a middleware layer replaces every S3 link in an API response with a [presigned URL](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-presigned-url.html "Explained on: AWS") that expires after a configurable time. A leaked link stops working on its own.

<figure data-pixel="expiring-link"><figcaption>Each document link expires after a set time, so a leaked link stops working on its own.</figcaption></figure>

**New students arrive automatically.** When a student is admitted, the admissions CRM sends a webhook and the ERP creates the student's account and profile. Nobody re-types admission data.

### How a fee payment flows

```mermaid
sequenceDiagram
  accTitle: Online fee payment
  accDescr: A student opens the fee portal and pays through a gateway. The ERP validates the payment update, checks for duplicates, records the payment and sends a receipt.
  participant S as Student
  participant R as ERP
  participant G as Payment gateway
  participant DB as Database
  S->>R: Opens fee portal
  R->>DB: Loads fee structure, fines, scholarship
  R-->>S: Shows amount due
  S->>G: Pays online
  G-->>R: Payment callback
  R->>R: Validates callback, checks for duplicates
  R->>DB: Records payment against transaction reference
  R-->>S: Receipt
  Note over R,DB: Offline payments are verified by finance staff.<br/>At 12:30 AM the late fee job re-evaluates anything still overdue.
```

### Security

- JWT authentication and role-based access per module.
- Passwords hashed with [bcrypt](https://en.wikipedia.org/wiki/Bcrypt "Explained on: Wikipedia").
- [Rate limiting](https://en.wikipedia.org/wiki/Rate_limiting "Explained on: Wikipedia"), input validation and [CORS](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS "Explained on: MDN") protection on the API.
- Presigned, expiring URLs for every document.
- Soft deletes and [audit logs](https://en.wikipedia.org/wiki/Audit_trail "Explained on: Wikipedia"), to help recover deleted records and trace sensitive changes.
- A sensitive-column audit and [data masking](https://en.wikipedia.org/wiki/Data_masking "Explained on: Wikipedia") for the test database, so engineers never work on real personal data.

The system passed a security audit with zero critical vulnerabilities.

### How it ships and stays up

```mermaid
flowchart LR
  accTitle: University ERP release process
  accDescr: GitHub Actions checks the code. A Docker image is built, stored in Amazon ECR and released to EC2. CloudWatch and Slack report problems.
  G[Git push] --> GA[GitHub Actions<br/>lint, tests, security scan]
  GA --> D[Docker build]
  D --> E[Amazon ECR]
  E --> B[Blue-green deploy<br/>on EC2]
  B --> M[CloudWatch alarms<br/>and Slack alerts]
```

Every change runs through GitHub Actions: linting, unit and integration tests with a 70% [coverage threshold](https://en.wikipedia.org/wiki/Code_coverage "Explained on: Wikipedia"), and dependency and security scanning. A Docker image is built, pushed to Amazon ECR and deployed with a [blue-green](https://martinfowler.com/bliki/BlueGreenDeployment.html "Explained on: Martin Fowler") strategy. The new version starts alongside the old one, is tested, and [receives traffic gradually](https://martinfowler.com/bliki/CanaryRelease.html "Explained on: Martin Fowler"), 10%, then 50%, then 100%. If error rates rise, traffic moves back. Infrastructure is defined with Terraform, and production and staging run on separate instances. Production deployments wait for a manual approval after staging [smoke tests](https://en.wikipedia.org/wiki/Smoke_testing_%28software%29 "Explained on: Wikipedia") pass, and any previous Docker image can be redeployed for a rollback.

<figure data-pixel="blue-green"><figcaption>Traffic moves to the new version in three steps: 10%, 50%, then 100%. If errors rise, it moves back.</figcaption></figure>

<details>
  <summary>For engineers: the AWS setup in detail</summary>

- **Compute:** Ubuntu EC2 instances behind an Application Load Balancer, with security groups restricted to what each service needs, auto-scaling for traffic spikes, health checks and Elastic IPs.
- **Database:** PostgreSQL on Amazon RDS with encryption at rest, automated daily backups kept for seven days, [Multi-AZ](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Concepts.MultiAZ.html "Explained on: AWS") for availability, [read replicas](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_ReadRepl.html "Explained on: AWS") for read-heavy work and tuned parameter groups. Prisma is the [ORM](https://en.wikipedia.org/wiki/Object%E2%80%93relational_mapping "Explained on: Wikipedia"), with raw SQL where a query needs it.
- **Storage:** separate S3 buckets for student documents, profile pictures, notice attachments, and backups and logs, each with server-side encryption, versioning, access logging and lifecycle rules. CloudFront serves assets over TLS.
- **Background work:** Lambda functions for image compression, email and SMS notifications, report generation and data clean-up, triggered on schedules through EventBridge.
- **Access:** IAM roles per service with [least privilege](https://en.wikipedia.org/wiki/Principle_of_least_privilege "Explained on: Wikipedia"), MFA for production access and separate deployment credentials for CI/CD.
- **DNS:** Route 53 with health checks and failover routing.
- **Containers:** multi-stage Docker builds on a slim Node.js base image to keep images small, and Docker Compose with PostgreSQL and Redis for local development.
- **Observability:** Winston structured logs for HTTP requests, database queries, authentication events, scheduled jobs and errors, shipped to CloudWatch Logs with retention policies and CloudWatch Insights. Dashboards cover latency, error rates by endpoint, database performance and resource use, with alarms on CPU above 80%, memory exhaustion, error spikes and database connection failures.
</details>

<details>
  <summary>For engineers: how the backend handles failure</summary>

**Webhooks with retries.** The provider's KYC flow is asynchronous: a verification starts, and the result arrives later as a webhook. Early on, out-of-order or repeated callbacks left verifications in inconsistent states. We added webhook validation, a status record for every verification request, and retries with exponential backoff, plus detailed logs so a stuck verification can be traced.

**Crash safety.** Unhandled exceptions are logged with context and trigger a graceful shutdown, and PM2 restarts the process. Unhandled promise rejections are logged rather than ignored.

**Alerts for failed jobs.** Every cron job logs its run to the database, raises a CloudWatch alarm on failure and posts success or failure to Slack. If a job fails, the team can see it the same night.

**Simplified illustration of the late fee rule.** This is not production code. It shows the shape of the logic.

```ts
// Runs nightly at 12:30 AM
for (const due of await fees.findOverdue(today)) {
  if (due.student.hasScholarshipExemption) continue;
  const rule = feeRules.forProgram(due.programId, due.semester);
  const penalty = rule.penaltyFor(daysLate(due.dueDate, today));
  await fees.applyLateFee(due.id, penalty, { reason: "nightly-late-fee" });
  await audit.log("LATE_FEE_APPLIED", { feeId: due.id, penalty });
}
```

To make a job like this safe to rerun, give each charge a unique key. The worked example below explains how.

The rules live in the database, not in code, so finance can change a penalty without a deployment.
</details>

<figure data-pixel="divider-university-erp"></figure>

## What went wrong, and how we fixed it

| Problem | What we changed | Result |
| --- | --- | --- |
| 25+ modules started depending on each other in tangled ways | Clear service boundaries, shared utilities and consistent API contracts between modules | Modules could change without breaking each other |
| KYC callbacks arrived late, twice or out of order | Webhook validation, a status record per request, retries with exponential backoff | Verifications reach a consistent final state |
| Permanent document links were a security risk | Middleware that swaps S3 links for expiring presigned URLs | Leaked links expire on their own |
| Students were sometimes marked absent wrongly <span data-incident="improved"></span> | A grace period before the 6 PM job, manual override, audit log and dispute notifications | Fewer wrong marks, and every correction is traceable |
| Late fee rules had tiers and exceptions | Fee rules moved into configuration, with a [rule engine](https://en.wikipedia.org/wiki/Business_rules_engine "Explained on: Wikipedia") and scholarship handling | Finance changes rules without engineering |
| Heavy reports took 3 to 5 seconds | Indexes on frequently queried columns, optimised joins and Redis caching | Report queries under 500ms |
| Deployments caused short outages | Blue-green deployment with health checks and instant rollback | Zero downtime across the last 50+ deployments |
| AWS costs were higher than they needed to be <span data-incident="improved"></span> | S3 lifecycle policies, right-sized RDS, auto-scaling and CloudFront caching | Monthly AWS cost down by about 45% |
| Scheduled jobs could fail without anyone noticing | Per-job logging, CloudWatch alarms and Slack notifications | Failures are visible the same night |

<figure data-pixel="job-alarm"><figcaption>A failed job raises an alarm the same night.</figcaption></figure>

## How we worked

The engineering practice mattered as much as the architecture, because the system kept growing while people used it.

- **Requirements first.** Major modules started from a written product requirement document: student management, attendance, fee management, gate pass and exit management, and mess management. Each covered user stories, acceptance criteria, data models and API contracts.
- **Design reviews before code.** Six formal reviews covered the overall architecture, API design, security, database design, third-party integrations and the scheduled jobs.
- **A disciplined Git workflow.** Separate branches for production, staging, integration, features, bug fixes and hotfixes. Commit messages follow a conventional format. The main branch is protected: every change needs at least one review approval and passing CI checks.
- **Shared standards.** ESLint and Prettier with pre-commit hooks, consistent naming, and one structure for every module.
- **A weekly rhythm with the university.** A fixed weekly sync with the university's program managers and the NewtonSchool Studio leads, plus focused sessions with hostel, academic and finance teams as each module was designed.

## Timeline

| When | Milestone |
| --- | --- |
| 2024 to 2025 <span data-timeline="start"></span> | Backend built module by module over about a year: core, academics, attendance, fees, gate pass, mess, KYC and documents |
| May 2025 | Payment gateway integration planned. Admissions CRM webhook delivered. Hostel room allocation algorithm built |
| June 2025 | Frontend rebuild and the student fee dashboard begin |
| July 2025 | Upcoming-fee module completed. LMS requirements, architecture and wireframes |
| August 2025 | LMS student and faculty interfaces. Attendance analytics, recurring lectures and calendar |
| November 2025 | Codebase refactored from the first to the second architecture. Fee module enhanced |
| December 2025 <span data-timeline="launch"></span> | Admin and student fee portals merged. Fee collection delivered |

## Worked example: a repeated payment update

Here's a simple example. A student owes ₹10,000 and pays once. The payment provider sends the same update twice.

| Step | Without protection | With protection |
| --- | --- | --- |
| First update | Record ₹10,000 | Save the payment reference and record ₹10,000 together |
| Same update again | Record another ₹10,000 | The database rejects the repeated reference, so nothing is added |
| Recorded total | **₹20,000, which is wrong** | **₹10,000** |

Checking for a duplicate before saving isn't enough, because two updates can pass that check at the same time. Use a unique rule in the database. Save the reference and payment in one [transaction](https://www.postgresql.org/docs/current/tutorial-transactions.html "Explained on: PostgreSQL"), so both are saved or neither is. Verify each update, and check its amount, currency and status too.

### What would you do?

A nightly job adds late fees, but stops halfway through. How can you run it again without charging anyone twice?

<details>
  <summary>Show the answer</summary>

Suppose the rule allows one late fee per day. Give each charge a unique key made from the fee, charge date and rule. Use the date the charge is for, not the date the job is rerun. In one database transaction, add the charge and its audit record, and skip any charge whose key already exists.

Keep the same key if the rule's settings change, so a rerun can't add a second charge. If the amount was wrong, record a separate correction. Test repeated runs, two runs at once and a failure between the two saves. Send an alert if the job doesn't report success on time, so you also catch a job that never starts.
</details>

## Results

- **80%** less manual administrative work, mainly from automated attendance, late fees and check-in tracking.
- **99.8%** uptime in production over a six-month period.
- **Under 200ms** API response time at the [95th percentile](https://en.wikipedia.org/wiki/Percentile "Explained on: Wikipedia").
- **100+** REST API endpoints, all documented in Swagger.
- **Deployment time cut from 2 hours to 15 minutes**, with zero downtime across the last 50+ deployments.
- **AWS cost down about 45%** through right-sizing, lifecycle policies and caching.
- **Report queries brought under 500ms** from 3 to 5 seconds.
- **More than 5,000 students** supported, with over 50,000 API requests a day.
- **Fee collection delivered** in December 2025.

## Handover and documentation

<span data-status="handed-over"></span> The university received more than the code. The handover included Swagger documentation for every endpoint, an architecture document, a database design document with entity relationships and indexing strategy, DevOps guides, deployment runbooks for emergencies and rollbacks, and knowledge-transfer sessions. Business intelligence and reporting run on Metabase, so administrators can answer their own questions without new code.

## Reusable review checklist

- [ ] Are module boundaries enforced, not just shown in a diagram?
- [ ] Can the same payment update be received twice without changing the total twice?
- [ ] Can each job be safely rerun after stopping halfway?
- [ ] Will you get an alert if a job never starts?
- [ ] Does each result include its starting point, dates and method?

## Lessons for engineering teams

- **Start with a modular monolith when the team is small.** You keep the option to split later, and you avoid paying for distributed systems before you need them.
- **Automate the rhythm, not just the screen.** The biggest savings came from jobs that run on their own, not from faster forms.
- **Assume every integration will misbehave.** Status tracking, [idempotent](https://developer.mozilla.org/en-US/docs/Glossary/Idempotent "Explained on: MDN") handling and retries are cheaper than investigating a wrong record later.
- **Make silent failures loud.** A scheduled job without an alarm is a future incident.
- **Put business rules in configuration.** When finance can change a rule without a deployment, the system keeps up with the university.

<details>
  <summary>Glossary for non-engineers</summary>

- **ERP:** enterprise resource planning, one system that runs an organisation's core operations.
- **Modular monolith:** one application divided into separate modules, deployed as a single unit.
- **Microservices:** many small applications that each do one job and talk over the network.
- **API endpoint:** a specific address that other software calls to read or change data.
- **Webhook:** a message one system sends another when something happens, for example "payment received".
- **KYC:** know your customer, verifying that a person is who they say they are.
- **Presigned URL:** a temporary link to a private file that stops working after a set time.
- **Blue-green deployment:** running the new version beside the old one and moving traffic over, to reduce downtime during releases.
- **95th percentile (p95):** 95 out of 100 requests are at least this fast.
</details>

## Stack

Node.js, Express, Prisma, PostgreSQL, MongoDB, Redis, React, TypeScript, AWS (EC2, Application Load Balancer, RDS, S3, Lambda, EventBridge, CloudFront, Route 53, CloudWatch, IAM, ECR), Docker, GitHub Actions, Terraform, PM2, Winston, Jest, ESLint, Prettier, Snyk, Swagger, Metabase, DigiLocker.

## Further reading

These sources explain the ideas behind this project.

### Start here

New to these topics? Start with these three sources from the lists below:

1. **Decide when to split an application:** [Monolith First](https://martinfowler.com/bliki/MonolithFirst.html)
2. **Run scheduled jobs reliably:** [Distributed Periodic Scheduling with Cron](https://sre.google/sre-book/distributed-periodic-scheduling/)
3. **Retry requests safely:** [Designing robust and predictable APIs with idempotency](https://stripe.com/blog/idempotency)

### Modular design

- **[Monolith First](https://martinfowler.com/bliki/MonolithFirst.html)** (Martin Fowler): the case for starting with one application, then splitting it up once its boundaries are clear.
- **[Under Deconstruction: The State of Shopify's Monolith](https://shopify.engineering/shopify-monolith)** (Shopify Engineering): progress on a large modular monolith, and what the team would do differently.
- **[Enforcing Modularity in Rails Apps with Packwerk](https://shopify.engineering/enforcing-modularity-rails-apps-packwerk)** (Maple Ong, Shopify, 2020): how automated checks can keep boundaries clear between parts of one application.

### Scheduled jobs and failures

- **[Distributed Periodic Scheduling with Cron](https://sre.google/sre-book/distributed-periodic-scheduling/)** (Google SRE book): why running a job twice can be worse than missing one, and why each job needs monitoring. The right choice depends on the job.
- **[Executing Cron Scripts Reliably At Scale](https://slack.engineering/executing-cron-scripts-reliably-at-scale/)** (Claire Adams, Slack, 2023): how Slack records each run, checks whether a job is already running, and makes errors easier to see.
- **[Warning: Using 'uncaughtException' correctly](https://nodejs.org/api/process.html#warning-using-uncaughtexception-correctly)** (Node.js documentation): why an application shouldn't carry on as normal after an unexpected error, and should be restarted by a separate process.

### Payments and outside services

- **[Designing robust and predictable APIs with idempotency](https://stripe.com/blog/idempotency)** (Brandur Leach, Stripe, 2017): how to retry a failed request without repeating its effects.
- **[Receive Stripe events in your webhook endpoint](https://docs.stripe.com/webhooks)** (Stripe documentation): why payment updates can arrive more than once or out of order, and why to check their signatures.

### Security and records

- **[Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)** (OWASP): how to store passwords securely.
- **[Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)** (OWASP): which security events to record, and which details to keep out of logs, such as passwords and access tokens.
- **[Download and upload objects with presigned URLs](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-presigned-url.html)** (Amazon S3 User Guide): how these links work and expire. Anyone who has a valid link can use it until it expires, so short expiry times matter.

### Releases and database speed

- **[Blue Green Deployment](https://martinfowler.com/bliki/BlueGreenDeployment.html)** (Martin Fowler): running two versions side by side and switching all traffic at once. This project also moved traffic in steps, closer to a [canary release](https://martinfowler.com/bliki/CanaryRelease.html).
- **[Deployments and environments](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments)** (GitHub documentation): how to require approval before a release. Availability depends on the GitHub plan and whether the repository is public.
- **[Indexes](https://www.postgresql.org/docs/current/indexes-intro.html)** (PostgreSQL documentation): how indexes can make reading data faster, but add work each time data changes.

## Related case studies

- [Zuvees](/work/zuvees/): reserving limited stock across several sales channels
- [System Design Simulator](/work/system-design-simulator/): finding background failures that user results can hide
