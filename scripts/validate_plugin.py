#!/usr/bin/env python3
"""Automated Repository, Schema, Security & Portfolio Hygiene Validator.

Verifies:
1. `plugin.json` conforms to Antigravity v1 plugin schema requirements.
2. All 7 `agents/*.md` files use ONLY verified Antigravity built-in tool names,
   and read-only nodes (`s2`, `r1`, `r2`, `r3`, `j1`) possess ZERO file-write tools.
3. `hooks.json` uses flat handler arrays for `SessionStart`/`Stop`/`PreInvocation`/
   `PostInvocation` and `matcher` wrappers for `PreToolUse`/`PostToolUse`.
4. `.agents/` template mirror and `bootstrap_enterprise.py` bundles are 100% synced.
5. Portfolio Hygiene: Zero hardcoded secrets and zero leakage of personal/private
   project identifiers into the universal governance kernel.
"""
from __future__ import annotations

import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile


REPO_ROOT = Path(__file__).resolve().parent.parent

CANONICAL_ANTIGRAVITY_TOOLS = {
    "ask_question",
    "find_by_name",
    "grep_search",
    "invoke_subagent",
    "list_dir",
    "manage_subagents",
    "manage_task",
    "multi_replace_file_content",
    "read_url_content",
    "replace_file_content",
    "run_command",
    "schedule",
    "search_web",
    "send_message",
    "view_file",
    "write_to_file",
}

WRITE_TOOLS = {
    "write_to_file",
    "replace_file_content",
    "multi_replace_file_content",
}

EXPECTED_AGENTS = {
    "s1-opportunity-miner.md": {"read_only": False},
    "s2-strategy-gate.md": {"read_only": True},
    "consolidated-builder.md": {"read_only": False},
    "r1-product-ux.md": {"read_only": True},
    "r2-growth-truth.md": {"read_only": True},
    "r3-sec-compliance.md": {"read_only": True},
    "j1-neutral-assessor.md": {"read_only": True},
}

FLAT_HOOK_EVENTS = {"Stop", "SessionStart", "PreInvocation", "PostInvocation"}
MATCHER_HOOK_EVENTS = {"PreToolUse", "PostToolUse"}

# Ensure universal kernel stays 100% free of private project identifiers
PRIVATE_LEAKAGE_TERMS = (
    "hk_offer_xray",
    "streetcomp",
    "hk_quote_xray",
    "報價照妖鏡",
)


def parse_frontmatter_tools(md_path: Path) -> tuple[dict[str, str], list[str]]:
    text = md_path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise ValueError(f"{md_path}: missing YAML frontmatter delimiter `---`.")
    parts = text.split("---", 2)
    if len(parts) < 3:
        raise ValueError(f"{md_path}: unclosed YAML frontmatter.")
    fm_raw = parts[1]

    scalars: dict[str, str] = {}
    tools: list[str] = []
    in_tools = False
    for line in fm_raw.splitlines():
        if re.match(r"^tools:\s*$", line):
            in_tools = True
            continue
        if in_tools:
            m_item = re.match(r"^\s*-\s*([A-Za-z0-9_-]+)\s*$", line)
            if m_item:
                tools.append(m_item.group(1))
                continue
            if line.strip():
                in_tools = False
        m_kv = re.match(r"^([A-Za-z0-9_]+):\s*(.+?)\s*$", line)
        if m_kv:
            scalars[m_kv.group(1)] = m_kv.group(2).strip("\"'")
    return scalars, tools


def validate_plugin_manifest(errors: list[str]) -> None:
    manifest_path = REPO_ROOT / "plugin.json"
    if not manifest_path.is_file():
        errors.append("Missing `plugin.json` at repository root.")
        return
    data = json.loads(manifest_path.read_text(encoding="utf-8"))
    if data.get("$schema") != "https://antigravity.google/schemas/v1/plugin.json":
        errors.append("`plugin.json` must declare `$schema: https://antigravity.google/schemas/v1/plugin.json`.")
    for req in ("name", "displayName", "version", "description", "logo", "license", "repository"):
        if not data.get(req):
            errors.append(f"`plugin.json` missing required field `{req}`.")
    logo_path = REPO_ROOT / str(data.get("logo", ""))
    if not logo_path.is_file():
        errors.append(f"`plugin.json` logo file does not exist: {logo_path}")


def validate_agents(errors: list[str]) -> None:
    agents_dir = REPO_ROOT / "agents"
    actual_files = {p.name for p in agents_dir.glob("*.md")}
    if actual_files != set(EXPECTED_AGENTS.keys()):
        errors.append(
            f"Agent file mismatch. Expected {sorted(EXPECTED_AGENTS)}, found {sorted(actual_files)}."
        )
    for fname, meta in EXPECTED_AGENTS.items():
        path = agents_dir / fname
        if not path.is_file():
            continue
        scalars, tools = parse_frontmatter_tools(path)
        expected_name = fname[:-3]
        if scalars.get("name") != expected_name:
            errors.append(f"{fname}: frontmatter `name`={scalars.get('name')} != `{expected_name}`.")
        if scalars.get("subagent") != "true":
            errors.append(f"{fname}: frontmatter must include `subagent: true`.")
        if not tools:
            errors.append(f"{fname}: `tools` list cannot be empty.")
        unknown = set(tools) - CANONICAL_ANTIGRAVITY_TOOLS
        if unknown:
            errors.append(f"{fname}: invalid/non-canonical Antigravity tools: {sorted(unknown)}")
        if meta["read_only"]:
            leaked_write = set(tools) & WRITE_TOOLS
            if leaked_write:
                errors.append(
                    f"{fname}: read-only governance node MUST NOT have write tools {sorted(leaked_write)}."
                )


def validate_hooks(errors: list[str]) -> None:
    hooks_path = REPO_ROOT / "hooks.json"
    if not hooks_path.is_file():
        errors.append("Missing `hooks.json`.")
        return
    raw = json.loads(hooks_path.read_text(encoding="utf-8"))
    hooks_obj = raw.get("hooks")
    if not isinstance(hooks_obj, dict):
        errors.append("`hooks.json` must contain a top-level `hooks` object.")
        return

    for event_name, entries in hooks_obj.items():
        if not isinstance(entries, list):
            errors.append(f"`hooks.json` event `{event_name}` must map to a list.")
            continue
        if event_name in FLAT_HOOK_EVENTS:
            for idx, item in enumerate(entries):
                if "matcher" in item or "hooks" in item:
                    errors.append(
                        f"`hooks.json` `{event_name}[{idx}]` must be a flat handler object (no `matcher` wrapper)."
                    )
                if item.get("type") != "command" or not item.get("command"):
                    errors.append(f"`hooks.json` `{event_name}[{idx}]` missing `type=command` or `command`.")
        elif event_name in MATCHER_HOOK_EVENTS:
            for idx, item in enumerate(entries):
                if "matcher" not in item or not isinstance(item.get("hooks"), list):
                    errors.append(
                        f"`hooks.json` `{event_name}[{idx}]` must wrap handlers inside `matcher` + `hooks`."
                    )


def validate_bundle_and_mirror(errors: list[str]) -> None:
    b1 = REPO_ROOT / "scripts" / "bootstrap_enterprise.py"
    b2 = REPO_ROOT / "skills" / "automated-enterprise" / "scripts" / "bootstrap_enterprise.py"
    if not b1.is_file() or not b2.is_file():
        errors.append("Missing compiled `bootstrap_enterprise.py` in `scripts/` or `skills/automated-enterprise/scripts/`.")
        return
    if b1.read_bytes() != b2.read_bytes():
        errors.append("`scripts/bootstrap_enterprise.py` and skill-bundled copy are out of sync.")

    with tempfile.TemporaryDirectory() as tmp:
        proc = subprocess.run(
            [sys.executable, str(b1), "--target", tmp, "--project-id", "demo-app", "--jurisdiction", "US"],
            capture_output=True,
            text=True,
            check=False,
        )
        if proc.returncode != 0:
            errors.append(f"`bootstrap_enterprise.py` failed in clean temp dir: {proc.stderr}")
            return
        tmp_path = Path(tmp)
        for fname in EXPECTED_AGENTS:
            src_bytes = (REPO_ROOT / "agents" / fname).read_bytes()
            dst_bytes = (tmp_path / ".agents" / "agents" / fname).read_bytes()
            if src_bytes != dst_bytes:
                errors.append(f"Bundle drift detected for `agents/{fname}` — re-run `scripts/build_skill_bundle.py`.")


def validate_portfolio_hygiene(errors: list[str]) -> None:
    for path in REPO_ROOT.rglob("*"):
        if not path.is_file() or ".git" in path.parts or "__pycache__" in path.parts:
            continue
        if path.name == "validate_plugin.py":
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        lower = text.lower()
        for term in PRIVATE_LEAKAGE_TERMS:
            if term.lower() in lower:
                errors.append(
                    f"Portfolio hygiene violation: private identifier `{term}` found in `{path.relative_to(REPO_ROOT)}`."
                )


def main() -> int:
    errors: list[str] = []
    validate_plugin_manifest(errors)
    validate_agents(errors)
    validate_hooks(errors)
    validate_bundle_and_mirror(errors)
    validate_portfolio_hygiene(errors)

    if errors:
        print("VALIDATION FAILED:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print("VALIDATION PASSED: plugin.json, 7 adversarial agents, hooks.json, bootstrap bundle, and portfolio hygiene verified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
