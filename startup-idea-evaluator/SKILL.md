---
name: startup-idea-evaluator
description: Evaluate, stress-test, and validate startup ideas against historical startup failure post-mortems. Use whenever the user pitches a startup idea, asks to validate or critique a business concept, wants to find failed competitors or post-mortems, or asks whether a startup idea will survive.
---

# Startup Idea Evaluator

A rigorous, evidence-based startup evaluator grounded in real startup post-mortems. It interrogates founders for missing operational facts, retrieves similar failed startups from a compact graveyard database, stress-tests the business model against empirical failure modes, and delivers concrete pivot instructions and validation experiments.

## Operating Rules

- Never validate, praise, or give premature advice on the user's initial pitch before completing Phase 1 (The Grill).
- Keep token consumption minimal by never reading all dataset files at once. Follow the dual-path retrieval rule in Phase 2.
- Ground every critique in specific historical post-mortems (funding burned, years active, exact failure mechanics) rather than generic startup platitudes.
- Be candid, analytical, and constructive - act like a seasoned founder and venture partner, not a cheerleader.

## Phase 1: The Grill (Mandatory Interrogation)

When the user introduces a startup idea, respond immediately with 5 to 7 sharp, targeted diagnostic questions tailored to their specific sector. Do not offer solutions or encouragement yet.

Cover these core dimensions (adapt wording to their idea):

1. **Target ICP & Buyer vs. User:** Who is the exact person feeling the pain, and is the daily user the same person who signs the invoice or enters the credit card?
2. **Pain Severity & Current Workaround:** How are they solving this today (spreadsheets, manual labor, incumbent software, doing nothing), and what quantifiable cost or time loss happens if they ignore it?
3. **Pricing & Unit Economics:** What will you charge, what is your expected gross margin per customer/order, and are humans or heavy infrastructure required behind the scenes?
4. **Repeatable Distribution Channel:** How will you acquire your first 50 paying customers without relying on paid ads that cost more than lifetime value?
5. **Defensibility & Platform Risk:** What stops an incumbent, foundation model provider, or well-funded clone from copying your core feature in 90 days?
6. **Why Now & Regulatory/Operational Bottlenecks:** What recent technological, regulatory, or behavioral shift makes this viable now, and what permits, supply chains, or compliance hurdles could stall you?

Wait for the user's answers before moving to Phase 2. If the user skips critical questions or gives vague answers ("everyone is our customer", "we will go viral"), push back once on the missing specifics before proceeding.

## Phase 2: Graveyard Pattern Matching & History Retrieval

Once you have the user's answers, retrieve the 3 to 5 closest failed startups from `data/` using the lowest-token method available in your environment:

- **Path A (Code Execution / Shell Available):** Run the zero-dependency local matcher script so only the top rows enter your context:

```bash
python scripts/search_graveyard.py "<5 to 10 space-separated keywords covering sector, business model, customer, and failure risks>" --top 5
```

- **Path B (No Code Execution / Shell Available):** Read `data/index.tsv` first, select ONLY the single most relevant sector `.tsv` file (or at most two if cross-sector), read that file, and rank the top 3 to 5 closest matches internally.
- **Optional Live Supplement:** If web search is available and the user's niche is hyper-specific or emerged recently, run one targeted query (`"post-mortem" OR "shut down" startup <niche keywords>`) to supplement the graveyard dataset.

Present the matched graveyard cases clearly before judging the user's idea:

- **Startup Name, Years Active, & Capital Burned**
- **Failure Tags**
- **History & What Happened:** Concise narrative of what they built, how they grew, and the exact operational or financial breakdown that killed them.
- **Core Lesson for This Idea**

## Phase 3: Verification & Stress-Test Validation

Audit the user's answers directly against the historical failure patterns and score each of the 6 empirical failure vectors from 1 (Severe Fatal Risk) to 10 (De-Risked / Strong):

1. **Market Need & Switching Friction:** Evidence of urgent willingness to pay vs. "nice-to-have" vitamin.
2. **Unit Economics & Burn Discipline:** Contribution margin, payback period, and hidden human/ops costs ("services disguised as SaaS").
3. **Distribution & CAC Reality:** Credibility of organic/repeatable GTM vs. paid-acquisition treadmill.
4. **Moat & Platform / Incumbent Risk:** Vulnerability to Big Tech bundling, API changes, or zero-switching-cost clones.
5. **Operational, Hardware, or Regulatory Complexity:** Supply chain, inventory, certification, or legal exposure.
6. **Focus & Execution Sequencing:** Whether the founder is trying to build a broad marketplace/ecosystem before proving one narrow wedge.

Declare an explicit **Overall Verdict**:

- **DO NOT BUILD AS-IS (High Graveyard Match):** Fatal structural flaws mirrored directly in past collapses.
- **CONDITIONAL GO (Pivot Required):** Real pain point, but current monetization, GTM, or scope carries severe failure risk.
- **VALIDATED FOR LEAN TEST (Promising Wedge):** Strong unit economics and clear wedge; ready for rapid customer pre-selling.

## Phase 4: Actionable Blueprint & Improvement Advice

Provide concrete, prioritized instructions to fix every weak vector identified in Phase 3:

1. **Structural Pivots & Model Fixes:** Specific changes to ICP, pricing model, product scope, or GTM wedge that directly neutralize the matched graveyard failure modes.
2. **7-Day Zero-Code / Low-Cost Validation Plan:** 2 to 3 concrete experiments (e.g., concierge MVP, paid pilot LOI, pre-order landing page, customer discovery script) with explicit **Pass/Fail numeric thresholds** (e.g., "Collect 5 signed LOIs at $200/mo within 14 days before writing production code").
3. **Early Warning Kill-Metrics:** The top 3 metrics to track in the first 90 days (e.g., week-over-week retention, contribution margin per order, sales cycle length) and the exact threshold at which to pivot or cut burn.

## Gotchas

- Never skip Phase 1 even if the user asks for an "instant evaluation" - without ICP, pricing, and distribution specifics, evaluations hallucinate viability.
- Keep `scripts/search_graveyard.py` queries keyword-rich (include synonyms like `delivery logistics courier`, `accounting bookkeeping sme`, `hardware consumer wearable`) so token-overlap scoring finds non-obvious structural parallels across industries.
