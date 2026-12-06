---
name: automated-enterprise
description: Bootstrap the Automated Enterprise 5-node Maker-Checker governance kernel (.agents/agents, .agents/hooks.json, /run-workflow, deterministic scripts) into any workspace in 3 seconds, export the full plugin repository across VMs, and author a tailored AGENTS.md Policy Cartridge.
file_names:
  - scripts/bootstrap_enterprise.py
  - references/cartridge-architecture.md
---

# `/automated-enterprise` — Governance Kernel Bootstrapper & Cartridge Architect

Use this skill whenever the user invokes `/automated-enterprise` or asks to initialize the **Automated Enterprise** governance engine in a blank or existing project workspace (or materialize/push the `automated-enterprise` GitHub Plugin & Template Repository inside a Project-attached session).

---

## Architecture Overview (Kernel vs. Policy Cartridge)

- **Layer A — Governance Kernel (`automated-enterprise`)**: Jurisdiction-agnostic internal controls deployed into `.agents/`, `scripts/`, and `workflows/`:
  - `s1-opportunity-miner` (Macro Proposer with Phase 0 empirical retrieval & deduplication)
  - `s2-strategy-gate` (Read-Only 100-point 4D Risk Gate; `< 75` or `Compliance == 0` auto-rejected; exact human sign-off preserved in `Verbatim_Notes`)
  - `consolidated-builder` (Unified Full-Stack Maker with Phase 0 self-equipping & real-device `browser` visual loop)
  - `r1-product-ux`, `r2-growth-truth`, `r3-sec-compliance` (Physically isolated read-only Blind Red Team launched in parallel with explicit permission to report `NOISE`)
  - `j1-neutral-assessor` (Read-Only Risk Committee & Final Judge enforcing Zero Quota, `Edge_Protected = true`, Bounded Fix Cap `P0 + max 1 EV fix`, and `MAX_ROUNDS = 2` circuit breaker)
- **Layer B — Policy Cartridge (`./AGENTS.md`)**: Project-specific statutory red lines, locale/vernacular blacklists, UX pixel budgets, design tokens, and flywheel mechanics.

---

## Mode 1 — 3-Second Application Workspace Bootstrap

1. **Fetch the Bundled Self-Contained Bootstrapper**:
   - Call `get_skill_resources` with `name="automated-enterprise"` and `filenames=["scripts/bootstrap_enterprise.py", "references/cartridge-architecture.md"]`.
   - Write `bootstrap_enterprise.py` to `/tmp/bootstrap_enterprise.py`.

2. **Expand the Kernel into the Target Workspace**:
   ```bash
   python3 /tmp/bootstrap_enterprise.py \
     --target "<WORKSPACE_ROOT>" \
     --project-id "<PROJECT_ID>" \
     --jurisdiction "<JURISDICTION_CODE>"
   ```
   - Deploys `.agents/agents/*.md`, `.agents/rules/governance-kernel.md`, `.agents/skills/run-workflow/SKILL.md`, `.agents/hooks.json`, `scripts/hooks/*.py`, `scripts/run_workflow.py`, `scripts/strip_exif.py`, `workflows/enterprise-pipeline.md`, `pipeline/`, and starter `./AGENTS.md` (preserving any pre-existing `./AGENTS.md` unless `--force-cartridge` is passed).

3. **Tailor `./AGENTS.md` & Verify**:
   - Customize `./AGENTS.md` following `references/cartridge-architecture.md`, then verify:
     ```bash
     python3 scripts/run_workflow.py check-policy
     python3 scripts/run_workflow.py status
     ```

---

## Mode 2 — Materialize & Push `automated-enterprise` GitHub Plugin/Template Repo

Inside an Antigravity **Project** conversation (where `create_github_repository` has permission to provision and attach GitHub repositories), reconstruct the complete 43-file `automated-enterprise` repository byte-for-byte in `< 0.2s`:

```bash
python3 /tmp/bootstrap_enterprise.py --export-plugin-repo /home/antigravity/automated-enterprise
python3 /home/antigravity/automated-enterprise/scripts/validate_plugin.py
```

Then call `create_github_repository(name="automated-enterprise", private=false)` and push `main` to `origin`.
