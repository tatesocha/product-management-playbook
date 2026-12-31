# Commercial decisions: nine worked cases

Eight fictional exercises cover different product economics; the last examines actual public portfolio evidence without inventing a resource-allocation result. Use the cases to practice selecting a strategy, distribution path, price or next investment, not to copy another company's business model. None grants authority to run an experiment, collect payment, contact a customer, change a plan or release software.

All exercise names, figures, decisions, evidence observations, reviewer roles and time windows in cases 1–8 are hypothetical. Dollar amounts are illustrative USD. Public references show real mechanisms, not validation of the fictional numbers or evidence of those companies' outcomes. Amounts called contribution subtract the specified incremental costs from net recognized revenue for the same window; they are not gross margin, total company profit, cash or forecasts. No amounts are actual portfolio economics.

| Case | Core tension | Illustrative disposition |
| --- | --- | --- |
| [1. Consumer subscription](#1-consumer-subscription) | Price lift versus paid retention | HOLD |
| [2. Local services marketplace](#2-local-services-marketplace) | More matches versus reliable, diverse supply | HOLD |
| [3. Developer workflow tool](#3-developer-workflow-tool) | Metered cost versus completed work | SHIP recommendation, bounded |
| [4. AI creative production](#4-ai-creative-production) | Generation volume versus accepted and rights-cleared output | HOLD |
| [5. Enterprise workflow](#5-enterprise-workflow) | Paid pilots versus repeatable implementation | HOLD expansion |
| [6. Free-product monetization](#6-free-product-monetization) | Revenue from free use versus retained customer value | HOLD ramp |
| [7. Product retirement](#7-product-retirement) | Recurring maintenance versus orderly exit | HOLD retirement |
| [8. Loved but structurally unprofitable](#8-loved-but-structurally-unprofitable) | Strong retention versus negative contribution | STOP expansion |
| [9. Public portfolio evidence gap](#9-public-portfolio-evidence-gap) | Proven delivery versus unknown resource economics | HOLD allocation recommendation |

Use the [portable decision contract](../docs/decision-contract.md) when a high-consequence decision requires a structured receipt. Existing [quality-contract exercise](quality-worked-case.md) and [scenario comparison and outcome learning](../docs/scenario-outcome-learning.md) still apply. Each example has a named hypothetical role, fixed comparison, outcome and contrary evidence, a displaced alternative, a time-bounded next step and a recheck condition. Actual owner and evidence records remain private.

## 1. Consumer subscription

**Fictional context.** A personal planning app considers a price increase after adding a useful recurring feature. Hypothesis: a higher price improves contribution without materially harming paid retention. Freeze two equal cohorts of 1,000 eligible new users from the same acquisition window, with 60 days of follow-up. Random assignment is assumed only for this exercise; actual experiment validity would need separate checks.

| Illustrative 60-day results | Current package | Higher price |
| --- | ---: | ---: |
| Initial paying users | 100 | 120 |
| Still paid at day 60 | 80 | 70 |
| Net recognized cohort revenue | $900 | $960 |
| Attributable acquisition, support and service costs | $500 | $450 |
| Cohort contribution | $400 | $510 |

**Decision: HOLD.** First purchase increases, and contribution increases by $110, but the retained-paid guardrail was at least 75 of every 1,000 eligible users. The alternative misses it. Of initial purchasers, 80/100 versus 70/120 remain paid; changing the denominator cannot rescue the outcome. A $110 modeled margin upside is not a justification for pushing an unproven price across all users.

Next capacity: one product owner and independent finance reviewer examine cancellation reasons and matched acquisition mix over the next 14 days. Keep current package; displace broad rollout, not core service improvements. Recheck the retention interval, settlement, refunds and renewal after a newly frozen follow-up, with explicit approval.

Real reference: [Spotify Premium offline downloads](https://www.spotify.com/us/premium/features/offline-downloads/) is an example of a paid tier differentiated by a recurring use benefit. No claim is made about its conversion, willingness to pay, or the suitability of that tier for this app.

## 2. Local services marketplace

**Fictional context.** A two-sided marketplace wants faster matching for customers seeking service. Its real unit of value is a service obligation fulfilled, independently accepted and settled, not a lead, listing or booked appointment. Freeze 100 eligible customer requests per comparable territory-window, count unmatched, canceled, refunded and still-held work in the denominator, and require no supplier to exceed 35% of accepted volume.

| Illustrative matching results | Current routing | Priority routing |
| --- | ---: | ---: |
| Accepted and settled requests | 45 | 54 |
| Canceled requests | 10 | 5 |
| Net platform fees ($10 per settled request) | $450 | $540 |
| Payment, support and acquisition costs | $300 | $360 |
| Platform contribution | $150 | $180 |
| Largest supplier's accepted volume | 27% | 50% |

**Decision: HOLD scaling.** Completion improves by nine requests, yet reliance on one provider breaches the stated concentration guardrail. Gross transaction value belongs to the marketplace's customers and providers; it is not platform revenue. $30 positive contribution difference does not establish independent causality between routing and settlement.

Next capacity: marketplace owner spends one week on smaller territory-level exploration with supplier viability and capacity constraints, reviewed separately. Keep existing routing for other requests. Displace expansion into a second territory. Recheck repeat customer/provider participation, disputes, fulfillment and concentration before promoting the approach.

Real reference: [Etsy's selling-fee explanation](https://help.etsy.com/hc/en-us/articles/360035902374-Etsy-Fee-Basics) distinguishes marketplace, listing and payment-processing fees. That is an example of multiple commercial units, not a validated rate for services.

## 3. Developer workflow tool

**Fictional context.** Engineering teams want repeatable verified workflow checks. Compare a manually reviewed service with deterministic software and a fallback path. Freeze 100 identical eligible tasks per option, same reset environment, exact task/result rubric and all attempted, failed and held tasks included. The buyer wants predictable usage spend, not unlimited infrastructure liability.

| Illustrative paired task results | Reviewed manual | Deterministic + bounded fallback |
| --- | ---: | ---: |
| Independently accepted tasks | 85 | 88 |
| Full attributable cost | $850 | $528 |
| Cost per accepted task | $10.00 | $6.00 |

The fictional plan required ≥85 accepted tasks, ≤$8 per accepted task, no critical correctness failures, and ≥18/20 eligible trial teams repeating the accepted workflow in the next month. The candidate's hypothetical acceptance and repeat-use controls meet those thresholds; its 88/100 result is not evidence of standalone demand. A simple illustrative package of $8 per independently accepted unit would yield $704 of net recognized revenue at 88 units and $176 contribution at the stated cost. It breaks even at $6 per accepted unit under that exact cost mix; unallocated infrastructure and support obligations must also be assessed. Two buyer commitments at the proposed price are assumed in this exercise, not a market price estimate.

**Decision: simulated SHIP recommendation for a bounded, reversible package only**, assuming the hypothetical independent correctness, rights, named owner and engineering release gates passed on that revision. Not permission to deploy or charge. If cost rises above the $8 ceiling or actual buyer retention misses the frozen target, reopen.

Next capacity: trial owner spends two weeks verifying the usage cap, billing identity, metering readback and export with separate reviewer. Displace another integration. Stop on duplicate charges, unknown accepted status or lack of actual buyer acceptance.

Real reference: [GitHub Codespaces billing](https://docs.github.com/en/billing/concepts/product-billing/github-codespaces) separates compute and storage consumption and includes allowances. Metering design and cost of accepted work are distinct from raw compute usage.

## 4. AI creative production

**Fictional context.** An AI-assisted studio considers metered work credits. Compare 30 identical brand briefs in a manual-led baseline and AI-assisted candidate, including rejected, held, retry and fallback runs. Freeze visually acceptable, brand-fitting and rights-cleared final deliverable definitions, reviewer identity and critical rejection categories before generation. Price hypothesis: $12 per independently accepted creative deliverable, not each generation.

| Illustrative pilot | Manual-led | AI-assisted |
| --- | ---: | ---: |
| Accepted outputs | 24 | 27 |
| All generation, review, rework and support cost | $240 | $243 |
| Cost per accepted output | $10 | $9 |

At the proposed $12 package price, the candidate's modeled contribution would be $81 on 27 accepted units, before any unallocated costs. But one of six separately frozen rejected holdout examples was incorrectly accepted by the candidate judge and had a critical rights problem. Human review caught it; the independent holdout is separate from the 30 delivery tasks. Faster output or credit consumption cannot compensate for a critical false accept.

**Decision: HOLD.** Keep the existing manual-led path. A package that charges for attempts may distort customer incentives; compare both accepted-output and capped-work-credit packages with explicit scope. Displace more template expansion in favor of a two-week bounded rights, visual quality and reliability assessment. Creative owner and independent reviewer recheck exact revision and critical false-accept gate; do not release disputed assets.

Real reference: [Adobe Firefly generative credits](https://helpx.adobe.com/firefly/web/get-started/learn-the-basics/generative-credits-overview.html) shows consumption-based feature differentiation. It does not establish that credits correspond to accepted customer outputs, profit or rights clearance in another product.

## 5. Enterprise workflow

**Fictional context.** A workflow vendor offers a fixed pilot to operations teams who need independently reconciled records. Three organizations agree to a $2,000 pilot, each with a named authorized operational owner, complete permissioned population and an independent reviewer. The release goal is repeatable accepted first value with verified economics, not contract signature. Freeze a 30-day window; require each pilot to meet its own acceptance and finance evidence contract before claiming all-pilot success.

| Illustrative pilot portfolio | Outcome |
| --- | ---: |
| Paid pilots | 3 |
| Independently accepted first-value pilots | 2 |
| Held for missing source authority | 1 |
| Net recognized revenue in window (assumed ledger-confirmed) | $6,000 |
| Delivery, onboarding, integration and support cost | $7,500 |
| Contribution | -$1,500 |

Recognized revenue is not automatically collected cash. A separately modeled mature repeatable offer might cost $1,000–$1,800 per implementation against the proposed $2,000 price; that range is an assumption, not an observed improvement. Adding a large account on weak evidence could increase support exposure instead of profitable growth.

**Decision: HOLD expansion.** Continue authorized pilot support; do not treat the held source as a completed contract or release. Select a single owner to document the implementation steps and settle the missing source boundary, with independent evidence reviewer and finance owner. Spend the next 14 days on a comparable second deployment path, displacing a speculative sales push; recheck accepted first value, full delivery cost and ongoing support before setting a permanent package.

Real reference: [Salesforce sales pricing](https://www.salesforce.com/sales/pricing/) publishes seat-based editions and differentiated capabilities. The example illustrates why packaging and service obligations matter; none of its prices or revenue measures is applied here.

## 6. Free-product monetization

**Fictional context.** A learning utility with a free core can monetize through advertising, optional paid services, referrals or subscription upgrades. It is not enough to maximize ad impressions. Freeze two cohorts of 20,000 eligible free-entry users for 30 days, count all new eligible entrants, including silent ones, and require ≥9,800 retained meaningful free-product users and no deterioration in accessibility or privacy controls.

| Illustrative cohort economics | Current experience | More commercial placements |
| --- | ---: | ---: |
| Retained meaningful users | 10,000 | 9,500 |
| Net advertising revenue | $5,000 | $6,500 |
| Net subscription revenue from that starting cohort | $2,000 | $1,000 |
| Attributable costs | $3,000 | $3,200 |
| Contribution | $4,000 | $4,300 |

**Decision: HOLD ramp.** Net contribution rises by $300 but retention misses the guardrail by 300 users and paid conversion value shifts downward. Do not multiply daily impressions by a headline CPM and claim actual revenue, double-count users moving from free to paid, or monetize data without permission. Free access has an economic purpose only if continued customer value and an attributable commercial path are observed.

Next capacity: growth owner and privacy reviewer compare one less intrusive optional monetization placement with no change for a newly frozen window. Displace the broad ad ramp. Recheck core learning outcome, opt-outs, accessibility, conversion, realized revenue and contribution before release.

Real reference: [Duolingo FY2025 Form 10-K, advertising discussion](https://investors.duolingo.com/static-files/f19d76fb-dee4-4f13-96ae-138ebfd0f2d3#page=25) describes free-user engagement as an advertising revenue driver. It is a disclosed mechanism, not evidence that adding advertising benefits this hypothetical product.

## 7. Product retirement

**Fictional context.** A mature niche reporting service costs $2,400 a month in avoidable run/support spend and brings $600 monthly contribution before those avoidable costs; illustrative recurring loss is $1,800. The owner evaluates retirement, migration to a supported replacement or maintenance-only mode. A simulated retention snapshot shows 20 active tenants; 16 have independently verified export and replacement access, four do not. Two of the 20 have unresolved existing contractual commitments; overlap with the four is unknown.

A one-time modeled transition cost of $5,400 would be recovered in three months of $1,800 avoided loss if all recurring costs can actually be avoided; this is not guaranteed. Cost range $3,600–$7,200 implies a two-to-four-month simple modeled recovery, excluding residual obligations. No customer has been contacted in this exercise.

**Decision: HOLD execution of retirement**, while recommending an orderly exit plan for owner review. Require 20/20 account-level exit readiness (or individually approved alternative), lawful export/deletion and retention checks, fulfillment/refunds, continuity, accessibility and a documented support and rollback window. Do not auto-close accounts, drop data or disable essential access.

Next capacity: one product exit owner and independent contract/security reviewers prepare the transition in 30 days. Displace feature expansion, not existing service obligations. Recheck actual exit costs, contract completion and replacement access; only authorized release/operations owners can act.

Real reference: [Google's 29 September 2022 Stadia wind-down announcement](https://blog.google/products-and-platforms/products/stadia/message-on-stadia-streaming-strategy/) describes a service sunset, continued access until a stated end date, refund commitments and potential reuse of technology. This is a public announcement of a plan, not inferred profitability, completed refund coverage or a template for every retirement.

## 8. Loved but structurally unprofitable

**Fictional context.** A specialized concierge workflow has 100 paying eligible accounts entering the quarter. Eighty renew and repeat the core activity, against a 70-account retention target. The owner loves the product; buyer affection is not sufficient to justify incremental capacity.

For the hypothetical pre-renewal month, when all 100 accounts were paying:

| Illustrative economics | Amount |
| --- | ---: |
| Net recognized revenue (100 accounts × $12) | $1,200 |
| Incremental service, human effort and support costs | $1,900 |
| Contribution | -$700 |

The observed-style values above are fictional, not forecasts. Even if modeled price reaches $15 for all 100 accounts without any churn and costs fall to an optimistic $1,700, contribution is -$200. The least-cost scenario is still negative before other expenses. A higher speculative price, paid acquisition at greater volume, or hoped-for infrastructure savings does not constitute contrary evidence.

**Decision: simulated STOP incremental acquisition and expansion.** Do not equate STOP with immediate retirement or abandonment of current commitments. Maintain the existing authorized customer service level and cap further investment pending owner review. The closest displaced alternative is one bounded proof of a lower-cost manual process or a narrower package; it may be revisited only with actual repeat buyer commitment at a feasible price and verified contribution. No indefinite “one more feature” exception.

Next capacity: portfolio owner reserves no additional growth spend this cycle and assigns one bounded ten-day evidence review to compare keep, narrow, migrate or orderly retire. The stop decision reopens only if a measured, feasible cost/price path survives sensitivity and existing commitments remain protected. If no such path exists, prepare the exit decision with the retirement guardrails above.

## 9. Public portfolio evidence gap

**Actual public evidence, not a fictional business outcome.** The public engineering playbook records an owner-reported mismatch between an approved research publication revision and what a reader saw on the live site. Its [dated and pinned case](https://github.com/tatesocha/engineering-playbook/blob/29e5f881f14fe5bb4ce9c4988fcf0c70faccc169/case-studies/06-from-bug-report-to-verified-production-fix.md) reports that the reviewed source was already merged and the work needed was scoped publication rather than more code. The published case reports exact public readback matches for seven PDFs and four reproducibility downloads. It explicitly does not establish adoption, conversion, paying-customer outcomes, attributed labor or financial savings.

Separately, the public [Design Skills release](https://github.com/tatesocha/design-skills/commit/d9be8a949ed3e560d5b7f9e3b7f35a7742781bc1) records a controlled-study plan and an actual rendered pilot. Its [pinned README](https://github.com/tatesocha/design-skills/blob/d9be8a949ed3e560d5b7f9e3b7f35a7742781bc1/README.md) distinguishes executed rendering and browser checks from the broader unexecuted study and from human preference. These public records demonstrate that work occurred and report the scope verified. They do not disclose the actual cross-product resource budget or why these changes displaced other investment.

| Claim | Public evidence | PM disposition |
| --- | --- | --- |
| More source code was necessary to correct the publication | Existing source merged; the actual corrective step was publication and readback | Not supported |
| The research release matched the reviewed artifacts | Dated public case documents its measured readback | Supported within stated scope |
| The design pilot establishes human preference or commercial uplift | Pinned README explicitly limits the claim | Not established |
| Either product or capability deserved a larger share of the portfolio's capacity | Common window, actual alternatives, equivalent economics, reviewer and owner decision unavailable | HOLD |
| The work generated attributable customer revenue or engineering savings | No verified comparable financial or capacity data published | Unknown, not zero |

This is a real narrow resource-choice example (release the right artifact instead of generating another code change), **not** a verified allocation of engineering hours or dollars across the portfolio. To establish the broader case, retain an authorized private decision packet with the common decision window, actual constrained capacity, irreversible commitments, independently verified buyer/user outcome, full comparable opportunity costs, explicit displaced alternative, decision owner and recheck date. Publish only owner-approved anonymized aggregates if the evidence can support them. No private portfolio figures, customer identity, capacity choice or unverified production outcome is disclosed.

**Decision: HOLD any quantitative cross-portfolio recommendation** until comparable approved records exist. Next action: link that evidence packet in the existing authorized work item, not a parallel public ledger.

## Evidence notes

External links were checked against primary company documentation or official investor filings on 31 December 2026 UTC. They establish only the descriptive mechanism cited adjacent to each example. Public portfolio links are pinned to exact repository revisions; the case claims are bounded to the published wording, not independent access to underlying private source or customer records. No copied UI, imported licenses, external API calls, customer communication, production action or paid experiment is part of these cases.
