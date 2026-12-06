# Policy Cartridge — `AGENTS.md`

> **Layer B Policy Cartridge** mounted onto the `automated-enterprise` Governance Kernel.
> All 5 adversarial nodes (`s1`, `s2`, `consolidated-builder`, `r1`–`r3`, `j1`) and deterministic hooks dynamically read this file at runtime.

---

## 1. Mission, Market & Flywheel Thesis

- **Project Identifier**: `{{PROJECT_ID}}`
- **Target Jurisdiction & Locale**: `{{JURISDICTION_AND_LOCALE}}` (e.g., `US / en-US`, `UK / en-GB`, `SG / en-SG`, `HK / zh-HK`)
- **Primary User Persona**: `{{TARGET_PERSONA}}`
- **Three-Gear Flywheel**:
  - **Gear 1 (Zero-CAC Organic Acquisition)**: `{{GEAR_1_ACQUISITION_MECHANIC}}`
  - **Gear 2 (<= 3-Second Zero-Login Core Utility)**: `{{GEAR_2_INSTANT_UTILITY}}`
  - **Gear 3 (Give-to-Get Data Loop & Voluntary Monetization)**: `{{GEAR_3_FLYWHEEL_AND_MONETIZATION}}`

---

## 2. S2 Strategy Gate — 4D Rubric Calibration (100 Points)

- **Dimension 1 — Pain Bleeding Severity (0–25)**: Quantifiable financial loss, compliance risk, or acute time waste verified by external data.
- **Dimension 2 — 3-Second Instant Utility (0–25)**: Zero-login immediate diagnostic output on first load with default real-world sample state.
- **Dimension 3 — Data Exchange & Flywheel Liquidity (0–25)**: Natural incentive for users to contribute anonymized benchmarks in exchange for peer percentiles (`p25 / median / p75`).
- **Dimension 4 — Statutory & Zero-Custody Compliance (0–25)**: Strict compliance with Section 3 statutory red lines. **Score `0` triggers an automatic `REJECTED_BY_S2` veto.**
- **Pass Threshold**: `total_score >= 75` AND `regulatory_compliance_score > 0`.

---

## 3. Statutory, Privacy & Security Red Lines (P0 Hard Gates)

1. **Data Privacy & Local Redaction**: Strip or redact PII client-side before transmission; enforce server-side regex validation rejecting phone numbers, national IDs, email addresses, and payment card numbers.
2. **Non-Advisory Disclaimer**: Render clear statutory disclaimer stating outputs are informational benchmarks and do not constitute formal legal, tax, or financial advice.
3. **Zero Custody & Licensing Boundary**: Never hold, route, or escrow user funds; benchmark unlocking must not constitute regulated stored-value or money-service activity.
4. **Application Security Invariants**:
   - 100% parameterized database queries (`.prepare().bind()`); zero string-concatenated SQL.
   - Zero unsafe `innerHTML` with untrusted or dynamic content.
   - Zero hardcoded credentials or tokens in source control.

---

## 4. Product, Visual & Anti-Slop UX Standards (`r1-product-ux` & Maker)

- **Target Viewport**: `390x844px` mobile-first baseline.
- **First-Fold Pixel Budget**: Core preloaded sample diagnostic + primary verdict MUST render within `<= 680px` vertical height without scrolling.
- **Tactile Geometry**: Every interactive button, toggle, and input target MUST measure `>= 44x44px`.
- **Visual Direction**: High-contrast editorial / utilitarian aesthetic with tabular numerals (`font-variant-numeric: tabular-nums`). Avoid generic AI-slop purple gradients, glassmorphism clutter, or ungrounded stock illustrations.

---

## 5. Vernacular Authenticity & Channel Rules (`r2-growth-truth` & Maker)

- **Voice & Register**: Authentic local practitioner register matching `{{JURISDICTION_AND_LOCALE}}`. Keep sharp commercial clarity (`Edge_Protected = true`) whenever factually grounded.
- **Asset Hygiene**: Sanitize outbound social/growth images via `python3 scripts/strip_exif.py` to rebuild clean pixel buffers free of EXIF, XMP, and C2PA metadata.
- **Banned Clichés & Off-Register Terms**: Never use generic AI filler or cross-market slang listed in the machine-readable policy block below.

---

## 6. Machine-Readable Cartridge Policy (`enterprise-policy`)

Deterministic hooks (`scripts/hooks/stop_governance_gate.py`) and `scripts/run_workflow.py check-policy` parse the JSON block below automatically:

```json
{
  "schema_version": "1.0",
  "project_id": "{{PROJECT_ID}}",
  "jurisdiction": "{{JURISDICTION_CODE}}",
  "s2_pass_threshold": 75,
  "max_rework_rounds": 2,
  "scan_directories": ["src", "public", "functions", "content"],
  "banned_terms": [
    "delve into",
    "in today's fast-paced digital landscape",
    "seamless one-stop empowerment"
  ],
  "forbid_unsafe_inner_html": true,
  "require_parameterized_sql": true,
  "require_clean_image_metadata_dirs": ["content/images", "public/social"]
}
```
