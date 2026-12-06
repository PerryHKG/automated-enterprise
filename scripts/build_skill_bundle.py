#!/usr/bin/env python3
"""Compiles both the Workspace Governance Kernel AND the full 43-file
`automated-enterprise` Plugin/Template Repository into a single zero-dependency
`bootstrap_enterprise.py` script (~50 KB).

Modes supported by generated `bootstrap_enterprise.py`:
1. `--target <dir>` (default): Expands `.agents/`, `scripts/`, `workflows/`, `pipeline/`,
   and starter `AGENTS.md` into any application workspace in < 0.2s.
2. `--export-plugin-repo <dir>`: Materializes the complete `automated-enterprise`
   GitHub Plugin & Template Repository (`plugin.json`, `README.md`, `LICENSE`, CI,
   `agents/`, `rules/`, `hooks.json`, `skills/`, `tests/`) byte-for-byte in < 0.2s—
   solving Cloud Remote Agent cross-VM isolation with zero lost state.
"""
from __future__ import annotations

import base64
import hashlib
import json
from pathlib import Path
import zlib


REPO_ROOT = Path(__file__).resolve().parent.parent

WORKSPACE_MAP: dict[str, str] = {
    "agents/s1-opportunity-miner.md": ".agents/agents/s1-opportunity-miner.md",
    "agents/s2-strategy-gate.md": ".agents/agents/s2-strategy-gate.md",
    "agents/consolidated-builder.md": ".agents/agents/consolidated-builder.md",
    "agents/r1-product-ux.md": ".agents/agents/r1-product-ux.md",
    "agents/r2-growth-truth.md": ".agents/agents/r2-growth-truth.md",
    "agents/r3-sec-compliance.md": ".agents/agents/r3-sec-compliance.md",
    "agents/j1-neutral-assessor.md": ".agents/agents/j1-neutral-assessor.md",
    "rules/governance-kernel.md": ".agents/rules/governance-kernel.md",
    "skills/run-workflow/SKILL.md": ".agents/skills/run-workflow/SKILL.md",
    "hooks.json": ".agents/hooks.json",
    "scripts/hooks/session_start_guard.py": "scripts/hooks/session_start_guard.py",
    "scripts/hooks/pre_tool_guard.py": "scripts/hooks/pre_tool_guard.py",
    "scripts/hooks/stop_governance_gate.py": "scripts/hooks/stop_governance_gate.py",
    "scripts/run_workflow.py": "scripts/run_workflow.py",
    "scripts/strip_exif.py": "scripts/strip_exif.py",
    "workflows/enterprise-pipeline.md": "workflows/enterprise-pipeline.md",
    "templates/AGENTS.cartridge.template.md": "__CARTRIDGE_TEMPLATE__",
}

REPO_EXPORT_FILES: tuple[str, ...] = (
    ".github/workflows/ci.yml",
    ".gitignore",
    "LICENSE",
    "README.md",
    "plugin.json",
    "assets/logo.svg",
    "hooks.json",
    "rules/governance-kernel.md",
    "agents/s1-opportunity-miner.md",
    "agents/s2-strategy-gate.md",
    "agents/consolidated-builder.md",
    "agents/r1-product-ux.md",
    "agents/r2-growth-truth.md",
    "agents/r3-sec-compliance.md",
    "agents/j1-neutral-assessor.md",
    "scripts/build_skill_bundle.py",
    "scripts/validate_plugin.py",
    "scripts/run_workflow.py",
    "scripts/strip_exif.py",
    "scripts/hooks/session_start_guard.py",
    "scripts/hooks/pre_tool_guard.py",
    "scripts/hooks/stop_governance_gate.py",
    "skills/automated-enterprise/SKILL.md",
    "skills/automated-enterprise/references/cartridge-architecture.md",
    "skills/run-workflow/SKILL.md",
    "templates/AGENTS.cartridge.template.md",
    "tests/test_governance_kernel.py",
    "workflows/enterprise-pipeline.md",
)

BOOTSTRAP_TEMPLATE = '''#!/usr/bin/env python3
"""Self-contained 3-second Workspace Bootstrapper & Plugin Repo Exporter for Automated Enterprise.

Generated deterministically by `scripts/build_skill_bundle.py`.
Zero external dependencies (Python 3.10+ stdlib only).
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import json
import os
from pathlib import Path
import shutil
import zlib


BUNDLE_SHA256 = "__BUNDLE_SHA256__"
COMPRESSED_PAYLOAD_B64 = """
__COMPRESSED_PAYLOAD_B64__
""".strip()

EXECUTABLE_SUFFIXES = {".py", ".sh"}


def unpack_bundle() -> dict[str, dict[str, str]]:
    raw_compressed = base64.b64decode(COMPRESSED_PAYLOAD_B64.encode("ascii"))
    actual_sha = hashlib.sha256(raw_compressed).hexdigest()
    if actual_sha != BUNDLE_SHA256:
        raise RuntimeError(
            f"Bundle integrity mismatch: expected {BUNDLE_SHA256}, got {actual_sha}"
        )
    raw_json = zlib.decompress(raw_compressed).decode("utf-8")
    return json.loads(raw_json)


def render_cartridge(template: str, project_id: str | None, jurisdiction: str | None) -> str:
    out = template
    if project_id:
        out = out.replace("{{PROJECT_ID}}", project_id)
    if jurisdiction:
        out = out.replace("{{JURISDICTION_CODE}}", jurisdiction)
        out = out.replace("{{JURISDICTION_AND_LOCALE}}", jurisdiction)
    return out


def bootstrap_workspace(
    target: Path,
    project_id: str | None = None,
    jurisdiction: str | None = None,
    force_kernel: bool = True,
    force_cartridge: bool = False,
) -> list[str]:
    bundle = unpack_bundle()
    files = dict(bundle["workspace"])
    target = target.resolve()
    target.mkdir(parents=True, exist_ok=True)
    written: list[str] = []

    cartridge_template = files.pop("__CARTRIDGE_TEMPLATE__")

    for rel_dst, content in sorted(files.items()):
        dst = target / rel_dst
        if dst.exists() and not force_kernel:
            continue
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_text(content, encoding="utf-8")
        if dst.suffix in EXECUTABLE_SUFFIXES:
            os.chmod(dst, 0o755)
        written.append(rel_dst)

    for sub in ("proposals", "rejected", "approved", "runs"):
        keep = target / "pipeline" / sub / ".gitkeep"
        keep.parent.mkdir(parents=True, exist_ok=True)
        if not keep.exists():
            keep.write_text("", encoding="utf-8")
            written.append(str(keep.relative_to(target)))

    agents_md = target / "AGENTS.md"
    if not agents_md.exists() or force_cartridge:
        rendered = render_cartridge(cartridge_template, project_id, jurisdiction)
        agents_md.write_text(rendered, encoding="utf-8")
        written.append("AGENTS.md")

    return written


def export_plugin_repo(dest: Path) -> list[str]:
    """Reconstruct the complete `automated-enterprise` GitHub Plugin/Template repository."""
    bundle = unpack_bundle()
    repo_files = bundle["repo"]
    dest = dest.resolve()
    dest.mkdir(parents=True, exist_ok=True)
    written: list[str] = []

    for rel_dst, content in sorted(repo_files.items()):
        dst = dest / rel_dst
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_text(content, encoding="utf-8")
        if dst.suffix in EXECUTABLE_SUFFIXES:
            os.chmod(dst, 0o755)
        written.append(rel_dst)

    # Copy this self-contained script itself into both canonical bootstrap locations
    self_bytes = Path(__file__).resolve().read_bytes()
    for b_rel in (
        "scripts/bootstrap_enterprise.py",
        "skills/automated-enterprise/scripts/bootstrap_enterprise.py",
    ):
        bp = dest / b_rel
        bp.parent.mkdir(parents=True, exist_ok=True)
        bp.write_bytes(self_bytes)
        os.chmod(bp, 0o755)
        written.append(b_rel)

    # Mirror `.agents/` template directory for 1-click GitHub Template readiness
    for agent_md in (dest / "agents").glob("*.md"):
        mirror = dest / ".agents" / "agents" / agent_md.name
        mirror.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(agent_md, mirror)
        written.append(str(mirror.relative_to(dest)))

    for src_rel, dst_rel in (
        ("rules/governance-kernel.md", ".agents/rules/governance-kernel.md"),
        ("skills/run-workflow/SKILL.md", ".agents/skills/run-workflow/SKILL.md"),
        ("hooks.json", ".agents/hooks.json"),
    ):
        mirror = dest / dst_rel
        mirror.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(dest / src_rel, mirror)
        written.append(dst_rel)

    for sub in ("proposals", "rejected", "approved"):
        keep = dest / "pipeline" / sub / ".gitkeep"
        keep.parent.mkdir(parents=True, exist_ok=True)
        keep.write_text("", encoding="utf-8")
        written.append(str(keep.relative_to(dest)))

    return sorted(set(written))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Expand Automated Enterprise 5-node governance kernel or export the full plugin repo."
    )
    parser.add_argument(
        "--target",
        default=".",
        help="Target workspace root directory for kernel bootstrap (default: current directory).",
    )
    parser.add_argument(
        "--export-plugin-repo",
        default=None,
        help="Reconstruct the full 43-file `automated-enterprise` GitHub Plugin/Template repository at this path.",
    )
    parser.add_argument(
        "--project-id",
        default=None,
        help="Optional project identifier to pre-fill in AGENTS.md.",
    )
    parser.add_argument(
        "--jurisdiction",
        default=None,
        help="Optional market/jurisdiction code (e.g., US, UK, SG, HK) for AGENTS.md.",
    )
    parser.add_argument(
        "--no-overwrite-kernel",
        action="store_true",
        help="Skip existing kernel files instead of updating them to canonical versions.",
    )
    parser.add_argument(
        "--force-cartridge",
        action="store_true",
        help="Overwrite an existing AGENTS.md Policy Cartridge with a fresh starter template.",
    )
    args = parser.parse_args(argv)

    if args.export_plugin_repo:
        dest = Path(args.export_plugin_repo).resolve()
        exported = export_plugin_repo(dest)
        print(f"EXPORTED {len(exported)} plugin repository files into {dest}")
        return 0

    target = Path(args.target).resolve()
    written = bootstrap_workspace(
        target=target,
        project_id=args.project_id,
        jurisdiction=args.jurisdiction,
        force_kernel=not args.no_overwrite_kernel,
        force_cartridge=args.force_cartridge,
    )
    print(f"BOOTSTRAPPED {len(written)} governance artifacts into {target}")
    for item in written:
        print(f"  + {item}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
'''


def build() -> None:
    ws_payload: dict[str, str] = {}
    for src_rel, dst_rel in WORKSPACE_MAP.items():
        src_path = REPO_ROOT / src_rel
        if not src_path.is_file():
            raise FileNotFoundError(f"Missing workspace bundle file: {src_path}")
        ws_payload[dst_rel] = src_path.read_text(encoding="utf-8")

    repo_payload: dict[str, str] = {}
    for rel in REPO_EXPORT_FILES:
        src_path = REPO_ROOT / rel
        if not src_path.is_file():
            raise FileNotFoundError(f"Missing repo export file: {src_path}")
        repo_payload[rel] = src_path.read_text(encoding="utf-8")

    combined = {"workspace": ws_payload, "repo": repo_payload}
    raw_json = json.dumps(combined, sort_keys=True, ensure_ascii=False).encode("utf-8")
    compressed = zlib.compress(raw_json, level=9)
    sha = hashlib.sha256(compressed).hexdigest()
    b64 = base64.b64encode(compressed).decode("ascii")
    wrapped_b64 = "\n".join(b64[i : i + 88] for i in range(0, len(b64), 88))

    script_text = BOOTSTRAP_TEMPLATE.replace("__BUNDLE_SHA256__", sha).replace(
        "__COMPRESSED_PAYLOAD_B64__", wrapped_b64
    )

    outputs = (
        REPO_ROOT / "scripts" / "bootstrap_enterprise.py",
        REPO_ROOT / "skills" / "automated-enterprise" / "scripts" / "bootstrap_enterprise.py",
    )
    for out in outputs:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(script_text, encoding="utf-8")
        out.chmod(0o755)
        print(f"WROTE {out.relative_to(REPO_ROOT)} ({len(script_text)} bytes, sha256={sha[:12]})")


if __name__ == "__main__":
    build()
