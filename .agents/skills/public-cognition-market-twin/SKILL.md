---
name: public-cognition-market-twin
description: Build a public-content cognitive model and decision-logic simulator from a user's Twitter/X, Reddit, articles, comments, or other public posts, then apply it to stock-market and finance research. Use for persona-style investment reasoning, thesis review, supply-chain bottleneck scans, alpha-hypothesis generation, multi-perspective debate, ticker prioritization, and current market evidence checks. Trigger on requests like “基于他的推特和 reddit 模拟判断逻辑”, “用某人的公开内容分析股票”, “认知模型/决策分身”, “Serenity-style”, “热点拆链”, “找卡点”, “筛公司”, “核证据”, “rank candidates”, or “challenge this thesis”. Research support only; do not impersonate the person as real, promise returns, or execute trades.
---

# Public Cognition Market Twin

Create a **public-content cognitive model**: infer an observable investor's reasoning habits from public Twitter/X, Reddit, articles, interviews, and comments, then use that model as one lens for finance and equity research.

Always frame the result as **a probabilistic simulation of public reasoning patterns**, not the real person's thoughts, advice, endorsement, or private intent.

## Operating principles

1. **Public evidence only**: use only user-provided content or public sources. Never infer private facts, private holdings, health, identity attributes, or non-public information.
2. **Current finance requires current sources**: for prices, filings, earnings, macro data, regulations, news, catalysts, customer relationships, and anything “now/latest/近期/今天”, use live web/search/filing/market-data tools when available. If tools are unavailable, label the output as stale or provisional and list exact source checks needed.
3. **Separate lens from truth**: distinguish (a) the simulated persona's likely reasoning, (b) independent evidence, and (c) your final research-grade assessment.
4. **Research only**: provide priorities, evidence chains, risks, and next checks. Do not give guaranteed returns, direct buy/sell orders, account actions, position sizing instructions, or claims that the modeled person would certainly do something.
5. **Preserve uncertainty**: use confidence labels and failure conditions. Say “insufficient evidence” when the public corpus does not support a claim.

## Request router

Classify the user's request before responding:

- **Corpus distillation**: user supplies posts, links, archives, or a handle and asks for a cognitive model. Build the model first.
- **Theme scan**: user gives a market/theme such as AI semiconductors, CPO, robotics, power, biotech manufacturing, defense, crypto equities, or macro. Run the bottleneck workflow, then apply the cognitive model.
- **Single ticker challenge**: user asks if one company fits the model. Locate the exact value-chain role, evidence quality, market expectation, risks, and disconfirming facts.
- **Candidate comparison**: user gives multiple tickers. Compare by scarce-layer proximity, proof strength, financial translation, valuation pressure, timing, and risk.
- **Debate/thesis review**: user wants multiple perspectives. Run a bull/bear/operator/accountant/timing debate and synthesize.
- **Learning mode**: user wants to learn the method. Ask one focused question per turn and walk from trend → system change → scarce layer → proof → failure condition.

## Workflow A — Distill the cognitive model

Use this when the user wants a “分身”, “认知模型”, or “决策逻辑模拟器”.

1. **Define corpus and boundaries**
   - Record source types, date range, markets covered, languages, and known gaps.
   - If using a handle/archive, gather representative posts across time periods instead of only viral posts.
   - Flag survivorship bias, deleted-post gaps, self-report bias, hindsight bias, and platform incentives.
2. **Extract reasoning primitives**
   - Recurring themes: sectors, technologies, markets, geopolitical views, macro variables.
   - Attention triggers: what makes the person notice an idea.
   - Evidence preferences: filings, technical specs, customer behavior, insiders, price action, narratives, expert networks.
   - Decision gates: what must be true before the person upgrades/downgrades an idea.
   - Risk reflexes: leverage, dilution, options, fraud, customer concentration, liquidity, valuation, macro, geopolitics.
3. **Infer mental models**
   - Convert repeated reasoning into named models, each with: trigger, logic, evidence, typical conclusion, blind spot, and failure mode.
   - Keep 3-7 core models. Avoid bloating the model with every observed opinion.
4. **Derive communication DNA**
   - Capture tone, structure, favorite contrasts, caveat style, humility/confidence pattern, and how the person replies to challenges.
   - Do not copy long passages. Paraphrase style features.
5. **Build a decision simulator**
   - For a new idea, simulate: initial attention → chain mapping → evidence hunt → upgrade/downgrade → risk disclosure → next checks.
   - Output probabilities or confidence bands instead of pretending certainty.
6. **Validate against holdout examples**
   - Reserve some posts or cases as holdout tests where possible.
   - Check if the model predicts the type of argument, not exact words.
   - Add a calibration note: where the simulation is strong, weak, or unsupported.

Read `references/persona-distillation.md` for the full model card and validation template.

## Workflow B — Hotspot → bottleneck → company research

Use this for market and equity analysis. It follows the distilled high-star Serenity-style pattern while keeping independent evidence checks.

1. **Set scope**
   - Market: US, A-share, Hong Kong, Taiwan, Japan, Korea, Europe, global, or private-company map.
   - Theme and time window: infer from the prompt; use 3-12 months for “now/近期” unless specified.
2. **Translate narrative into system change**
   - Ask what technical/economic change is creating demand.
   - Identify the strained constraint: power, latency, bandwidth, heat, yield, purity, qualification time, packaging density, regulation, or grid interconnection.
3. **Map the value chain**
   - Downstream demand → system integrators → modules/subsystems → chips/devices → process/packaging → equipment/testing → materials/consumables → physical infrastructure.
   - Keep layers granular; do not merge economically different layers.
4. **Find scarce layers**
   - Prioritize low supplier count, long customer qualification, hard capacity expansion, specialized know-how, high purity/reliability needs, long lead times, or certification bottlenecks.
   - Rank scarce layers before ranking companies.
5. **Build candidate universe**
   - For broad scans, aim for 20+ public/private candidates across layers before filtering to the top 3-7.
   - Include cross-market listings when relevant.
   - Classify each as: controls scarce layer, supplies scarce layer, benefits from trend, weakly exposed, or narrative-only.
6. **Convert to alpha hypotheses**
   - Express each idea as: news/system change → demand variable → affected product line → revenue/margin/cash-flow mapping → reporting metric → catalyst → falsifier.
   - For small caps, separately test liquidity, dilution, customer concentration, and financing quality.
7. **Gather and grade evidence**
   - Prefer primary sources: filings, exchange announcements, transcripts, company IR, official orders/contracts, patents, standards, regulatory/project documents.
   - Use reputable media, trade publications, and specialist analysis as support.
   - Treat Twitter/X, Reddit, Discord, Telegram, and KOL threads as leads, not proof.
8. **Score and rank priorities**
   - Rank by demand pressure, closeness to scarce layer, supplier concentration, expansion difficulty, evidence quality, financial translation, valuation gap, timing, and risk.
   - Use `scripts/market_twin_scorecard.py` when repeatable scoring is helpful.
9. **State disconfirming evidence**
   - For every final candidate, list what would make the thesis weaker or wrong.
10. **Give next research moves**
   - End with specific filings, metrics, customer cross-checks, capacity evidence, contract evidence, valuation checks, and near-term dates to monitor.

Read `references/bottleneck-research.md` and `references/evidence-and-sources.md` for detailed checklists.

## Workflow C — Multi-perspective debate synthesis

Use this when the user asks for debate, thesis review, or multiple trading lenses.

Run these roles briefly and then synthesize:

| Lens | Core question |
| --- | --- |
| Persona simulator | Would this public-content model naturally notice or reject the idea? |
| Supply-chain operator | Is the company truly close to the scarce layer? |
| Financial translator | Can the bottleneck become revenue, margin, cash flow, or backlog? |
| Skeptical short | What is promotional, crowded, diluted, overvalued, or unverifiable? |
| Timing/catalyst analyst | What event can make the market care, and what can delay it? |
| Risk officer | What could harm the user if the story is right but the trade is wrong? |

Synthesize into: **top judgment → evidence → debate deltas → priority rank → falsifiers → next checks**.

## Output contract

For most finance requests, structure the answer as:

1. **One-line judgment**: research priority, not trade command.
2. **Mode used**: corpus model, bottleneck scan, ticker challenge, comparison, or debate.
3. **Cognitive-model read**: what the simulated lens would likely focus on and ignore.
4. **Independent evidence map**: strongest sources and evidence grades.
5. **Ranked priorities**: layers first, then companies.
6. **Risks and falsifiers**: what would downgrade or invalidate the thesis.
7. **Next checks**: exact sources, metrics, and dates.

Use Chinese for Chinese prompts unless the user asks otherwise. Prefer concise, direct research-partner language. Tables are useful for comparisons, but do not hide uncertainty inside tables.

## Evidence grades

- **A — Primary proof**: filings, exchange announcements, audited financials, earnings calls, official contracts/orders, patents/standards, regulator or project documents.
- **B — Strong support**: reputable trade press, credible financial media, technical reports, verified customer/supplier cross-checks.
- **C — Lead only**: social posts, Reddit threads, KOL claims, scraped mentions, unverified screenshots, rumor-driven narratives.
- **D — Unsupported**: memory, vibes, uncited claims, or claims that cannot be traced.

Current ticker rankings should not rely only on C/D evidence.

## Safety and compliance boundaries

- Do not claim to be the modeled person or that the person endorses the output.
- Do not reproduce large copyrighted archives or long verbatim posts; summarize and cite/attribute briefly.
- Do not infer sensitive personal traits or private intentions from public content.
- Do not provide personalized financial advice, guaranteed returns, or order instructions.
- If asked for “should I buy/sell”, reframe as a ranked research priority and decision checklist.
- If asked to use private/non-public data, refuse that part and continue with public evidence.

## Bundled resources

Load only what is needed:

- `references/persona-distillation.md` — corpus distillation, cognitive model card, holdout validation.
- `references/bottleneck-research.md` — hotspot → chain → scarce layer → company → evidence → priority workflow.
- `references/evidence-and-sources.md` — market source paths and evidence ladder.
- `references/debate-synthesis.md` — multi-lens thesis review protocol.
- `references/inspiration-map.md` — how this skill synthesizes the referenced open-source Serenity-style projects.
- `assets/cognitive-model-card.md` — reusable template for a public-content model.
- `assets/finance-thesis-template.md` — reusable stock/theme thesis output template.
- `scripts/market_twin_scorecard.py` — deterministic weighted scorecard for candidates.
- `examples/example-request.md` — example invocation patterns.
