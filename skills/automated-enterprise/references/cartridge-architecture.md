# Designing an `AGENTS.md` Policy Cartridge

An **Automated Enterprise Policy Cartridge** (`./AGENTS.md`) cleanly separates **jurisdiction-specific business & legal rules** (Layer B) from the **universal Maker-Checker governance kernel** (Layer A).

---

## Required Cartridge Sections

1. **Market, Persona & Three-Gear Flywheel**:
   - **Gear 1 (Organic Acquisition)**: Zero-CAC hook format, image dimensions, channel constraints (e.g., zero links in primary hook post, delayed reply link), and metadata sanitization requirement (`scripts/strip_exif.py`).
   - **Gear 2 (<= 3-Second Instant Utility)**: Zero-login mobile viewport (`390x844px`), preloaded realistic case, and above-the-fold verdict (`<= 680px`).
   - **Gear 3 (Give-to-Get Benchmark Loop & Voluntary Support)**: Client-side PII redaction (`<canvas>` with `touch-action: none` or local scrubber) unlocking peer percentiles (`p25 / median / p75`), strictly decoupled from any optional voluntary tip jar.

2. **Statutory, Privacy & Zero-Custody Red Lines (`r3-sec-compliance`)**:
   - Enumerate exact local statutes/regulations governing data privacy, unlicensed legal/financial advice disclaimers, stored-value / money-transmission boundaries, and database security (`.prepare().bind()` SQL parameterization, zero unsafe `innerHTML`).

3. **Visual & Anti-Slop Tokens (`r1-product-ux`)**:
   - Specify exact hex palette, border/shadow geometry, typography stack (`tabular-nums`), first-fold pixel budget (`<= 680px`), and minimum hit-target geometry (`>= 44x44px`).

4. **Vernacular Register & Blacklist (`r2-growth-truth`)**:
   - Define authentic practitioner tone and list off-register clichés or cross-market slang inside the `banned_terms` array so both `r2-growth-truth` and `stop_governance_gate.py` enforce them automatically.

5. **Machine-Readable `enterprise-policy` JSON Block**:
   - Keep a valid fenced `json` block containing `"schema_version": "1.0"` at the bottom of `./AGENTS.md` so `python3 scripts/run_workflow.py check-policy` and `Stop` hooks enforce deterministic checks on every turn.
