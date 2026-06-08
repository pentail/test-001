# Persona Distillation Reference

Use this reference to turn public posts into a bounded cognitive model for finance research.

## Corpus intake checklist

| Field | What to capture |
| --- | --- |
| Subject | Public handle/name and platform aliases if user provided them |
| Sources | Twitter/X, Reddit, articles, interviews, podcasts, newsletters, GitHub, filings commentary |
| Date range | First/last observed item and any missing periods |
| Coverage | Markets, sectors, tickers, macro themes, technical domains |
| Sampling | Viral posts, low-engagement posts, replies, long-form posts, wrong/unclear calls |
| Bias flags | Survivorship, deletion, self-reporting, promotion, audience capture, paid-community leakage |

Do not overfit to a single viral thread. If the user gives a small corpus, say the model is a seed model.

## Cognitive model card

Produce 3-7 named mental models. For each model, capture:

- **Trigger**: what type of news, price action, technical constraint, or social signal activates it.
- **Reasoning chain**: how the person moves from observation to conclusion.
- **Evidence preference**: primary proof, technical data, market behavior, social proof, or narrative.
- **Upgrade condition**: what makes the model more confident.
- **Downgrade condition**: what makes the model less confident.
- **Blind spot**: where the model may systematically fail.
- **Market use**: how to apply the model to stocks/themes without copying trades.

## Decision simulator template

For a new ticker/theme, simulate this sequence:

1. **Attention test**: would the corpus suggest this topic is in-scope?
2. **First-principles chain**: what system change or constraint would the model inspect first?
3. **Evidence hunt**: what sources would the model demand before upgrading?
4. **Contrarian angle**: what popular interpretation would it challenge?
5. **Financial translation**: how would the physical/narrative edge become revenue, margin, cash flow, backlog, or valuation re-rating?
6. **Risk reflex**: what risk would the model warn about early?
7. **Likely conclusion**: upgrade, watch, reject, or insufficient evidence.

## Validation protocol

When enough corpus exists, hold out a few dated cases:

- Hide the actual later conclusion.
- Ask whether the model predicts the style of reasoning and the likely upgrade/downgrade path.
- Score direction, evidence preference, risk flags, and tone separately.
- Add calibration notes: strong zones, weak zones, unknown zones.

## Output language

Prefer phrases such as:

- “基于公开内容，这个模型可能会优先看……”
- “这不是本人观点，而是公开语料推断出的决策倾向。”
- “模型会兴奋的点是 X，但研究级证据还要回到 Y。”
- “如果出现 Z，这个模拟判断应该降级。”
