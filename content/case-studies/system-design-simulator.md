---
name: System Design Simulator
industry: Education · Engineering learning tools
problem: System design was taught on whiteboards, where every diagram looks plausible and every number is a guess. Students could draw an architecture but could not see where it would queue, saturate or fail.
build: A deterministic discrete-event simulator that runs traffic and failures through any design in the browser, verified against queueing theory, with one engine shared by the canvas, a command-line tool, automated grading and an authoring studio for instructors.
tags:
  - TypeScript
  - React
  - Discrete-event simulation
  - Web Workers
  - Zod
  - Playwright
result: A simulator compared directly with four queueing models, with 2,408 passing tests and one engine behind teaching, grading and automation
updated: "2026-12-01"
image: /work/system-design-simulator/cover.jpg
imageAlt: System Design Simulator running a fan-out lab, with an event producer sending traffic through a broker to three workers and a passing result showing 221 requests per second served, 0% errors and a 3 ms p95 latency
metrics:
  - value: 2,408 tests
    label: passing across 308 test files
  - value: 4 models
    label: from queueing theory compared directly with simulated results
  - value: 12× real time
    label: 120 simulated seconds of a 14-component system in 10.2 s
order: 5
---

<aside class="callout">
  <strong>At a glance</strong>
  <p><b>Purpose:</b> teaching system design. <b>What we built:</b> the System Design Simulator, a browser-based canvas and discrete-event simulation engine, plus Question Studio for instructors, automated grading and a command-line tool. <b>Team:</b> student engineers under a NewtonSchool Studio technical owner, 13 contributors and 900+ commits since December 2025. <b>Scale:</b> about 154,000 lines of TypeScript, 82 component templates and 275+ documentation files. <b>Principle:</b> no number without a why. Every result must be reproducible, explainable and consistent with theory.</p>
</aside>

## Two-minute engineering summary

- **Problem:** students couldn't see where a system design would slow down or fail.
- **Solution:** a simulator that runs a design in the browser. The canvas, command line and grader all use the same engine.
- **Main decision:** graded runs use a fixed seed, so the same design, workload, seed and engine version give the same result.
- **Most useful finding:** email rejected 4,437 events, while every user request that finished had succeeded. Email had no performance target, so the report showed no missed targets.

**You'll learn** how to make a simulation repeatable, find a hidden queue problem, choose capacity and check what a number really means.

**Before you start:** it helps to know basic client-server design. You don't need to know queueing theory. New terms link to short explanations.

## Summary

Every distributed system design is a prediction. Where will queues form? Which component saturates first? How does one slow dependency turn into tail latency? What happens when a node fails? On a whiteboard, none of these can be observed. The diagram looks the same at 40% load and at 95%.

The goal was to let students see the answers rather than be told them. We built a simulator where a student draws an architecture, sets the traffic and presses Run. A [discrete-event engine](https://en.wikipedia.org/wiki/Discrete-event_simulation "Explained on: Wikipedia") sends thousands of requests through the design and reports [latency percentiles](https://en.wikipedia.org/wiki/Percentile "Explained on: Wikipedia"), throughput, utilisation, errors, cost, [single points of failure](https://en.wikipedia.org/wiki/Single_point_of_failure "Explained on: Wikipedia") and the first component to break.

A simulator is only useful if its numbers can be trusted, so most of the engineering went into proving them. The engine is deterministic from a seed, checks itself on every run, and is compared with [closed-form results](https://en.wikipedia.org/wiki/Closed-form_expression "Explained on: Wikipedia") from [queueing theory](https://en.wikipedia.org/wiki/Queueing_theory "Explained on: Wikipedia"). The same engine runs the canvas, the command line and the grader, so a student, an instructor and a script always see the same answer.

## The people it serves

**Students** build a design, run it, read the bottlenecks and iterate until they meet the targets for latency, throughput and error rate.

**Instructors** define a scenario, its constraints and its grading rules, preview what a student will see, and export a versioned question package for an external assignment system.

**Automation and CI** validate, lint, cost, compare and grade designs from the command line, with machine-readable output.

## The problem, in plain language

Students are told that "adding a cache protects the database", but they never see the arrival rate at the database fall. They are told that "a [retry storm](https://learn.microsoft.com/en-us/azure/architecture/antipatterns/retry-storm/ "Explained on: Microsoft Learn") can take down a healthy dependency", but they have nowhere safe to cause one. Real experiments are expensive, risky and impossible to repeat. Whiteboard reasoning is cheap but cannot be checked.

The existing options each miss part of the problem:

| Approach | Strength | Why it was not enough |
| --- | --- | --- |
| Whiteboards and diagram tools | Fast and familiar | Not executable. Every number is a guess |
| Load-testing tools | Measure real systems | Need a built, deployed system. Costly and not repeatable at will |
| General simulation libraries | Flexible | Need programming. No component library, canvas or grading |
| Cloud research simulators | Validated for data-centre scheduling | Built for virtual machine scheduling, not interactive service design |
| [Chaos engineering](https://en.wikipedia.org/wiki/Chaos_engineering "Explained on: Wikipedia") platforms | Real fault injection | Run on live infrastructure. Unsuitable for learning |

What was missing was a design you could execute: visual enough for a student, repeatable enough to grade, and accurate enough to trust.

## Why this is hard

| Difficulty | What it means in practice |
| --- | --- |
| Real systems are random | Arrivals, service times and failures vary. A tool that gives a different answer every run cannot grade anyone fairly |
| Behaviour compounds | Retries multiply across layers. A failed cache sends its full load to the database. The important failures come from interactions |
| Averages hide the tail | A system can look healthy on average while one component is saturated and its 99th percentile is measured in seconds |
| A plausible model can still be wrong | If the engine is wrong about queueing or recovery, students learn something false with confidence |
| Too much detail hides the lesson | A component can have dozens of settings. A beginner who sees all of them learns nothing |
| It has to run in a browser | Students use ordinary laptops, inside another product, with no server doing the work |

## Key decisions

Each decision covers the problem, our choice and when a different approach fits.

### Decision 1: determinism is the product <span data-marker="repeat"></span>

The engine uses an integer microsecond clock to avoid [floating-point drift](https://en.wikipedia.org/wiki/Round-off_error "Explained on: Wikipedia"), a [min-heap](https://en.wikipedia.org/wiki/Heap_%28data_structure%29 "Explained on: Wikipedia") event scheduler with an explicit tie-breaking order, and a [seeded random number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator "Explained on: Wikipedia") with independent streams for each purpose. The same design and seed always give the same result. Because two designs can be run on [exactly the same random inputs](https://en.wikipedia.org/wiki/Variance_reduction#Common_Random_Numbers_%28CRN%29 "Explained on: Wikipedia"), a comparison shows the effect of the design and not sampling noise.

**Problem:** random results could change a student's grade.

| Option | What would happen |
| --- | --- |
| Use a new seed for each graded run | Luck could decide whether the same design passes. The app can still change the seed for ungraded practice |
| Let the student choose the seed | A student could try seeds until one passes |
| Let the question set the seed (chosen) | Everyone is graded under the same conditions, and anyone can repeat the run with the same engine version |

**A different approach fits when:** you need the likely range of results, such as for capacity planning. Run many seeds and report that range.

**Result:** two full runs with the same seed produced byte-for-byte identical JSON files of about 207 MB each.

### Decision 2: one engine everywhere <span data-marker="nodes"></span>

The canvas, a [Web Worker](https://developer.mozilla.org/en-US/docs/Web/API/Web_Workers_API "Explained on: MDN"), the command-line tool, the grader and Question Studio all use the same TypeScript engine and the same `TopologyJSON` design format. There is no second implementation for the browser. A result a student sees is exactly what the grader computes, and an instructor can grade a batch of submissions from the command line with the code students ran.

**Problem:** separate versions could give a student and the grader different results. The team had already seen the engine and validator apply the same default values separately, and worried they could stop matching.

**A different approach fits when:** a run is too large for a browser, or you can't trust results from a student's computer. In that case, run the engine on a server.

<figure data-pixel="one-engine"><figcaption>One engine powers the canvas, the command line, the grader and Question Studio.</figcaption></figure>

### Decision 3: principles written down before features <span data-marker="rules"></span>

Early in the project, the team wrote down the rules every feature, specification and review would be checked against. The final set has 35 named principles in six groups.

| Group | Concern | Example principles |
| --- | --- | --- |
| Truth of the model | What the engine may pretend | Nodes must be true. Failure is injected, never ambient. Model it honestly or do not model it |
| Truth of the numbers | Whether results can be trusted | No number without a why. Determinism is the product. Conservation always balances |
| Structure of the presentation | How results are organised | The verdict comes first. Show the flow, not just totals |
| Teaching | How people learn | Compare, don't just run. Two minutes to meaning |
| Engineering discipline | How work ships | Every behaviour ships with its demonstration. Errors are never console-only |
| Visualisation | What motion means | Every pixel of motion encodes a simulated quantity |

**Problem:** as features were added, the team needed the same way to decide whether each one gave users a true picture.

**A different approach fits when:** you're building a short-lived prototype. A few clear rules may be enough until the design settles.

A separate decision sheet of 56 recommendations, covering tolerances, distributions, network latency conventions and workload models, was reviewed and accepted, and each one was implemented or documented.

### Decision 4: a model, honestly labelled <span data-marker="label"></span>

Each component is a general queue with configurable workers, capacity and service-time distribution, extended with behaviour for caching, [circuit breaking](https://en.wikipedia.org/wiki/Circuit_breaker_design_pattern "Explained on: Wikipedia"), [autoscaling](https://en.wikipedia.org/wiki/Autoscaling "Explained on: Wikipedia"), [replication](https://en.wikipedia.org/wiki/Replication_%28computing%29 "Explained on: Wikipedia"), [sharding](https://en.wikipedia.org/wiki/Shard_%28database_architecture%29 "Explained on: Wikipedia") and messaging. It does not run application code. Failure rates, packet loss and jitter default to zero. When a setting has no effect, the interface says so: a run warning tells a student that a database's processing time is ignored because data stores take their timing from a storage profile.

**Problem:** every component queues work, but a cache and a load balancer must also behave differently.

| Option | What would happen |
| --- | --- |
| Create a separate engine for each component | Ruled out by the project's principles |
| Create a separate version of the queue for each component | Ruled out by the same principle |
| Add behaviours to one shared queue (chosen) | Queueing stays the same, while caching, routing and other behaviours are added where needed |

**A different approach fits when:** you need to predict how particular software or hardware will perform. Test the real system instead.

### Decision 5: grading that rewards the right idea <span data-marker="check"></span>

Grading combines structural rules, placement rules, metric thresholds under scenarios, rubric checks, chaos experiments and written justifications, deterministically by default. Every question ships with a reference design that must pass every check and a plausible but wrong "gamed" design that must fail the intended one. That pair proves a question rewards the idea it is teaching, not just any design that happens to pass.

**Problem:** different questions need different checks, but grading should still be consistent.

| Option | What would happen |
| --- | --- |
| Use the same checks for every question | Rejected. Fixing a design, improving it and recovering from failure need different evidence |
| Build a separate grader for every question | Rejected. Questions would become inconsistent, and checks would be hard to reuse |
| Use one framework, with checks chosen for each question | Recommended. Each question gets the right checks, and grading stays consistent |

**A different approach fits when:** you want to encourage open-ended ideas. Use a discussion or human review instead of automatic pass or fail grading.

<figure data-pixel="gamed-design"><figcaption>The reference design puts the right component on the request path and passes. The gamed design includes it but never connects it, so it fails. This is a simplified example.</figcaption></figure>

<figure data-pixel="divider-system-design-simulator"></figure>

## The system

### Architecture

```mermaid
flowchart TB
  accTitle: System Design Simulator at a glance
  accDescr: Learners use the simulator canvas and instructors use Question Studio, both in the browser. A design is saved in workspace state, serialised and validated, then a Web Worker runs the discrete-event engine and returns metrics, events, traces and verdicts. The command line and grader run the same engine package in Node.js. A question compiler creates the question and grading contracts used by both.
  LR([Learners]) --> UI
  IN([Instructors]) --> QS
  subgraph Browser[In the browser · static web app]
    UI[Simulator canvas<br/>React Flow, ELK layout]
    QS[Question Studio]
    ST[Workspace state<br/>Zustand]
    VAL[Serialise and validate<br/>Zod and semantic rules]
    ENG[Discrete-event engine<br/>in a Web Worker]
  end
  UI --> ST
  QS --> ST
  ST --> VAL
  VAL --> ENG
  ENG -- metrics, events, traces, verdicts --> UI
  QC[Question compiler] --> CON[(Question and<br/>grading contracts)]
  CON --> UI
  CON --> CLI[Command line and grader<br/>Node.js, same engine package]
  classDef ours stroke:#0673f9,stroke-width:2px
  classDef ext stroke-dasharray:5 4
  class UI,QS,ENG,CLI,QC ours
```

The simulation runs in a Web Worker with a typed protocol, so the canvas stays responsive while millions of events are processed. The engine, catalogue, validation, analysis and grading code form one platform-independent package of about 76,000 lines that both the web app and the command line import.

### What the engine models

- 82 component templates across compute, networking, storage, messaging, security, infrastructure, data and AI, reliability, configuration and observability.
- Traffic that is constant, [Poisson](https://en.wikipedia.org/wiki/Poisson_point_process "Explained on: Wikipedia"), spiky, daily, bursty, sawtooth, replayed from a trace, or a fixed population of users who wait for each response.
- Network latency and bandwidth, retries, timeouts, circuit breakers, rate limits, [bulkheads](https://learn.microsoft.com/en-us/azure/architecture/patterns/bulkhead "Explained on: Microsoft Learn") and [load shedding](https://builder.aws.com/content/3Eun1EEyX6p2e3VYNyRLSJzLuMV/using-load-shedding-to-avoid-overload "Explained on: AWS").
- Failure injection across fault domains, with recovery, caching, replication, consistency, sharding and message delivery.
- Latency percentiles and decomposition, throughput, utilisation, [service-level objectives](https://en.wikipedia.org/wiki/Service-level_objective "Explained on: Wikipedia") and [error budgets](https://sre.google/sre-book/embracing-risk/ "Explained on: Google SRE"), cost, anti-patterns, single points of failure and a replayable event log.

### Checks on every run

The engine reports three checks on every simulation:

| Check | What it looks at | How it works |
| --- | --- | --- |
| [Little's Law](https://en.wikipedia.org/wiki/Little%27s_law "Explained on: Wikipedia") | Whether the average number of requests in a component matches its arrival rate multiplied by the time each request spends there | Passes if they're within 10% of each other, or differ by no more than 0.05 |
| Conservation | Whether work is building up in a component | Flags components where 5% or more of arrivals seem unfinished |
| Warm-up | Whether the warm-up lasted at least 10 times the slowest component's p99 | Compares the two and recommends a longer warm-up when needed |

This is a simplified version of the Little's Law check:

```ts
// Simplified for learning
function littlesLawCheck(averageInSystem: number, arrivalsPerSecond: number, averageSeconds: number) {
  const expected = arrivalsPerSecond * averageSeconds; // L = λW
  const difference = Math.abs(averageInSystem - expected);
  const relativeError = difference / Math.max(expected, 0.001);
  return relativeError <= 0.1 || difference <= 0.05;
}
```

### What a student sees

Take the question "Scale a read-hot product API". The target is a 99th percentile read latency under 120 ms at 20,000 requests per second, with six checks.

On the first attempt, a student connects a client, a load balancer, an API server and a database, and presses Run & Evaluate. Five of six checks pass. The sixth fails with a reason: there is no cache between the service and the database. On the second attempt, the student adds a distributed cache on the read path and all six pass. The same design always receives the same verdict.

### What an instructor sees

Question Studio takes an instructor from lesson intent to an exported package: frame the question, write the brief, set the starting design, add scenarios and faults, define grading, preview it at Classroom, Guided or Architect depth, and export. A shorter classroom path goes from a lesson straight to a preview and an export, and a hosted mode lets an external platform supply the prompt and receive attempts and results.

## Proof: what the simulator found

### A healthy-looking system with a hidden failure

We ran a sample design of a 14-component order-processing platform, the kind of system students are asked to reason about: an API gateway, authentication, a load balancer, two order services, inventory, a Redis cache, a 90/10 stable and [canary](https://martinfowler.com/bliki/CanaryRelease.html "Explained on: Martin Fowler") payment split, PostgreSQL, an event bus and three asynchronous consumers. It ran for 120 simulated seconds with a 10 second warm-up. Traffic alternated between 400 requests a second for 15 seconds and 100 a second for 40 seconds.

| User path | Result |
| --- | --- |
| User requests that finished | 23,968, all successful |
| Throughput after warm-up | 181.5 requests per second |
| Latency p50 / p95 / p99 | 77.3 / 118.3 / 142.3 ms |

We measured the user path separately, leaving out the event bus and three background services. The full design processed **1,150,911 events**, including background work, about **12 times faster than real time**.

Every user request that finished was successful, and the services users relied on weren't busy. But one background service was failing:

| Component | Utilisation | p99 latency | Rejected |
| --- | --- | --- | --- |
| Authentication | 3.7% | 31.9 ms | 0 |
| Order service (A) | 6.6% | 30.1 ms | 0 |
| Payment (stable) | 20.8% | 77.3 ms | 0 |
| Warehouse fulfilment | 30.5% | 65.3 ms | 0 |
| **Email notification** | **71.5%** | **4.82 s** | **4,437** |

The warehouse and email results come from the full design. The others come from the version without background services. Utilisation covers the full two minutes, including the warm-up.

**The report still showed no missed targets.** Seven of the 14 components had service-level objectives, but email wasn't one of them. With no target to miss, its failures weren't reported that way.

The design checker also found single points of failure at the load balancer, Redis cache, event bus and database. It suggested adding another copy of each. The warm-up check recommended a longer warm-up of about 48 seconds, instead of 10.

<figure data-pixel="hidden-failure"></figure>

### Worked example: follow the email queue

Email has 10 workers and room for 1,000 events, **including those being processed**. Processing one takes about 45.6 ms on average.

**1. Find how much work it can handle.** Ten workers can process about `10 ÷ 0.0456 = 219` events a second. Traffic averages 200 a second, so email looks big enough.

**2. Look at the busiest period.** During a burst, 400 events arrive each second, which is 181 more than email can handle. At that rate, its space fills in about `1,000 ÷ 181 = 5.5 seconds`.

**3. Compare that with the simulation.**

| Time | Events in email | What's happening |
| --- | --- | --- |
| 0 s | 0 | The first burst begins |
| 2 s | 356 | Events arrive faster than email can process them |
| 4 s | 721 | The queue keeps growing |
| 6 s | 999 | Email is almost full, and new events are about to be rejected |
| 15 s | 1,000 | The burst ends with email full |
| 22 s | 193 | With less traffic, the queue is clearing |
| 60 s | 929 | Five seconds into the next burst, email is almost full again |
| 120 s | 1,000 | The run ends during the third burst, with email full |

**4. Explain the delay.** Clearing 1,000 events takes about `1,000 ÷ 219 = 4.6 seconds`, close to the measured p99 of **4.82 seconds**.

**5. Account for every event.** Of the **23,969** that arrived, 18,518 finished, 4,437 were rejected, 14 timed out and **1,000 were still in email when the run ended**. The simulator measured those last 1,000 separately, so every event is accounted for.

**Why average utilisation misses the problem:** 71.5% includes quiet periods. During the bursts, every worker is busy and the queue fills.

### Test a fix

We changed only the number of email workers. Every other setting and the seed stayed the same.

| Email workers | Rejected | Timed out | p99 latency | Most events in email | Left at the end |
| --- | --- | --- | --- | --- | --- |
| 10 (original) | 4,437 | 14 | 4.82 s | 1,000 | 1,000 |
| 15 | 267 | 0 | 3.16 s | 1,000 | 681 |
| 18 | 0 | 0 | 553 ms | 216 | 56 |
| 19 | 0 | 0 | 226 ms | 50 | 25 |
| 20 | 0 | 0 | 214 ms | 39 | 21 |
| 25 | 0 | 0 | 212 ms | 26 | 18 |

In this run, email needed 18 workers to stop rejecting events. It still built up a longer queue and was much slower than with 19. **No rejected events doesn't always mean a service is keeping up.** When sizing a real system, also test more seeds, longer runs, failures and cost.

A larger queue could prevent some rejections, but events would wait longer. Storing events safely could stop them being lost, but **email still needs enough capacity to process them**.

### What would you do?

Email now gets bursts of **600 events a second**. Each takes 45.6 ms on average. How many workers does it need to keep up with the average load, and what would you check next?

<details>
  <summary>Show the answer</summary>

Multiply arrivals by the average time each event takes: `600 × 0.0456 = 27.4`. Email needs **at least 28 workers** to keep up with the average load. That leaves little spare capacity, so it may not be enough in practice.

Next, simulate several seeds and realistic traffic. Check rejections, p99 latency, queue length and what's left at the end. Then test failures, recovery and cost. Choose extra capacity based on those results. 28 is the calculated minimum.
</details>

### Reproducible to the request

| Seed | User requests that finished | Background events that failed |
| --- | --- | --- |
| order-platform-2025 | 23,968 | 4,451 |
| 7 | 23,967 | 4,110 |
| 99 | 23,969 | 4,133 |

User requests come from the version without background services, and background failures come from the full design. Two full runs with the same seed produced byte-for-byte identical files. Across the three seeds, user requests differed by no more than two, but background failures varied by about 8%. Overload results can vary more than total traffic, so test several seeds before drawing a conclusion.

<figure data-pixel="same-seed"><figcaption>The same design and seed give the same result every time. The chart shape is illustrative.</figcaption></figure>

## How we tested it

We compared the example's results with separate measurements and tests.

### Setup

| Setting | Value |
| --- | --- |
| Design | 14-component order-processing platform |
| Traffic | 400 requests a second for 15 seconds, then 100 a second for 40 seconds, repeated |
| Length | 120 simulated seconds, including a 10-second warm-up |
| Main seed | `order-platform-2025` |
| Other seeds | `7` and `99` |
| Software and computer | Node.js 22.23.2 on macOS |

### What we checked

| Question | How we checked | Result |
| --- | --- | --- |
| Does the same run give the same result? | Ran the full design twice with the main seed | Both output files were identical, byte for byte. Each run processed 1,150,911 events |
| How many user requests finished? | Ran the design again without the event bus and three background services | 23,968 finished, at 181.5 a second. We ran the other two seeds the same way |
| Is every email event accounted for? | Added the finished, rejected, timed-out and remaining events. The simulator measures remaining events separately | The total matched all 23,969 arrivals |
| Would more email workers help? | Changed only the number of workers, and kept the same seed | 18 workers stopped rejections, but 19 kept the queue much shorter |
| Do the automated tests pass? | Ran all the unit and integration tests | 2,408 passed |
| Does the simulator match queueing theory? | Compared simulated results with four queueing models | All the comparison tests passed within their set limits |

## How it was delivered

### A pod with a written plan

The work followed a ten-phase plan, from the design format and core primitives through the engine, networking, failures, resilience patterns, metrics and tracing, chaos scenarios, interface integration and advanced features. Student engineers built it under a Studio technical owner who owned the architecture, the engine's correctness and release acceptance. Pull requests were small and scoped, and continuous integration ran linting, type checks, the unit suite, consistency checks and the production build before anything merged. Merges to the main branch deploy automatically.

### Documentation as part of the product

The project carries more than 275 documentation files: a theory curriculum, specifications, decision records, plans, guides and a catalogue of components. A 29-chapter reference tags every statement by its evidence, whether a primary source, a secondary source, a convention, a derivation or something verified in the code.

### Testing against theory, not just against itself

Testing was layered, because the product's value is the credibility of its numbers.

| Type of check | What it does |
| --- | --- |
| Unit and integration tests | Check how the engine and app should behave. 2,408 passed, across 308 files |
| Simulator compared with theory | Compares simulated results with four queueing models: M/M/1, M/M/2, M/M/2/4 and M/D/1 |
| Formula checks | 24 tests compare reference formulas with worked examples |
| Browser tests | Cover 29 chapters, including most of the theory comparisons |

The theory comparisons include [M/M/1](https://en.wikipedia.org/wiki/M/M/1_queue "Explained on: Wikipedia") at 90% load, M/M/2 with [Erlang C](https://en.wikipedia.org/wiki/M/M/c_queue "Explained on: Wikipedia"), and a queue with limited space. One test runs M/M/2 **30 times** and checks that the theoretical wait falls within the 95% confidence interval. Another compares an [M/D/1 queue](https://en.wikipedia.org/wiki/M/D/1_queue "Explained on: Wikipedia") at 80% load with its expected 20 ms wait. These tests allow some random variation.

The separate formula checks include retry amplification of [243× across five layers](https://builder.aws.com/content/3EumjoZascWd1oZiEgL8ORlv3qE/timeouts-retries-and-backoff-with-jitter), [quorum](https://en.wikipedia.org/wiki/Quorum_%28distributed_computing%29 "Explained on: Wikipedia") availability, [scatter-gather](https://www.enterpriseintegrationpatterns.com/patterns/messaging/BroadcastAggregate.html "Explained on: Enterprise Integration Patterns") latency and error budgets.

<figure data-pixel="hockey-stick"><figcaption>The M/M/1 “hockey stick”: the wait grows slowly at first, then climbs steeply as load nears 100%.</figcaption></figure>

<figure data-pixel="divider-system-design-simulator"></figure>

## What went wrong, and how we fixed it

Several of the 35 principles exist because of a specific bug.

<figure data-pixel="broken-cache"><figcaption>Each block is 664 requests. The cache received 2,656 (four blocks), but the database still received 5,312 (eight blocks).</figcaption></figure>

**"Nodes must be true."** A Redis cache received 2,656 requests while the database behind it received 5,312. The cache absorbed nothing, because every node was running the same generic queue. This led to behaviour modules layered on top of the queue, so a cache behaves like a cache.

**"Failure is injected, never ambient."** A fresh six-node design reported 0.5% errors that nobody had asked for, from default settings. Error rates, packet loss and jitter now default to zero.

**"Behaviour keys off type, never name."** Routing logic once checked whether a component's name contained "lb". The regression test now renames every component and requires a byte-identical result.

**The engine was too kind.** A realism audit found a crashed cache coming back with its old contents, retries at different layers not multiplying, percentiles above one second capped at one second, and a latency penalty charged again at every later component. Each was fixed, traced to a reference source, covered by a unit test and a browser flow, and explained in release notes telling instructors which saved results would change.

**A health check that cried wolf.** An exploratory probe found the Little's Law check counting rejected requests, so a full component rejecting correctly was reported as a violation. The bug was pinned with a failing test, fixed, and the test kept.

## Reusable review checklist

Before you publish a performance result, check:

- [ ] What does each number count? Could the same request be counted more than once?
- [ ] Do the totals match separate measurements?
- [ ] Does every important background service have a performance target?
- [ ] Have you checked the busiest period, as well as the average?
- [ ] Did you record the version, input, seed, command and computer used?
- [ ] Did you test more than one seed and allow enough warm-up time?
- [ ] Do the tests check the system as well as the formulas?

## Results

| Item | Status |
| --- | --- |
| Visual simulator | Labs and sample systems covering caching, replication, sharding, queues, multi-region latency and failure |
| Testing | 2,408 passing tests, with simulated results compared directly with four queueing models |
| Grading | Structural, placement, metric, rubric, chaos and written-justification checks, deterministic by default, with reference and gamed designs per question |
| Question Studio | Full and classroom authoring paths, with versioned export for an external assignment system |
| Command line | Run, validate, lint, cost, compare, an interactive shell, and single or batch grading, with JSON output |
| Performance | About 115,000 events per second, around 12 times faster than real time |

## What comes next

<span data-status="proposed"></span> The proposed next stage takes a design from simulation to deployment and back: a cloud-neutral description of the architecture, export to [infrastructure-as-code](https://en.wikipedia.org/wiki/Infrastructure_as_code "Explained on: Wikipedia") such as Terraform for AWS, deployment with a plan-and-confirm step, and live metrics shown on the same canvas so the prediction can be compared with reality.

## Lessons for engineering teams

**Make randomness reproducible before you make it realistic.** Fairness, debugging and comparison all depend on the same input giving the same output.

**Write principles down early, and add one for every class of bug.** A named rule turns a one-off fix into a standard every later change is reviewed against.

**Check what a number counts, not just whether you can repeat it.** A number can stay the same every time and still count the same request twice.

**Give background work a target too.** If a service has no target, its problems won't show up as missed targets.

**Test a model against theory, not just against itself.** Regression tests confirm the system still does what it did. Only known results confirm that what it did was right.

**Look past the user-facing path.** The most important finding in the order platform was in a background consumer that no user-facing metric would show.

**Tell users what the model ignores.** A setting that silently does nothing teaches the wrong lesson.

## Stack

| Layer | Technology |
| --- | --- |
| Web application | React 19, TypeScript 5.9, Vite 7 |
| Canvas | React Flow with ELK automatic layout |
| State | Zustand |
| Validation | Zod plus semantic validators |
| Simulation | In-house discrete-event engine running in a Web Worker |
| Command line | Node.js, sharing the engine package |
| Testing | 2,408 passing tests, with simulated results compared directly with four queueing models |
| Delivery | GitHub Actions, static hosting deployed on merge |

## Further reading

These sources explain the ideas behind this project.

### Start here

New to these topics? Start with these three sources from the lists below:

1. **Find hidden queue problems:** [Avoiding insurmountable queue backlogs](https://builder.aws.com/content/3EuRcgkTP1MI0c7zM8W6HL3WIqA/avoiding-insurmountable-queue-backlogs)
2. **Run fair simulations:** [Design and Analysis of Simulation Experiments](https://www.informs-sim.org/wsc23papers/124.pdf) (PDF)
3. **Repeat failures:** [Deterministic Simulation Testing](https://martinfowler.com/articles/deterministic-simulation-testing.html)

### Repeatable simulation

- **[Deterministic Simulation Testing](https://martinfowler.com/articles/deterministic-simulation-testing.html)** (Unmesh Joshi, 2026): using one thread, a simulated clock and a random seed to repeat the same failures. It tests real software, while this simulator teaches with models of systems.
- **[Simulation and Testing](https://apple.github.io/foundationdb/testing.html)** (FoundationDB): how a database team uses repeatable simulations to test network, machine and data centre failures.
- **[SimPy](https://simpy.readthedocs.io/en/latest/)** (official documentation): a Python library for discrete-event simulation. It's an example of the general-purpose tools this project compares itself with.
- **[Design and Analysis of Simulation Experiments Using Three Simple Statistical Formulas](https://www.informs-sim.org/wsc23papers/124.pdf)** (Averill M. Law, 2023 (PDF)): why simulations are run several times, and how to choose a warm-up period.

### Queues, overload and retries

- **[Avoiding insurmountable queue backlogs](https://builder.aws.com/content/3EuRcgkTP1MI0c7zM8W6HL3WIqA/avoiding-insurmountable-queue-backlogs)** (AWS, 2019): why background queues need their own measures, such as how long messages have been waiting. It's closely related to the hidden email failure in this study.
- **[Handling Overload](https://sre.google/sre-book/handling-overload/)** (Google SRE book): how services can limit, prioritise or simplify work when they're overloaded.
- **[Addressing Cascading Failures](https://sre.google/sre-book/addressing-cascading-failures/)** (Google SRE book): how overload spreads between services, and why retrying at several layers makes it worse.
- **[Timeouts, retries, and backoff with jitter](https://builder.aws.com/content/3EumjoZascWd1oZiEgL8ORlv3qE/timeouts-retries-and-backoff-with-jitter)** (AWS): how retries can overload a system, including an example where three retries at each of five layers increase database load 243 times.
- **[Little's Law as Viewed on Its 50th Anniversary](https://ideas.repec.org/a/inm/oropre/v59y2011i3p536-549.html)** (John D. C. Little, 2011): the history and uses of the formula behind one of the simulator's checks. The link opens the paper's catalogue entry.

### Monitoring and controlled failures

- **[The Tail at Scale](https://research.google/pubs/the-tail-at-scale/)** (Jeffrey Dean and Luiz André Barroso, 2013): why slow responses are hard to avoid in large services, and ways to reduce their impact. The link opens the summary.
- **[Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/)** (Google SRE book): how averages can hide slow responses, and why to monitor response time, traffic, errors and how full a service is.
- **[Principles of Chaos Engineering](https://principlesofchaos.org/)** (community guide): how to test real systems with controlled failures. The simulator lets students explore failures without risking a live system.

## Related case studies

- [University ERP](/work/university-erp/): making background job failures easy to spot
- [Zuvees](/work/zuvees/): reserving limited stock across several sales channels
