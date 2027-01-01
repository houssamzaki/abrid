---
title: "Business assumptions and validation framework"
type: research
status: proposed
phase: 1
claimed_by: "unclaimed"
updated: 2027-01-01
tags: [abrid, business-validation, pricing, research]
---

# Business assumptions and validation framework

The first audience is Moroccan citizens with everyday questions about personal data protection. The discovery hypothesis is that people currently search for provisions and regulator guidance themselves, and would value a brief explanation with evidence they can verify. The [French candidate benchmark](../08-Experiments/Retrieval/French-Citizen-Evaluation.md#baseline-results--2027-01-01) recorded 0/10 grounded answers on answerable prompts. Validate whether the workflow can answer representative questions before interpreting demand or willingness to pay.

| Assumption | Validation and decision rule | Owner role |
|---|---|---|
| Citizens repeatedly encounter the problem and have a costly workaround. | In 8–12 discovery interviews, ask for recent situations, search steps, time spent and confidence. Record behaviors in a de-identified summary. Treat the sample as exploratory. Continue if a recurring task and a meaningful limitation appear across multiple participants. | Product maintainer |
| Readers can verify claims and understand scope. | In a guided local session, ask users to find the source, name its edition and explain what the service can answer. Compare task completion, time and scope interpretation with their usual approach. The candidate rule is at least 8 of 10 able to find the citation and correctly explain the version limitation, alongside independent answer quality gates. | Product and corpus maintainers |
| Users return when they have another question. | After review and authorization, run a small opt-in pilot and measure a second eligible use within 14 days. Count users and cohorts explicitly. If repeat use is sparse, learn whether the issue is infrequent demand, lack of coverage or low trust before pricing. | Product maintainer |
| Free, Plus and Pro tiers correspond to distinct needs. | Starting roadmap hypotheses are 0, 49 and 99 MAD/month. Test comprehension, promising features, alternatives and willingness to pay with scenario cards at clearly labelled hypothetical prices. Randomize order when comparing prices. Record counts, recency, objections and observed intent separately from statements. | Product maintainer |
| Paid usage can cover costs. | Estimate monthly operating cost and cost per successful answer with [the operational model](../03-Architecture/Deployment-and-Observability.md#planning-costs--2027-01-01). Add tax, payment fees, review time and support. Compare expected paid usage under conservative and high-cost scenarios. Measure actual repeat value and checkout behavior only after the pilot, legal review and explicit authorization. | Product maintainer and finance owner |

Keep recruitment, consent and notes within approved data flows. Use synthetic scenarios when the purpose is to test comprehension. Keep independent legal questions out of demos and collect feedback in coarse categories, with participant consent before retaining any notes. Report sample size, recruitment, dates, baseline, language, missing/abandoned sessions and confounders.

## Evidence and pending decisions

The [product decision](../Decisions.md#d-008--first-audience-domain-and-answer-experience) supports the initial audience and workflow. The [roadmap pricing hypotheses](../01-Roadmap/ABRID_Product_and_Engineering_Roadmap.md#111-earlier-pricing-hypothesis) provide starting prices. The [deployment cost model](../03-Architecture/Deployment-and-Observability.md#planning-costs--2027-01-01) provides dated partial estimates. Citizen interviews, observed conversion, tax/payment overhead, retention, support costs and earned revenue remain unmeasured. ABR-013 stays in review until this evidence is collected under an approved protocol.
