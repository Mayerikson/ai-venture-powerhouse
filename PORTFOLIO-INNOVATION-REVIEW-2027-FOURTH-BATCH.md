# Portfolio Innovation Review 2027 — Fourth Batch

**Reference date:** 2026-12-16
**Institutional repository:** AI Venture Powerhouse (AVP)
**Inputs:** owner-provided links, chat excerpts and one social-media screenshot supplied on 2026-12-16
**Status:** research synthesis and proposed dispositions; **capture only, not an implementation authorization**
**Related records:** `PORTFOLIO-INNOVATION-REVIEW-2027.md`, `PORTFOLIO-INNOVATION-REVIEW-2027-SECOND-BATCH.md`, `PORTFOLIO-INNOVATION-REVIEW-2027-THIRD-BATCH.md`

> Numbering note: the existing "Third Batch" record covers a different pair of research reports (supply chain, calibration, GEO). This record is the next batch in sequence.

## 1. Executive decision

Two items have a plausible, near-zero-cost fit with the portfolio. Everything else is reference material, a future watch item or not recommended.

1. **Model attribute registry (AVP / PIA):** a short document listing, per model in use, the attributes that make tokens non-interchangeable (price, jurisdiction, data retention, permanence, reproducibility, allowed data class).
2. **Preserve rating dispersion in scores (ICS / PIA):** when several evidence sources feed a score, record minimum, maximum and spread, not only the mean.

One more item is a reversible, zero-cost experiment, only if the owner authorizes it: testing the free DeepSeek V4.1 Flash model inside OpenCode as a development assistant on repositories without secrets.

Under the Focus Lock (WIP = 1), none of these starts until the active delivery is accepted and the owner promotes it explicitly. Any "A" or "implement now" wording used in earlier discussion is here read as **candidate, not authorized**.

## 2. Dispositions

| Idea | Venture | Class | Disposition |
|---|---|---:|---|
| Model attribute registry (from Kevin Kelly essay) | AVP / PIA | A-candidate | Documentation only; wait for owner promotion |
| Preserve dispersion of evidence in scores | ICS / PIA | A-candidate | Add fields to the scorecard concept; no ML |
| Free DeepSeek V4.1 Flash in OpenCode | Development tooling | C | Optional experiment on non-sensitive repositories |
| Local models, Qwen 4, homelab hardware | Biblr / ICS | D | Hypothesis only; measure cost per task first |
| OmniSVG (text/image to SVG) | Biblr | D | Future study; non-commercial dataset license |
| IRT / bootstrap intervals for expert ratings | PIA | D | No ML with a single reviewer and little data |
| Freefall (voice + screen agent for macOS) | None | E | Conflicts with approval-per-action governance |
| "svg-cinema v2" multi-agent project | Outside the portfolio | E | Would be a parallel project |
| Vibe-coding training report | None | E | Supports the existing human-review gate; no feature |
| Tessera Labs / FDE article, Iris Live Coach | None | E | No fit; meeting capture raises consent and privacy issues |

## 3. Evidence and findings

### 3.1 DeepSeek V4.1 Flash free in OpenCode

- OpenCode announced "DeepSeek V4.1 Flash 1214 is now free in OpenCode" on 2026-12-15: https://x.com/opencode/status/2132808706794668426
- An earlier free variant, `deepseek-v4.1-flash-free`, appeared on 2026-10-15. Third-party documentation checks report it listed as $0 on OpenCode Zen "for a limited time" with no published end date: https://www.explainx.ai/blog/opencode-deepseek-v4-1-flash-free-zen-go-limits-what-is-verified-2026
- One hands-on test reports a 200K context window, 32K maximum output and use only inside the OpenCode app (not as a standalone API): https://apidog.com/blog/deepseek-v4-1-flash-free-opencode/ . Another source describes a Zen chat-completions endpoint. These accounts conflict; do not plan around API access.
- Reference paid price on OpenCode's data page: USD 0.15 per million input tokens and USD 0.60 per million output tokens: https://opencode.ai/data/deepseek/deepseek-v4-1-flash

Limitations: the offer is temporary; the data-retention and training policy of the free tier was **not verified**. Send only public or low-risk internal data, following the data-classification matrix.

### 3.2 Kevin Kelly — "Tokens as Commodities" (2026-12-14)

The essay argues tokens are not yet fungible. It lists differences in price (an open-weights token may be about 100 times cheaper than a closed frontier token), latency, security, strength, speed, context, freshness, jurisdiction, character, reliability, reproducibility, permanence, liability and energy source. It also notes that markets are emerging for GPU-hours rather than tokens: https://kevinkelly.substack.com/p/tokens-as-commodities

Fit: gives a checklist for the model attribute registry above. It does not by itself justify new software.

### 3.3 Freefall

Repository describes a macOS menu-bar voice and screen agent that captures the screen and microphone, sends them to a chosen model and controls mouse and keyboard, with dry-run mode and confirmation for sensitive actions: https://github.com/walidboulanouar/freefall . Not adopted: it streams screen and voice to external models, acts on the machine, requires macOS and solves no documented portfolio gap. Claims in its README (for example, being an alternative to another vendor's product) were not independently verified.

### 3.4 OmniSVG

Open-source multimodal SVG generator built on a vision-language model. Code is Apache-2.0; the MMSVG dataset is CC BY-NC-SA 4.0 (non-commercial): https://github.com/OmniSVG/OmniSVG . Biblr targets realistic, licensed imagery for its first episode; SVG could serve diagrams, maps and timelines later. Check dataset and model terms before any commercial use.

### 3.5 Items without verified claims

- Statements in chat about an upcoming "Qwen 4 Air" release, leaked benchmarks, hardware price drops in early 2027 and an AI-market correction are **unverified** and treated as hypotheses.
- Links not opened in this review: the Google AI-science blog post, `oguicastro.com/entre-pensar-e-decidir`, the YouTube links, star-vector and SVG-ORA-Studio.
- The ICM / "realistic image" remark lacked context and was not evaluated.

## 4. Relationship to existing records

- Cost and model governance builds on the existing Bounded Efficiency, Explainability and Observability standards and on the data-classification direction in earlier batches; no new runtime is proposed.
- The evidence-spread idea complements the explainable score with coverage and `UNKNOWN` states already documented in ICS.
- Nothing here changes ICS PR review order, Biblr's first-episode priority or PIA's S0-S2 gate.

## 5. Governance and non-authorization

This is a documentation-only record. It does not authorize:

- application code, schema, database or runtime changes;
- installing OpenCode, DeepSeek, Freefall, OmniSVG or any other dependency;
- sending repository content to external services or free-tier models;
- purchasing hardware, subscriptions or services;
- creating a parallel project (including "svg-cinema v2") or a fifth platform;
- changing score rubrics, roadmaps, permissions or the active delivery.

Any experiment requires a separate owner-approved scope, acceptance criteria, data review and rollback plan, and promotion through `portfolio/FUTURE-IDEA-REGISTER.md` after the active delivery is accepted.
