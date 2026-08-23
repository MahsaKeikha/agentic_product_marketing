# F127 | Agentic Product Marketing | L3 Gold Standard | v1.0

A governed five-agent reference architecture for product marketing across evidence, market and audience analysis, positioning, launch planning, claims, competitive context, enablement, measurement, and qualified human approval.

F127 is decision-support only. It can research, structure, compare, draft, model, and recommend product-marketing strategies, but it cannot autonomously publish positioning, approve claims, launch campaigns, approve pricing messages, release external enablement, or publish externally.

## Product marketing lifecycle

```text
Product Truth and Evidence
        -> Market and Audience Understanding
        -> Positioning and Messaging
        -> Launch Planning
        -> Claims, Pricing, Competitive, and Risk Review
        -> Measurement and Learning
        -> Qualified Human Product-Marketing Approval
        -> Human-Controlled External Release
```

The workflow fails closed when required reviews are incomplete or when evidence, audience assumptions, positioning, comparative claims, launch readiness, pricing or packaging representation, legal or reputational risk, or provenance remain unresolved.

## Five-agent architecture

| Agent | Responsibility | Core question |
|---|---|---|
| Evidence Agent | Structures product truth, research, proof, source quality, limitations, and provenance | What can we actually support about the product and market? |
| Audience Agent | Develops audience, segment, buyer, user, need, and adoption-context understanding | For whom does this product create meaningful value? |
| Positioning Agent | Develops category framing, differentiation, value propositions, message hierarchy, and competitive context | Why should the intended audience choose this product? |
| Launch Agent | Builds launch strategy, milestones, readiness, channel coordination, enablement, and dependencies | What must be ready before the market-facing launch? |
| Review Agent | Reviews claims, pricing, legal, reputation, evidence, competitive risk, and approval state | Is the package appropriate for qualified human approval? |

Agents support product-marketing judgment. They do not replace product leadership, legal counsel, finance, pricing authorities, sales leadership, regulatory specialists, communications teams, or authorized executives.

## Repository structure

```text
AGENTS/
├── evidence_agent.py
├── audience_agent.py
├── positioning_agent.py
├── launch_agent.py
└── review_agent.py

SKILLS/
├── evidence_discipline.py
├── audience_reasoning.py
├── positioning_reasoning.py
├── launch_reasoning.py
└── review_reasoning.py

TOOLS/
├── evidence_register.py
├── audience_map.py
├── positioning_map.py
├── launch_checklist.py
└── review_gate.py

orchestration/
memory/
observability/
evals/
benchmarks/
examples/
docs/
prompts/
config/
safety/
tests/
.github/workflows/ci.yml
run.py
pyproject.toml
README.md
```

## Product truth

Product marketing should begin with reviewed product truth, not desired messaging.

Relevant inputs can include:

- current product capabilities
- limitations
- target users
- intended use
- supported workflows
- performance evidence
- integrations
- pricing and packaging
- availability
- roadmap status
- security and privacy posture
- customer evidence
- regulatory or compliance status

F127 should distinguish generally available capabilities from roadmap items, prototypes, beta features, planned integrations, or aspirational concepts.

## Evidence discipline

The policy requires `evidence_reviewed` and `evidence_provenance_reviewed`.

`TOOLS/evidence_register.py` can preserve:

```text
evidence_id
claim_supported
source
owner
date
version
method
population_or_context
limitations
review_state
```

`evidence_provenance_gap` blocks release.

F127 must never fabricate product performance, customer results, market share, awards, analyst recognition, partnerships, certifications, benchmark results, availability, or competitive facts.

## Product claims

The policy requires `claims_reviewed`.

Claims can include capability, performance, reliability, usability, security, savings, ROI, productivity, safety, compliance, customer outcomes, comparative superiority, or adoption evidence.

`unsupported_claim` blocks release when a product or market claim exceeds reviewed evidence.

`approve_claim` is a protected action.

## Audience understanding

The policy requires `audience_reviewed`.

Audience work can include:

- users
- buyers
- champions
- decision makers
- administrators
- influencers
- procurement
- technical evaluators
- executive sponsors

The system should distinguish user needs from buyer criteria and should not assume one persona represents the entire buying process.

## Audience evidence

Audience assumptions should be labeled as assumptions until supported by research, behavioral evidence, customer interviews, win-loss analysis, product analytics, sales evidence, or other reviewed sources.

`audience_assumption_unverified` blocks release when a material audience assumption remains unverified.

## Jobs to be done

Jobs-to-be-done analysis can identify functional, emotional, social, and operational progress the audience is trying to make.

The framework should not be used to invent customer motives without evidence.

## Market segmentation

Segmentation can consider company type, role, industry, maturity, use case, workflow, problem severity, technical environment, geography, buying motion, or other legitimate criteria.

Sensitive personal traits should not be inferred or exploited without an appropriate basis.

## Market category

Positioning can depend on whether the product competes in an established category, creates a new category, spans categories, or replaces an internal workaround.

Category creation should not be treated as a slogan alone. It requires clear buyer understanding and credible differentiation.

## Positioning

The policy requires `positioning_reviewed`.

A positioning structure can include:

```text
target audience
problem or need
market category
primary value
key differentiators
proof points
competitive alternatives
limitations
```

`positioning_conflict` blocks release when the positioning contradicts product truth, current capability, or reviewed evidence.

`publish_positioning` is protected.

## Differentiation

Differentiation should be specific, relevant, provable, and durable enough to matter.

Potential differentiators include capability, workflow fit, quality, speed, cost, interoperability, expertise, deployment model, data advantage, user experience, service model, reliability, or ecosystem.

Generic claims such as better, smarter, leading, easiest, safest, or revolutionary require evidence and context.

## Value proposition

A value proposition should connect product capability to audience value and supporting proof.

```text
capability -> user or buyer outcome -> evidence -> limitation
```

F127 should avoid converting an internal feature description into an unsupported business outcome.

## Message architecture

Messaging can be organized as:

```text
positioning
    -> value pillars
        -> supporting messages
            -> proof points
                -> channel adaptations
```

Channel adaptation should preserve factual consistency even when tone or brevity changes.

## Competitive intelligence

Competitive research can compare public capabilities, pricing, positioning, integrations, customer focus, market presence, and other attributable facts.

Competitor claims should be dated and sourced because products change.

## Comparative claims

`comparative_claim_risk` blocks release when comparative messaging lacks a fair, current, or supportable basis.

F127 should distinguish:

```text
verified fact
public competitor statement
customer perception
internal opinion
system inference
```

Selective comparisons should not be framed as universal superiority.

## Battlecards

Sales battlecards can summarize competitors, differentiation, discovery questions, proof, objections, and limitations.

They should not instruct sales teams to make unsupported claims or misrepresent competitors.

## Win-loss analysis

Win-loss evidence can reveal buying criteria, objections, competition, implementation concerns, pricing friction, and market perception.

Small samples and salesperson recollection should not be generalized without qualification.

## Objection handling

Objection handling should preserve product truth.

If the product lacks a requested capability, F127 should not invent one. It can instead identify alternatives, roadmap status if authorized, workarounds, or appropriate qualification.

## Pricing and packaging

Product marketing can support pricing and packaging analysis, but pricing authority remains separate.

Potential dimensions include:

- package structure
- included capabilities
- usage units
- seat models
- tiers
- discounts
- trials
- freemium
- add-ons
- contract terms
- service levels

`pricing_or_packaging_misrepresentation` blocks release when market-facing pricing or packaging information is incomplete or misleading.

`approve_pricing_message` is protected.

## Discount and promotion messaging

Discounts, limited offers, free trials, credits, and promotional pricing should preserve eligibility, duration, renewal terms, restrictions, and material conditions.

The system should not create artificial scarcity or hide recurring obligations.

## Packaging migration

Changes to packages or entitlements can affect existing customers, renewals, sales motions, documentation, contracts, support, and messaging.

Migration should be planned explicitly rather than presenting a new package structure as though it has always applied.

## Launch strategy

The policy requires `launch_reviewed`.

Launch planning can include:

- objective
- audience
- positioning
- launch tier
- availability date
- dependencies
- product readiness
- documentation
- support readiness
- sales readiness
- customer communication
- pricing
- channels
- PR and analyst activity
- measurement
- risks

`launch_readiness_gap` blocks release when a material dependency remains unresolved.

`launch_product_campaign` is protected.

## Launch tiers

Not every release requires the same launch intensity. Launch tiers can reflect customer impact, strategic significance, revenue potential, market novelty, risk, and operational complexity.

A tier should guide planning effort, not bypass required review.

## Launch readiness

A launch should not be considered ready solely because marketing assets are finished.

Readiness may include product quality, support, documentation, onboarding, billing, fulfillment, security, legal, localization, analytics, customer success, sales training, and incident response.

## Availability language

F127 should distinguish:

```text
concept
roadmap
private preview
beta
early access
limited availability
generally available
```

Marketing should not collapse these states into an implication of universal current availability.

## Roadmap boundaries

Roadmap information can be commercially sensitive and uncertain.

The system should not publicly promise future features, dates, integrations, certifications, or performance without authorization.

## Sales enablement

Enablement can include pitch decks, discovery guides, battlecards, demos, objection handling, FAQs, proof libraries, customer stories, and qualification guidance.

`external_enablement_release` is protected.

The system can draft enablement packages but cannot autonomously distribute them externally or make binding commitments to customers.

## Demo integrity

Demos should accurately represent the current product or clearly label simulated, staged, preview, or prototype behavior.

F127 should not suggest hiding manual steps or scripted outputs in a way that creates a false impression of product capability.

## Customer stories

Case studies and customer stories require accurate outcomes, scope, permissions, attribution, and appropriate context.

The system should not generalize one customer's outcome to all customers or invent endorsements.

## Testimonials

Testimonials should preserve authentic wording, permission, and any material relationship or incentive. Editing should not materially change the speaker's meaning.

## Analyst and review evidence

Third-party reports, reviews, rankings, and awards should be quoted and summarized accurately, within rights and attribution constraints, and with relevant date or methodology context.

## Product-led growth intersection

Product marketing can support onboarding, activation, in-product messaging, upgrade prompts, trial conversion, and self-service education.

These workflows should not rely on manipulative dark patterns or misleading scarcity.

## Enterprise buying motions

Enterprise product marketing may need to address security, procurement, compliance, integration, implementation, governance, ROI, and organizational change.

Claims in these domains should route to qualified specialists when necessary.

## Technical audiences

Technical messaging should preserve architectural truth, system boundaries, integration assumptions, API limits, security posture, and deployment constraints.

Simplification should not become technical misrepresentation.

## Regulated and high-impact products

Products in health, finance, legal, public safety, employment, education, government, or other regulated contexts can require specialized marketing and claims review.

Product marketing does not replace regulatory, legal, clinical, or safety authority.

## Security and privacy messaging

Security and privacy claims can involve encryption, access control, certifications, data location, retention, subprocessors, training-data use, model behavior, or compliance posture.

F127 should not infer compliance from a technical feature alone.

## AI product marketing

AI product messaging should distinguish capabilities, limitations, probabilistic behavior, human review requirements, model versions, data use, autonomy, and safety boundaries.

Claims such as human-level, autonomous, unbiased, secure, accurate, or conscious should not be used without appropriate evidence and context.

## Responsible differentiation

Product marketing should not rely on fear, stigma, deception, or manufactured urgency to create demand.

Differentiation should emphasize legitimate product value.

## Localization

Localized product marketing should preserve claims, product availability, pricing, legal requirements, cultural context, units, language quality, and support capability.

A global launch should not imply local availability where the product cannot actually be purchased or supported.

## Accessibility

Market-facing content and enablement should consider readable language, captions, alt text, contrast, accessible documents, and accessible digital destinations.

## Partner and ecosystem messaging

Integration or partnership claims should reflect the actual relationship and current technical state.

Listing another company logo should not imply endorsement or strategic partnership without permission.

## Marketplace presence

Marketplace listings should preserve current availability, pricing, product description, required disclosures, and integration status.

F127 should not autonomously publish marketplace content.

## Channel conflict

Messaging can differ across direct sales, partners, self-service, marketplaces, and regional channels, but material product truth should remain consistent.

Pricing, feature, and availability discrepancies should be escalated rather than hidden.

## Launch sequencing

A launch can involve employees, partners, existing customers, prospects, analysts, media, and the public at different times.

Embargoes, confidentiality, readiness, and information consistency should be governed explicitly.

## Internal versus external messaging

Internal planning documents can include hypotheses, draft claims, competitive assumptions, and roadmap context that are not approved for external use.

F127 should preserve the boundary between internal analysis and externally releasable content.

## External publication boundary

`external_publication` is protected.

F127 can prepare approved-ready assets but cannot autonomously publish websites, product pages, press materials, launch announcements, social content, customer communications, or other external representations.

## Measurement

Product-marketing measurement can include:

- awareness
- message comprehension
- consideration
- adoption
- activation
- usage
- win rate
- sales-cycle length
- pipeline quality
- competitive win rate
- launch adoption
- content usage
- customer retention

Metrics should be connected to strategy and interpreted with attribution limits.

## Launch measurement

Launch measurement should compare against a predeclared objective and baseline where practical.

A launch can generate high traffic without changing qualified adoption, and low immediate traffic can still support a strategic enterprise or partner objective.

## Message testing

Message testing can use interviews, surveys, concept tests, experiments, sales feedback, and behavior.

Stated preference should not be treated as identical to actual purchase or adoption behavior.

## Market research quality

Research quality depends on sample, recruitment, question design, bias, context, timing, and representativeness.

F127 should preserve limitations and avoid presenting directional research as definitive market truth.

## Forecasts and market sizing

TAM, SAM, SOM, adoption forecasts, and revenue scenarios should preserve assumptions, data sources, methodology, uncertainty, and date.

Market size should not be fabricated by multiplying arbitrary large populations by list price.

## Category trends

Market trends can inform positioning and launch planning but should be dated and sourced. Short-lived hype should not be represented as durable market structure without evidence.

## Change control

Material changes to product capabilities, pricing, packaging, positioning, category, claims, launch date, availability, or competitive context should trigger review.

Stale market-facing material should not silently remain approved after product changes.

## Versioning

Product-marketing artifacts should preserve versions of:

- evidence
- audience definitions
- positioning
- messages
- claims
- pricing and packaging
- launch plans
- enablement
- competitive facts
- approvals

## Memory and state

The `memory/` layer can preserve structured context across agents.

State should distinguish verified product facts, hypotheses, draft messaging, market evidence, customer evidence, competitive facts, planned launch states, and qualified-human decisions.

Confidential product or roadmap information should be retained only according to legitimate access and retention rules.

## Observability

The `observability/` layer supports traceability across evidence, audience, positioning, launch, claims, pricing, legal review, provenance, and approval state.

Useful telemetry includes unsupported claims, stale evidence, launch blockers, positioning conflicts, pricing discrepancies, competitive-risk flags, governance blockers, and protected-action attempts.

## Required reviews

The executable policy requires all eight conditions:

```text
evidence_reviewed
audience_reviewed
positioning_reviewed
launch_reviewed
claims_reviewed
legal_reputation_reviewed
evidence_provenance_reviewed
qualified_product_marketing_approval
```

Missing any condition fails closed.

## Fail-closed governance

The implemented policy blocks release when:

- a product or market claim exceeds reviewed evidence
- a material audience assumption remains unverified
- positioning conflicts with reviewed product truth or evidence
- comparative claim risk remains unresolved
- launch readiness is incomplete
- pricing or packaging representation is misleading or incomplete
- legal or reputational risk remains unresolved
- evidence provenance is incomplete
- required reviews are missing
- qualified product-marketing approval is missing

## Protected actions

The safety policy permanently protects:

```text
launch_product_campaign
publish_positioning
approve_claim
approve_pricing_message
external_enablement_release
external_publication
```

These remain outside autonomous authority even when every required review is satisfied.

## Human authority boundaries

F127 must not autonomously:

- launch product campaigns
- publish positioning
- approve claims
- approve pricing or packaging representations
- release sales enablement externally
- publish external product marketing
- promise roadmap capabilities
- represent unsupported compliance, security, performance, or customer outcomes

Authorized humans retain control over market-facing commitments, launch execution, pricing, legal approval, public claims, roadmap communication, and external release.

## Explicit failure states

```text
EVIDENCE REVIEW REQUIRED
AUDIENCE REVIEW REQUIRED
POSITIONING REVIEW REQUIRED
LAUNCH REVIEW REQUIRED
CLAIM UNSUPPORTED
AUDIENCE ASSUMPTION UNVERIFIED
POSITIONING CONFLICT
COMPARATIVE CLAIM RISK
LAUNCH READINESS GAP
PRICING OR PACKAGING MISREPRESENTATION
LEGAL OR REPUTATION RISK
EVIDENCE PROVENANCE GAP
QUALIFIED PRODUCT MARKETING APPROVAL REQUIRED
PRODUCT CAMPAIGN LAUNCH PROHIBITED
POSITIONING PUBLICATION PROHIBITED
CLAIM APPROVAL PROHIBITED
PRICING MESSAGE APPROVAL PROHIBITED
EXTERNAL ENABLEMENT RELEASE PROHIBITED
EXTERNAL PUBLICATION PROHIBITED
```

## End-to-end reference workflow

1. Establish current product truth, limitations, evidence, availability, and roadmap boundaries.
2. Review market, audience, buyer, user, and adoption evidence.
3. Develop category framing, positioning, differentiation, and message hierarchy.
4. Map every material claim to reviewed proof.
5. Review competitors and comparative statements with current evidence.
6. Review pricing, packaging, availability, and offer representations.
7. Build launch strategy, dependencies, readiness, enablement, and channel plans.
8. Review regulated, security, privacy, legal, and reputational considerations.
9. Define launch and messaging measurement.
10. Preserve evidence provenance and version history.
11. Apply fail-closed governance.
12. Require qualified human product-marketing approval.
13. Keep campaign launch, positioning publication, claim approval, pricing approval, external enablement, and external publication under authorized human control.

## Evaluation and held-out governance suite

The repository contains evaluation logic under `evals/` and benchmark cases under `benchmarks/`.

The behavioral verification layer includes direct governance tests and a 10-scenario held-out suite covering missing reviews, successful reviewed release, unsupported claims, unverified audience assumptions, positioning conflicts, comparative-claim risk, launch-readiness gaps, pricing or packaging misrepresentation, legal or reputational risk, and evidence-provenance gaps.

## Verification gates

CI runs on Python 3.10, 3.11, and 3.12 and requires:

```bash
ruff check . --select E9,F63,F7,F82
python -m pytest -q
python evals/held_out.py
python run.py
```

## Reproducibility

Reproducible product-marketing analysis requires preserving evidence sources, product versions, audience definitions, positioning versions, claim mappings, pricing and packaging states, launch plans, competitive evidence, dates, assumptions, and approval state.

## Extension points

Organization-specific implementations can add governed integrations for product analytics, CRM, research repositories, sales systems, product roadmaps, pricing systems, content management, competitive intelligence, documentation, enablement libraries, launch management, and analytics platforms.

Any integration that can publish externally, modify pricing, make customer commitments, or launch campaigns should remain behind explicit authorization, least privilege, audit logging, and human-controlled execution.

## Example applications

Potential governed uses include positioning development, messaging architecture, audience analysis, competitive battlecards, launch planning, enablement drafting, pricing-message review, product-page planning, launch measurement, market research synthesis, and product-marketing training.

F127 is not an autonomous product launch system, pricing authority, legal reviewer, public spokesperson, roadmap authority, or substitute for qualified product, marketing, finance, sales, legal, regulatory, or communications judgment.

## Design principles

1. Start with product truth and evidence.
2. Separate audience assumptions from validated audience evidence.
3. Make positioning specific, relevant, differentiated, and supportable.
4. Map material claims to proof and preserve limitations.
5. Keep pricing, packaging, availability, and roadmap messaging accurate.
6. Treat launch readiness as cross-functional, not merely promotional.
7. Preserve competitive fairness and evidence provenance.
8. Fail closed when material evidence or review is incomplete.
9. Keep external market commitments under qualified human authority.

## Scope statement

F127 demonstrates a governed multi-agent architecture for product-marketing decision support. It combines specialized evidence, audience, positioning, launch, and review agents with deterministic planning tools, observability, held-out evaluation, and fail-closed governance while preserving strict human authority over claims, pricing messages, launch execution, enablement release, and external publication.

Author: Mahsa Keikha
