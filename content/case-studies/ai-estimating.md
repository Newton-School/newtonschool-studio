---
name: AI Estimating App
industry: AI for field services
partner: A field services software company
problem: Painting contractors lost hours measuring sites and pricing quotes by hand, and every estimator priced the same job differently. AI could help, but only if contractors could trust and correct it.
build: Estimation screens, a constrained photo-detection pipeline with confidence scores and overrides, photo detection with Roboflow on AWS, AI cost controls, a tiered pricing quote builder, and a quote-anchored AWS architecture.
tags:
  - React Native
  - Expo
  - Roboflow
  - AWS
  - DynamoDB
result: AI estimates contractors can check, correct and stand behind
image: /work/ai-estimating/cover-phone.jpg
imageFit: contain
imageAlt: Contractor app scoping a job room by room, with a running total of labour, materials and the price the customer pays.
metrics:
  - value: 5 types
    label: of exterior object detected per photo, each with a confidence level
  - value: 3 tiers
    label: of pricing multipliers, replacing a static rate table
  - value: 1 app
    label: for iOS and Android from one codebase
order: 3
updated: "2026-12-01"
---

<aside class="callout">
  <strong>At a glance</strong>
  <p><b>Client:</b> a field services software company building an estimating app for painting contractors. <b>Engagement:</b> from July 2025, joining a product already in user testing. <b>Team:</b> two NewtonSchool Studio technical owners and a pod of engineers across AI, mobile and product, working with the client's project lead, design lead and an external AI architect. <b>What we did:</b> estimation screens, photo-detection accuracy and cost work, model training with Roboflow, a proposal for 3D measurement, a quote builder with tiered pricing and PDF proposals, mobile builds, and the AWS architecture. <b>Platform:</b> AWS, with Roboflow for photo detection. <b>Principle:</b> the AI suggests, the contractor decides.</p>
</aside>

## Two-minute engineering summary

- **Problem:** measuring jobs by hand took hours, and two estimators could price the same job differently.
- **Solution:** AI suggests what's in each photo, and the contractor reviews it before it becomes part of a quote.
- **Main decision:** the earlier Gemini prompt looked for only five types of exterior object, with strict definitions.
- **Most useful lesson:** finding an object, measuring it and pricing it are different problems. Test each one.

**You'll learn** how to add human review to an AI tool, estimate image costs, understand how measurements affect prices and plan a fair accuracy test.

**Before you start:** it helps to know the basics of APIs and what an AI model does. You don't need machine learning experience. New terms link to short explanations.

## Summary

A painting quote looks simple: measure the walls, count the windows and doors, multiply by a rate. In practice, a contractor spends hours on site with a tape measure, then more hours in a spreadsheet, and two estimators looking at the same house will often arrive at different prices.

The app sets out to turn photos of a job into a measured, priced quote. The client had already built the first version and proved the photo analysis could be fast. When our pod joined in July 2025, the challenge was different: make the AI accurate enough on real houses, cheap enough to run on every job, and trustworthy enough that a contractor would put their name on the price it produces.

This document covers how we approached that. It explains the business problem, the decision to keep contractors in control of every AI result, how the detection and pricing work, how we controlled AI cost, model training with Roboflow, the 3D measurement proposal, and the quote-anchored AWS architecture.

## The problem, in plain language

Contractors in painting and similar trades share the same problems:

- **Estimating is slow and manual.** Measuring every surface by hand takes hours per job.
- **Pricing is inconsistent.** Different estimators price the same job differently, and the business cannot tell which price is right.
- **Scopes are unclear.** It is easy to miss a surface, and hard to show a customer exactly what a price includes.
- **Data is scattered.** Measurements, photos, prices and proposals live in different places, so nothing can be learned across jobs.

Existing tools tend to fail in one of two ways. Some focus on a single trade. Others lean too heavily on AI and try to replace the estimator, which contractors do not trust with a number they have to honour.

The client's answer is a product in two tiers:

| Tier | What it is | Role of AI |
| --- | --- | --- |
| Manual quoting | A quoting engine a contractor can use entirely by hand | None required. It always works |
| AI-assisted quoting | AI measurement and pricing suggestions on top of the core | Suggests. The contractor reviews, corrects and decides |

Every quote is meant to become a structured, versioned record. Over time, anonymised data from many quotes, such as pricing patterns, production rates and regional benchmarks, can make the suggestions better for everyone.

## Why this is hard

**A wrong number costs real money.** A quote is a commercial commitment. If the AI misses a wall, the contractor either loses margin or loses the job. If a sent quote changes later, the customer has reason to dispute it.

**Real photos are messy.** Houses vary by region, material, paint pattern and camera angle. A model that works on one style of exterior can fail on another.

**AI cost grows with every photo.** A job can include up to 10 photos. Sending each at full resolution to a large model makes every quote expensive.

**Pricing is not a lookup table.** Contractors price with labour rates, margins, discounts, rounding, surface types and preparation work. A simple rate per square foot cannot represent that.

**The product was already in users' hands.** Changes had to respect the client's brand standards and could not disrupt ongoing user testing.

## Where we started

When the pod joined in July 2025, the app already had:

- A mobile app of about 4,000 lines of code, being tested by end users.
- Photo analysis on Google's Vertex AI. The client's team had already fine-tuned it from about 35 minutes per job to 6 to 7 seconds.
- Strict brand standards for colours, logo and design elements, and a rule that no existing code changes without approval during testing.

The brief for the pod was to build the estimation experience, improve detection on real jobs, control AI cost, and move pricing and quoting forward, while two NewtonSchool Studio technical owners trained the engineers to work to the client's standards.

## Key decisions

### Decision 1: the AI suggests, the contractor decides <span data-marker="person"></span>

Every AI result carries a confidence level, and the contractor can accept it, change its dimensions or add items the AI did not see. The app shows a running total of labour, materials and the customer price as they work, so the contractor sees the effect of every change. This is AI-assisted estimation, not automated estimation.

**A different approach fits when:** tests show that mistakes are rare and cheap to fix. Even then, keep a way to review and correct results.

### Decision 2: constrain the model instead of asking it to see everything <span data-marker="filter"></span>

An open-ended request like "find everything paintable in this photo" produces confident mistakes. We narrowed detection for exteriors to five object types, siding, windows, doors, foundation and railings, with strict definitions of what counts and what does not. In the version described here, the prompt told the model to prefer missing an object over inventing one. A [false positive](https://en.wikipedia.org/wiki/False_positives_and_false_negatives "Explained on: Wikipedia") inflates a quote. A contractor can add a missed object during review.

<figure data-pixel="miss-or-false-positive"><figcaption>Left: the AI misses a window, and the contractor adds it. Right: it detects something on an empty wall, which would inflate the quote.</figcaption></figure>

**A different approach fits when:** finding unexpected objects matters more than consistent results, or missed objects cost more than false ones.

### Decision 3: spend tokens deliberately <span data-marker="coins"></span>

Image size can affect model cost. We planned ways to keep it down (see "Controlling AI cost" below).

**A different approach fits when:** small details affect the price. Choose the lowest-cost setting that still passes your accuracy tests.

### Decision 4: make the quote the source of truth <span data-marker="lock"></span>

Everything, photos, AI insights, prices and proposals, hangs off a quote and a specific version of it. Sending a quote locks that version. Any change after that creates a new version. That gives every quote a clear history.

**A different approach fits when:** you only need the latest draft, and don't need a history of what was sent.

<figure data-pixel="divider-ai-estimating"></figure>

## The product

### The contractor's workflow

```mermaid
flowchart LR
  accTitle: Contractor estimate workflow
  accDescr: The contractor adds job details and photos, then reviews the AI results. The app prices the work and builds a quote. Sending the quote locks that version.
  A[New estimate<br/>address and customer] --> B[Add rooms or<br/>exterior elevations]
  B --> C[Capture photos<br/>custom camera]
  C --> D[AI measurement<br/>objects, sizes, confidence]
  D --> E[Contractor review<br/>accept, edit, add items]
  E --> F[Pricing<br/>rates, margin, discount, rounding]
  F --> G[Quote builder<br/>PDF proposal]
  G --> H[Send<br/>version locked]
```

1. **Create the job.** Start a new estimate from an address and customer details.
2. **Capture.** Add rooms or exterior elevations as you walk the site and photograph them with the in-app camera. Rooms can be added as you go.
3. **AI measurement.** Photos are analysed for the allowed object types, with sizes and a confidence level for each.
4. **Review.** Accept, adjust or override each measurement, and add service items the AI could not see.
5. **Price.** The pricing engine applies labour rates, margins, discounts and rounding.
6. **Propose.** The quote builder produces a PDF proposal.
7. **Send.** The sent version is locked. The customer can view it and accept or decline.

<figure data-pixel="scan-review-lock"></figure>

The estimation screens follow the client's interior and exterior estimating forms, which capture surface type, dimensions, material type, paint quantity, preparation requirements, labour factors and price ranges.

![App design showing a room-by-room estimate with wall, ceiling, baseboard, door and window measurements, and the new estimate screen that starts a scan.](/work/ai-estimating/detail-app-design.jpg)

### Pricing that matches how contractors think

The first pricing logic looked up a fixed rate per item. Real pricing does not work that way, so it was replaced with a three-tier multiplier model: a base rate adjusted by tiers of multipliers for factors like surface, preparation and complexity. Labour rate, margin, discount and rounding sit on top. Industry benchmarking and upselling of additional service items followed in the quote builder.

<figure data-pixel="pricing-tiers"><figcaption>A base rate, adjusted by three tiers of multipliers, feeds into the quote.</figcaption></figure>

### Mobile

One React Native codebase serves iOS and Android, built and distributed through Expo and App Store Connect, with a custom camera for site photos.

## How the detection works

**We used Roboflow for photo detection, as part of the app's AWS setup.** A hybrid setup was also tested in March 2026. It combined Roboflow with [Amazon Nova Pro](https://docs.aws.amazon.com/nova/latest/userguide/what-is-nova.html "Explained on: AWS"), an AI model from AWS that works with images and text.

Detection first ran on Google's Vertex AI with Gemini. The contractor has stayed in control throughout: the AI makes suggestions, and the contractor approves them. The notes below explain how we designed the earlier Gemini prompt.

<details>
  <summary>For engineers: designing the earlier Gemini detection prompt</summary>

The earlier exterior detection ran on Gemini through Vertex AI with a structured prompt. Its design principles are worth learning from, independent of the model.

**1. A closed list of object types.** Only siding, window, door, foundation and railing may be returned, and synonyms are mapped to those exact names. "Clapboard", "lap siding" and "fiber-cement" are all siding.

**2. Definitions with visual cues, inclusions and exclusions.** Each type has a definition, the visual cues to look for, what to include and what to exclude. Siding covers wall cladding above the foundation and excludes trim, soffits and gutters. A window needs a visible frame and glass, and reflections do not count.

**3. Sanity rules on geometry.** A foundation sits at the base of the wall, usually in the lower half of the image and usually 5 to 35% of the wall height. Siding must not overlap the roof or extend over windows. When siding sits above a foundation band, they are two objects, not one.

**4. A mandatory check for the most-missed object.** Foundations were easy to miss, so the prompt requires the model to check the base of every wall and report any foundation material it sees.

**5. Conservative measurement.** Dimensions are estimated only when edges are clear, corrected for the camera's zoom level, and sanity-checked against typical sizes, such as an exterior door at 6.5 to 8 feet.

**6. Machine-readable output only.** The model returns JSON and nothing else. Simplified, each object looks like this:

```json
{
  "type": "window",
  "confidence": "high",
  "bounding_box": { "x": 42, "y": 30, "width": 12, "height": 18 },
  "estimated_width_feet": 3,
  "estimated_height_feet": 5
}
```

Confidence has three levels: high when the object is fully visible, medium with minor occlusion, low when partly visible or uncertain. The app shows that level to the contractor, so attention goes where the AI is least sure.
</details>

## Controlling AI cost

We planned this cost strategy for the earlier Gemini version. Under Google's current [token rules](https://aistudio.google.com/docs/tokens "Explained on: Google"), an image counts as 258 tokens if both sides are 384 pixels or less. Larger images are split into 768-pixel tiles, at 258 tokens each. Rules vary by model. Here are some examples:

| Image resolution | Estimated image tokens | Compared with 384px |
| --- | --- | --- |
| 384 × 384 | 258 | 1× |
| 768 × 768 | 258 (1 tile) | 1× |
| 1536 × 1536 | 1,032 (4 tiles) | 4× |

For 10 photos, 1536-pixel images would use 10,320 image tokens, compared with 2,580 at 768 pixels. Going down to 384 pixels wouldn't save any more under this rule, and could hide details. The cost strategy had five parts:

1. **Right tool for the job.** Use a managed model where it earns its cost, and consider smaller or open-source models for simpler steps.
2. **Minimise the payload.** Resize every image to the smallest size the task needs, compress it, and prefer JPEG or WebP over PNG when transparency is not needed.
3. **Structured, constrained prompts.** Short imperative instructions, exact fields and JSON-only output keep responses small and predictable.
4. **Exit early.** Handle most requests at the cheapest tier, and treat escalation to a more expensive step as the exception. Cache repeated context where the platform supports it.
5. **Measure everything.** Track cost per quote, so any change in prompts or images shows up in the numbers.

## Training with Roboflow

We prepared a separate dataset for interiors in [Roboflow](https://roboflow.com). It covers seven surfaces and features that painters price:

wall, ceiling, baseboard, crown moulding, door, window and railing.

| Dataset detail | Version 2, exported February 2026 |
| --- | --- |
| Source photos | 58 |
| Training images after [augmentation](https://docs.roboflow.com/datasets/image-augmentation "Explained on: Roboflow") | 174, three versions of each photo |
| Labels across the 174 images | 887, including repeats in the augmented versions |
| Image size | 432 × 432, with black edges added to keep each photo's proportions |
| Augmentations | Rotation, brightness, exposure, blur and noise |

We also prepared a YOLOv8 workflow to convert the labels, train and check a model locally, and upload its weights to Roboflow. Boxes work well for finding doors and windows. Outlines, known as [segmentation masks](https://en.wikipedia.org/wiki/Image_segmentation "Explained on: Wikipedia"), suit sloping ceilings and walls behind furniture.

**How to test a model like this fairly.** Augmentation creates several versions of the same photo. If those versions end up in both the training and test sets, the model is tested on photos it has already seen, and its score looks better than it should. [Roboflow's guidance](https://roboflow.com/blog/train-test-split) is to augment only the training set. A fair test should:

1. Split the source photos first, keeping all photos of the same room or house together. Then augment only the training set.
2. Hold back homes, lighting and camera angles the model has never seen, and use them only for the final test.
3. Report results for each surface.
4. Compare the areas and quote totals with a contractor's own measurements, not only the boxes with the labels.

**Check each surface, not just the total.** If one wall measures too large and another too small, the errors can cancel out. A good test sets the photo rules first, shows the result for each surface, and checks window and door counts separately.

## Proposed: turning photos into a 3D mesh

A detector finds **what** is in a photo. A 3D model can help work out **how big** it is, but only if its scale is right.

<span data-status="proposed"></span> We also proposed turning several photos of a space into a [3D mesh](https://en.wikipedia.org/wiki/Polygon_mesh "Explained on: Wikipedia"), a surface made of small connected shapes. A contractor could then check walls, ceilings and openings together, instead of one photo at a time.

The idea is related to spatial mapping research for smart glasses, but the systems involved do different jobs. Meta's [Project Aria](https://www.projectaria.com/glasses/) glasses are research devices. Their software uses cameras and motion sensors to build a [semi-dense point cloud](https://facebookresearch.github.io/projectaria_tools/docs/data_formats/mps/slam/mps_pointcloud), a set of 3D points. [SceneScript](https://arxiv.org/abs/2403.13064), a research model, can turn those points into walls, doors, windows and object boxes. Neither source describes that step as turning ordinary phone photos directly into a mesh.

**A mesh can look right but still be the wrong size.** Photos alone often don't show real-world scale. [One reconstruction paper](https://arxiv.org/abs/2310.05504) says common photo-based methods often produce results that "lack crucial scale information". For painters, small errors matter: if every length is 5% too long, the area is about 10% too large. Plain walls are difficult too. [COLMAP's capture guide](https://colmap.github.io/tutorial.html), for a widely used photo-reconstruction tool, says to avoid images with no texture, such as a white wall.

We then compared the main options for a trial:

| Approach | What it produces | What to check for estimating |
| --- | --- | --- |
| [Photogrammetry](https://en.wikipedia.org/wiki/Photogrammetry "Explained on: Wikipedia"), such as [COLMAP](https://colmap.github.io/) | Camera positions, 3D points and, with more processing, a mesh | Needs overlapping photos taken from different positions. Use a known measurement to set the scale, and check the results on plain walls |
| [MapAnything](https://github.com/facebookresearch/map-anything), a model that estimates 3D shape from photos | 3D points, depth, camera positions and an estimated real-world scale | Check the scale against a tape measure. Versions have different licences, including an Apache 2.0 option |
| [SAM 3D Objects](https://ai.meta.com/blog/sam-3d/), which rebuilds selected objects from one photo | A textured 3D model of each object | Meta's announcement doesn't claim real-world measurements. It rebuilds one object at a time, so it isn't a whole-room measuring tool |
| [Apple RoomPlan](https://developer.apple.com/augmented-reality/roomplan/) | A room plan with dimensions, using the camera and [LiDAR](https://en.wikipedia.org/wiki/Lidar "Explained on: Wikipedia") scanner on iPhone and iPad | It's a room-scanning tool, so exteriors need another method. Apple's [published precision and recall](https://machinelearning.apple.com/research/roomplan) show how well it finds features, not how accurate its measurements are |

Consumer smart glasses could make capture hands-free, but that needs its own trial. [Meta's developer FAQ](https://developers.meta.com/wearables/faq/) lists camera and motion data, and doesn't mention depth or ready-made 3D models. The images would still need a separate 3D process.

A trial could combine both approaches: 3D reconstruction for size, and trained detection to separate paintable surfaces from doors and windows.

```mermaid
flowchart LR
  accTitle: Proposed 3D measurement process
  accDescr: Overlapping photos and a known length are used to build a 3D model. Its scale is checked with a second known length. Surfaces and openings are added, areas are calculated and the contractor reviews them.
  A[Overlapping photos<br/>and one known length] --> B[3D reconstruction]
  B --> C[Set the scale and check it<br/>with a second known length]
  A --> D[Find surfaces<br/>and openings]
  C --> E[Combine surfaces<br/>with the 3D model]
  D --> E
  E --> F[Calculate areas<br/>minus openings]
  F --> G[Contractor review]
  G --> H[Quote version]
```

This diagram shows how a trial could work. Like every AI result in the app, the measurements would be suggestions for the contractor to approve or correct. If the second length didn't match, the app should ask for more photos or a manual measurement, rather than price a doubtful number.

Before using this in quotes, we'd compare it with tape or laser measurements on real jobs. That comparison should cover length, area and quote errors, failed captures, processing time, cost per quote and how often contractors correct the results. The test jobs should include plain walls, mirrors and windows, furnished rooms, sloped ceilings and exteriors. We'd also check data privacy, and the licence for each model version, its code and its training tools. For example, [YOLOv8](https://docs.ultralytics.com/models/yolov8/) is offered under AGPL-3.0 or a commercial Enterprise licence.

<figure data-pixel="divider-ai-estimating"></figure>

## The AWS platform: a quote-anchored architecture

**By March 2026, the app had moved from Google Cloud to AWS, with all its functions kept.** For example, app notifications go from [EventBridge](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-what-is.html "Explained on: AWS") to SQS, then to a Lambda function and into DynamoDB.

```mermaid
flowchart TB
  accTitle: AI Estimating system as built
  accDescr: A painting contractor takes site photos in the mobile app, built with React Native and Expo. Roboflow detects objects and returns sizes and a confidence level for each. The contractor reviews every result, the app prices the work with tiered multipliers, and the quote builder produces a PDF proposal. Sending it locks that quote version for the customer. The app's backend runs on AWS, where notifications pass from EventBridge to SQS, Lambda and DynamoDB.
  C([Painting contractor]) --> CAM[Mobile app camera<br/>React Native and Expo]
  CAM -- site photos --> DET[Photo detection<br/>Roboflow model]
  DET -- objects, sizes, confidence --> REV[Review in the app<br/>accept, adjust, add items]
  REV --> PR[Pricing<br/>three-tier multipliers]
  PR --> QB[Quote builder<br/>PDF proposal]
  QB -- send, version locked --> CU([Customer<br/>accepts or declines])
  QB <-- app data and notifications --> AWS
  subgraph AWS[App backend on AWS]
    direction LR
    EB[EventBridge] --> Q[SQS] --> LA[Lambda] --> DDB[(DynamoDB)]
  end
  classDef ours stroke:#0673f9,stroke-width:2px
  classDef ext stroke-dasharray:5 4
  class CAM,REV,PR,QB ours
  class DET ext
```

<span data-status="designed"></span> The rest of this section covers the **quote-anchored architecture and migration plan** we designed in December 2025.

<figure data-pixel="quote-blueprint"><figcaption><strong>The December 2025 design.</strong> Everything connects to one version of a quote.</figcaption></figure>

```mermaid
flowchart TB
  accTitle: December 2025 quote platform design
  accDescr: The mobile app uses API Gateway and a quote API. Quote versions, files, events, AI results, PDFs and analytics use separate AWS services.
  App[Mobile app] --> GW[API Gateway<br/>Cognito auth]
  GW --> L[Quote API<br/>Lambda]
  L --> QS[(QuoteState<br/>immutable versions)]
  L --> EB[EventBridge<br/>domain events]
  L --> S3[(S3<br/>photos, AI outputs, PDFs)]
  EB --> SF[Step Functions<br/>workflows]
  EB --> Q[SQS work queues<br/>with dead-letter queues]
  Q --> P[Image preprocessing]
  P --> AI[Inference<br/>Roboflow or SageMaker]
  AI --> QI[(QuoteInsights<br/>AI results per version)]
  SF --> PDF[Proposal PDF]
  EB --> LAKE[S3 event lake<br/>Athena analytics]
```

**Core ideas in the design.**

- **QuoteId** identifies a quote for its whole life.
- **QuoteVersion** is an increasing number. Each version is an immutable snapshot.
- **EventId** makes every event unique, so processing it twice does no harm.
- **Tier 1** is the authoritative manual quote. **Tier 2** AI insights are always attached to a specific version and never overwrite it.

**Data.** Quote snapshots are stored in DynamoDB, keyed by quote and version, so the latest version is one query and any past version is one lookup. A separate table records every event for audit and replay, and another stores AI insights per version and model version. Indexes support a contractor's list of quotes and filtering by status. Operational data such as users, customers, jobs, rooms and room images stays relational. Photos, AI outputs and proposals are stored in S3 under each quote's version.

**Events and workflows.** Every change emits a [domain event](https://en.wikipedia.org/wiki/Event-driven_architecture "Explained on: Wikipedia"): quote created, quote updated, photo attached, AI insight generated, quote sent, quote accepted or rejected, proposal generated. A photo upload queues preprocessing and inference. Results are saved against that version and announce themselves with an event. Sending a quote locks the version, generates the PDF and records both events.

**Reliability.** Delivery is [at least once](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/standard-queues-at-least-once-delivery.html "Explained on: AWS"), so every consumer is [idempotent](https://developer.mozilla.org/en-US/docs/Glossary/Idempotent "Explained on: MDN") and keyed by event ID. Failures go to [dead-letter queues](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html "Explained on: AWS") after three attempts and raise alarms. Insights for any version can be recomputed by replaying its events.

**Performance targets.** [p95](https://en.wikipedia.org/wiki/Percentile "Explained on: Wikipedia") quote read within 300ms, p95 update including the event within 800ms, and p95 photo upload start within 300ms, while handling 10 to 50 concurrent photo uploads per contractor session.

**Security.** KMS encryption for DynamoDB and S3, TLS everywhere, [least-privilege](https://en.wikipedia.org/wiki/Principle_of_least_privilege "Explained on: Wikipedia") IAM separated by environment, [presigned URLs](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-presigned-url.html "Explained on: AWS") for uploads and downloads, secrets in Secrets Manager, a [web application firewall](https://en.wikipedia.org/wiki/Web_application_firewall "Explained on: Wikipedia") with per-contractor rate limits, and personal data minimised in analytics.

**Original migration plan.** Run AWS in parallel for a subset of projects, then make AWS primary for new quotes while existing quotes stay readable on Google Cloud, then retire the old endpoints once stable.

| Weeks | Milestone | Exit criteria |
| --- | --- | --- |
| 1 | Foundation: accounts, IAM, network, CI/CD, budgets, logging | Secure landing zone ready |
| 2 to 3 | Quote core: DynamoDB, APIs, S3 artifacts, versioning | Versions created, updated and read reliably |
| 4 to 5 | Events and orchestration | Deterministic workflows with retries |
| 6 to 7 | Vision pipeline | Insights tied to quote versions |
| 8 to 9 | Analytics and cutover | AWS primary for new quotes |
| 10 to 12 | Stabilise and decommission | Old endpoints off, metrics stable |

## Timeline

| When | Milestone |
| --- | --- |
| July 2025 <span data-timeline="start"></span> | Pod joins. Codebase, brand standards and estimating forms reviewed. Team trained for client presentations |
| September 2025 | AI cost strategy: resolution, compression, structured prompts, early exit |
| October 2025 | Detection prompt rebuilt around five object types. New pricing logic received and quote builder development starts |
| December 2025 <span data-timeline="plan"></span> | Quote-anchored architecture and AWS migration plan drafted. Two more engineers join the pod |
| February 2026 | Version 2 of the interior dataset exported from Roboflow, and a YOLOv8 workflow prepared |
| March 2026 | Move to AWS completed. Roboflow and Amazon Nova Pro tested together |
| April 2026 | Integration guide documents the AWS notification flow |

## Worked example: a small measurement error

Here's a simple example. A wall is 20 feet wide and 9 feet high. Suppose both measurements are 10% too large, and the example price is $2 per square foot.

| | Correct | 10% too large on both sides |
| --- | --- | --- |
| Width × height | 20 × 9 feet | 22 × 9.9 feet |
| Area | 180 sq ft | 217.8 sq ft |
| Price at $2 per sq ft | $360 | **$435.60** |

**Being 10% too high on both sides makes the area and price 21% too high**, because `1.1 × 1.1 = 1.21`. That's why it helps to check object detection, measurements and price separately.

### What would you do?

You have 100 photos from 20 homes. You make three changed copies of each photo, then split all 400 images at random. The model scores well. Can you trust the result?

<details>
  <summary>Show the answer</summary>

**No.** The original and its copies could appear in both the training and test sets. Even without copies, photos of the same home can make the test too easy.

Split by home first. As an example, use 14 homes for training, 3 for choosing settings and 3 for the final test. Make changed copies only for training. Report missed and false objects for each type, plus measurement and quote errors. Three homes is a very small final test, so collect more homes before relying on the score. Don't use the final test homes to tune the model.
</details>

## Results

- **Estimation screens built** from the client's interior and exterior estimating forms.
- **Exterior detection constrained to five object types**, each with a bounding box, size estimate and confidence level, and a mandatory check for the most-missed object.
- **Photo detection built with Roboflow on AWS.**
- **Interior dataset prepared in Roboflow**, covering seven surfaces and features.
- **3D measurement from photos proposed**, with research into how to test it. <span data-status="proposed"></span>
- **AI cost strategy** covering resizing, compression, constrained prompts and early exits.
- **Pricing moved from a static rate table to a three-tier multiplier model**, with a quote builder and PDF proposals.
- **One app for iOS and Android**, built with Expo and a custom camera.
- **App moved from Google Cloud to AWS** by March 2026.
- **Quote-anchored architecture designed** around quote versions that can't be changed, with a 12-week migration plan. <span data-status="designed"></span>

## Reusable review checklist

- [ ] Does the token estimate follow the rules for the model you use?
- [ ] Are photos of the same home kept in one data set?
- [ ] Are changed copies used only for training?
- [ ] Are missed objects and false objects reported separately?
- [ ] Are measurements and prices tested, as well as object detection?
- [ ] Have you measured how often reviewers catch mistakes?
- [ ] Is it clear which features are designed or proposed?

## Lessons for engineering teams

- **Design for the [human in the loop](https://en.wikipedia.org/wiki/Human-in-the-loop "Explained on: Wikipedia") from day one.** Confidence levels and overrides are what make an AI number usable in a commercial document.
- **Constrain the model.** A closed list of objects with strict definitions beats an open request every time.
- **Decide which mistakes cost more, then test for both.** A false positive can make a quote too high, and a missed object can make it too low. Measure how often reviewers catch each one.
- **Check how your model counts tokens before resizing images.** Smaller images don't always cost less, and can lose important details.
- **Split the data before augmenting it.** Keep all photos of the same room or house together, so the test uses places the model hasn't seen.
- **Check measurements, not just how a model looks.** Compare 3D results with known lengths before using them in a price.
- **Version the thing customers see.** If a document carries a price, make every version immutable and traceable.

<details>
  <summary>Glossary for non-engineers</summary>

- **Computer vision:** software that identifies objects in images.
- **Bounding box:** the rectangle drawn around an object the AI has found.
- **Segmentation mask:** an outline of an object's exact shape, rather than a box around it.
- **Augmentation:** making changed copies of training images, for example by rotating them, to give a model more variety.
- **Point cloud:** a set of points that shows the shape of a space in 3D.
- **Mesh:** a 3D surface made of small connected shapes, usually triangles.
- **Photogrammetry:** building a 3D model from overlapping photos.
- **LiDAR:** a sensor that measures distance with light.
- **Confidence level:** how sure the AI is about a result.
- **Token:** the unit AI models use to measure input and output, and the unit they are billed by.
- **Prompt:** the instructions given to an AI model.
- **Immutable version:** a saved copy that can never be changed. Edits create a new version instead.
- **Event-driven architecture:** a design where each change announces itself, and other parts of the system react to it.
- **Idempotent:** safe to run twice, with the same result as running once.
- **Dead-letter queue:** where failed jobs go so they can be inspected instead of being lost.
</details>

## Stack

| Layer | Technology |
| --- | --- |
| App | React Native, Expo, App Store Connect |
| Photo detection and cloud | Roboflow, AWS |
| AI testing and app notifications | Amazon Nova Pro, EventBridge, SQS, Lambda, DynamoDB |
| Earlier version | Google Vertex AI (Gemini) |
| Training workflow | Roboflow, YOLOv8 |
| Also in the December 2025 design | API Gateway, Cognito, S3, Step Functions, SageMaker (as an alternative to Roboflow), KMS, Secrets Manager, CloudWatch, X-Ray, Athena |

## Further reading

These sources explain the ideas behind this project.

### Start here

New to these topics? Start with these three sources from the lists below:

1. **Avoid misleading test scores:** [Common pitfalls and recommended practices](https://scikit-learn.org/stable/common_pitfalls.html)
2. **Help people judge AI results:** [Explainability + Trust](https://pair.withgoogle.com/chapter/explainability-trust/)
3. **Understand detection scores:** [YOLO Performance Metrics](https://docs.ultralytics.com/guides/yolo-performance-metrics)

### Fair model testing

- **[Leakage and the reproducibility crisis in machine-learning-based science](https://pmc.ncbi.nlm.nih.gov/articles/PMC10499856/)** (Sayash Kapoor and Arvind Narayanan, 2023): how mixing training and test data can lead to false conclusions. Its examples include the same data appearing in both sets, and test data that isn't independent.
- **[Common pitfalls and recommended practices](https://scikit-learn.org/stable/common_pitfalls.html)** (scikit-learn documentation): why to split the data before preparing it.
- **[GroupKFold](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.GroupKFold.html)** (scikit-learn documentation): one way to keep related data together in a test, such as photos of the same room. A final test should still use homes that weren't used in training.
- **[Image Augmentation](https://docs.roboflow.com/datasets/image-augmentation)** (Roboflow): how changed copies of images are made, and why they're only added to the training set.
- **[YOLO Performance Metrics](https://docs.ultralytics.com/guides/yolo-performance-metrics)** (Ultralytics): how detection models are scored, including precision and recall.

### Designing for human review

- **[Explainability + Trust](https://pair.withgoogle.com/chapter/explainability-trust/)** (Google People + AI Guidebook): how to help people judge AI results. It warns that a misleadingly high confidence score can lead someone to accept a wrong result.
- **[Guidelines for Human-AI Interaction](https://www.microsoft.com/en-us/research/publication/guidelines-for-human-ai-interaction/)** (Microsoft Research, 2019): 18 design guidelines, tested by 49 design practitioners on 20 AI products.

### Image and 3D models

- **[Instance Segmentation with Ultralytics YOLO](https://docs.ultralytics.com/tasks/segment/)** (Ultralytics): how a model can outline each object instead of only drawing a box around it. These outlines don't give real-world measurements.
- **[Image understanding](https://docs.aws.amazon.com/nova/latest/userguide/modalities-image.html)** (AWS): how Nova version 1 handles images and finds objects in them.
- **[What is Amazon Nova?](https://docs.aws.amazon.com/nova/latest/userguide/what-is-nova.html)** (AWS): the Nova models, including Nova Pro, which can take text, images and video and returns text.
- **[MapAnything: Universal Feed-Forward Metric 3D Reconstruction](https://arxiv.org/abs/2509.13414)** (Keetha and others, 2025): the research paper for one of the 3D models compared in this study. The link opens its summary.

### Reliable AWS systems

- **[Using Lambda with Amazon SQS](https://docs.aws.amazon.com/lambda/latest/dg/with-sqs.html)** (AWS): why a message may be processed more than once, and how to retry only the messages that failed.
- **[Archiving and replaying events in Amazon EventBridge](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-archive.html)** (AWS): how to save and replay events, and why they may not replay in order.
- **[Amazon SQS at-least-once delivery](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/standard-queues-at-least-once-delivery.html)** (AWS): why a message can arrive more than once, and why handling it again should be safe.
- **[Using dead-letter queues in Amazon SQS](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html)** (AWS): how to set aside messages that repeatedly fail, so someone can investigate them.
- **[Best practices for using sort keys](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-sort-keys.html)** (Amazon DynamoDB): includes one way to keep a history of versions.

## Related case studies

- [Welfare Scheme Finder](/work/scheme-finder/): using AI to organise text, with people checking uncertain results
- [System Design Simulator](/work/system-design-simulator/): checking what a result really proves
