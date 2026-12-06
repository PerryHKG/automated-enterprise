# Automated Enterprise (`automated-enterprise`)

[![License: MIT](https://img.shields.io/badge/License-MIT-amber.svg)](LICENSE)
[![Antigravity Plugin Schema](https://img.shields.io/badge/Antigravity-Plugin%20v1-111315)](plugin.json)

**Financial-grade Maker-Checker governance kernel for autonomous multi-agent software & growth pipelines.**

Most multi-agent frameworks fail in production because they partition agents by corporate HR job titles (`PM`, `Frontend`, `Backend`, `Copywriter`), multiplying context-handoff loss while creating sycophantic echo chambers or endless nitpick loops.

**Automated Enterprise** applies Tier-1 institutional risk governance—**separation of duties, adversarial conflict-of-interest partitioning, blind parallel auditing, bounded rework caps, and deterministic circuit breakers**—decoupled into a reusable **Governance Kernel (Layer A)** and pluggable **`AGENTS.md` Policy Cartridges (Layer B)**.

---

## Dual-Layer Architecture: Kernel vs. Policy Cartridge

```mermaid
flowchart TB
    subgraph LayerB["Layer B — Pluggable Policy Cartridge (./AGENTS.md)"]
        direction LR
        C1["Jurisdiction & Statutes<br/>(US / UK / SG / HK / Global)"]
        C2["UX & Anti-Slop Tokens<br/>(390x844px, <=680px Fold, >=44px Targets)"]
        C3["Vernacular & Channel Rules<br/>(Authentic Register + Banned Clichés)"]
        C4["Machine-Readable Policy<br/>(SQL / XSS / EXIF / Term Guards)"]
    end

    subgraph LayerA["Layer A — Automated Enterprise Governance Kernel"]
        direction TB
        S1["1. s1-opportunity-miner<br/>Macro Proposer + Phase 0 Empirical Retrieval"]
        S2{"2. s2-strategy-gate<br/>Read-Only 4D 100-pt Risk Gate"}
        EXEC["Human Decision-Maker<br/>3-Bullet Brief -> 100% Verbatim_Notes"]
        MAKER["3. consolidated-builder<br/>Unified Full-Stack Maker + Browser Visual Loop"]
        subgraph BLIND["4. Physically Isolated Blind Red Team (Read-Only, Parallel)"]
            R1["r1-product-ux"]
            R2["r2-growth-truth"]
            R3["r3-sec-compliance"]
        end
        J1{"5. j1-neutral-assessor<br/>Cold-Start Risk Committee & Final Judge"}
        REL(["PASS_TO_RELEASE"])
        DROP(["REJECTED_BY_S2<br/>Silent Filter"])
        ESC(["ESCALATE_DECISION_MAKER<br/>Circuit Breaker (Round == 2)"])
    end

    LayerB ==> LayerA
    S1 --> S2
    S2 -- "< 75 or Compliance == 0" --> DROP
    S2 -- ">= 75 & Compliant" --> EXEC
    EXEC -- "Verbatim_Notes Locked" --> MAKER
    MAKER --> R1 & R2 & R3
    R1 & R2 & R3 -- "Findings or NOISE" --> J1
    J1 -- "P0 == 0 & EV == NONE" --> REL
    J1 -- "Validated P0 + Max 1 Top-EV Fix (Round < 2)" --> MAKER
    J1 -- "Unresolved P0 at Round == 2" --> ESC
```

---

## The 5-Node Adversarial Topology

| Node | Agent Identifier | File Mutation | Core Mandate & Structural Safeguards |
| :--- | :--- | :---: | :--- |
| **1. Macro Proposer** | [`s1-opportunity-miner`](agents/s1-opportunity-miner.md) | `pipeline/` only | **Phase 0 Pre-Flight Self-Equipping**: Retrieves real external market/complaint data and deduplicates `pipeline/` before drafting. Zero synthetic pain points. |
| **2. 4D Risk Gate** | [`s2-strategy-gate`](agents/s2-strategy-gate.md) | **Read-Only** | Scores `Pain (25) + 3s Instant Utility (25) + Flywheel Liquidity (25) + Compliance (25)`. Auto-filters `< 75` or `Compliance == 0` (`REJECTED_BY_S2`); condenses promotions to 3 bullets and locks human replies verbatim into `Verbatim_Notes`. |
| **3. Unified Maker** | [`consolidated-builder`](agents/consolidated-builder.md) | **Full Write** | Merges frontend, backend, data, and distribution assets into one cohesive context. Runs Phase 0 self-equipping, `strip_exif.py` pixel sanitization, and a live `browser` subagent visual loop. |
| **4. Blind Red Team** | [`r1-product-ux`](agents/r1-product-ux.md)<br/>[`r2-growth-truth`](agents/r2-growth-truth.md)<br/>[`r3-sec-compliance`](agents/r3-sec-compliance.md) | **Read-Only** | Invoked concurrently in 3 isolated cold-start contexts with zero cross-visibility. Explicitly granted **Permission to Report `NOISE`** (zero mandatory rejection quota). |
| **5. Final Judge** | [`j1-neutral-assessor`](agents/j1-neutral-assessor.md) | **Read-Only** | Cold-verifies R1–R3 claims directly against source code and `./AGENTS.md` under the **Four Iron Laws**. |

---

## J1 Risk Committee — The Four Iron Laws

1. **Zero Mandatory Rejection Quota**: When `validated_p0_list` is empty and no high-EV fix clears the bar, `j1-neutral-assessor` issues `PASS_TO_RELEASE` immediately—even on Round 0. False P0 nitpicks are downgraded and dismissed; under-classified security/statutory P0s are upgraded.
2. **Commercial & Narrative Edge Protection (`Edge_Protected = true`)**: Whenever copy or product positioning is factually accurate and respects `./AGENTS.md` statutory red lines, J1 vetoes any reviewer attempt to sandpaper sharp, memorable practitioner voice into bland corporate prose.
3. **Bounded Fix Cap (`validated_p0_list` + `single_top1_ev_fix`)**: Rework rounds assign **only** empirically verified `P0` blockers plus at most **one (1)** highest-expected-value (`Impact ÷ Risk`) `P1/P2` improvement across all of R1–R3 (`"NONE"` if none qualifies). Everything else is routed to `dismissed_ids`.
4. **Two-Round Rework Circuit Breaker (`MAX_ROUNDS = 2`)**: If any unresolved `P0` remains after Round 2, `REWORK_REQUIRED` is deterministically blocked by [`scripts/run_workflow.py`](scripts/run_workflow.py) in favor of `ESCALATE_DECISION_MAKER`, halting runaway compute loops.

---

## Deterministic Enforcement & Tooling

- **[`hooks.json`](hooks.json) & [`scripts/hooks/`](scripts/hooks/)**: Antigravity-native lifecycle hooks (`SessionStart`, `PreToolUse`, and `Stop`). All hooks exit `0` and emit structured JSON—blocking premature completion during active Maker-Checker builds (`{"decision": "continue", "reason": "..."}`) while passing cleanly (`{}`) when awaiting human decisions (`AWAITING_DECISION_MAKER`) or after `PASS_TO_RELEASE`.
- **[`scripts/run_workflow.py`](scripts/run_workflow.py)**: Zero-dependency Python 3 state-machine CLI validating S2 4D scores, `Verbatim_Notes` SHA-256 integrity, Red Team `NOISE` payloads, J1's Four Iron Laws, and `./AGENTS.md` static/metadata policies.
- **[`scripts/strip_exif.py`](scripts/strip_exif.py)**: Deterministic asset metadata scrubber rebuilding clean `.jpg`/`.png` pixel buffers (via Pillow with a pure-Python binary chunk stripper fallback) and verifying zero EXIF, XMP, IPTC, or C2PA residue (`--verify`).
- **[`scripts/bootstrap_enterprise.py`](scripts/bootstrap_enterprise.py)**: Self-contained 36 KB zero-dependency installer that expands the full `.agents/` kernel, hooks, workflows, and starter `AGENTS.md` Policy Cartridge into any blank workspace in under 3 seconds.

---

## Three Ways to Install & Use

### Track 1 — GitHub Template Repository
Click **Use this template** on GitHub to create a new repository pre-configured with `.agents/`, `scripts/`, `workflows/`, and `hooks.json`, then customize `./AGENTS.md` from [`templates/AGENTS.cartridge.template.md`](templates/AGENTS.cartridge.template.md).

### Track 2 — Antigravity Plugin / Remote Project Resource
Attach `PerryHKG/automated-enterprise` in Antigravity Project Resources or install via CLI:
```bash
agy plugin install PerryHKG/automated-enterprise
```

### Track 3 — Account-Global `/automated-enterprise` Bootstrap Skill
Invoke `/automated-enterprise` inside any blank Cloud Remote Agent or local workspace, or run directly:
```bash
python3 scripts/bootstrap_enterprise.py \
  --target /path/to/new-project \
  --project-id my-product \
  --jurisdiction US
```

---

## Recommended Compute Allocation

| Workload | Recommended Tier | Rationale |
| :--- | :--- | :--- |
| Multi-file orchestration & Maker execution | **Planner (High Reasoning) + High-Throughput Executor** | Balances architectural coherence across full-stack code with rapid iterative verification. |
| `s1` ideation, `s2` 4D gating, high-taste editorial UI/copy, & `j1` adjudication | **Frontier Deep-Reasoning Tier** | Prevents generic "AI Slop" aesthetics and ensures nuanced statutory & expected-value judgment. |
| Live viewport & tactile geometry verification | **Built-in `browser` Subagent (`flash`)** | Fast visual DOM inspection (`390x844px`, `<= 680px` fold, `>= 44x44px` hit targets). |

---

## Verification

```bash
python3 scripts/validate_plugin.py
python3 -m unittest discover -s tests -v
```

## License

Released under the [MIT License](LICENSE).
