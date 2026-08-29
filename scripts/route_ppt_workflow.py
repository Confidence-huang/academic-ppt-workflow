"""
Produce one deterministic route record for the public PPT workflow.

The route command only reads a natural-language entry and a source-shape manifest. It does not
start PowerPoint or edit a deck. Later build and acceptance commands consume this explicit decision.
Example:
python scripts/route_ppt_workflow.py --entry-file examples/synthetic/entry.txt \
  --input-manifest examples/synthetic/input-manifest.json --output-root outputs \
  --windows-copy delivery --output outputs/route.json
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


# These names are blocked only in the user's trigger sentence; evidence may name the selected route.
FORBIDDEN_ENTRY_NAMES = (
    "presentation",
    "ppt master",
    "codeximage",
    "powerpoint",
    "academic workstation",
    "visual qa",
)
STRUCTURED_KINDS = {
    "data",
    "chart",
    "table",
    "structured",
    "complex-structure",
    "diagram",
    "process",
}
IMAGE_KINDS = {"reference-image", "raster", "screenshot", "flattened"}


# --- Read the public input contract ---
def read_json(path: Path) -> dict[str, Any]:
    """Read one object manifest so route decisions cannot hide inside a scalar value."""
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"JSON object required: {path}")
    return value


def read_entry(path: Path) -> str:
    """Read the exact trigger sentence because the no-tool-name gate audits that text."""
    entry = path.read_text(encoding="utf-8").strip()
    if not entry:
        raise ValueError("entry sentence must not be empty")
    return entry


def forbidden_names(entry: str) -> list[str]:
    """Return implementation words found in the trigger, case-insensitively."""
    lowered = entry.casefold()
    return [name for name in FORBIDDEN_ENTRY_NAMES if name in lowered]


# --- Derive page-level route choices from source shape ---
def classify_kind(item: dict[str, Any]) -> tuple[str, list[str]]:
    """Keep the narrative trunk universal while attaching specialists to selected page shapes."""
    kind = str(item.get("kind", "ordinary")).strip().casefold()
    routes = ["presentations"]
    if kind in STRUCTURED_KINDS:
        routes.append("structured-page-capability")
    if kind in IMAGE_KINDS:
        routes.append("editable-image-capability")
    return kind, routes


def choose_route(entry: str, manifest: dict[str, Any], output_root: str, windows_copy: str) -> dict[str, Any]:
    """Build the auditable decision consumed by generation and acceptance stages."""
    forbidden = forbidden_names(entry)
    if forbidden:
        raise ValueError("natural-language entry contains forbidden implementation name(s): " + ", ".join(forbidden))
    raw_inputs = manifest.get("inputs")
    if not isinstance(raw_inputs, list) or not raw_inputs:
        raise ValueError("input manifest must contain a non-empty inputs array")

    page_decisions: list[dict[str, Any]] = []
    conditional: dict[str, dict[str, Any]] = {}
    for index, raw_item in enumerate(raw_inputs, start=1):
        if not isinstance(raw_item, dict):
            raise ValueError(f"input {index} must be an object")
        kind, routes = classify_kind(raw_item)
        page = {
            "id": str(raw_item.get("id", f"input-{index}")),
            "kind": kind,
            "path": str(raw_item.get("path", "")),
            "routes": routes,
            "automatic": True,
            "decisionBasis": "input manifest kind and requested PPTX target",
        }
        page_decisions.append(page)
        for route_name in routes[1:]:
            route_record = conditional.setdefault(
                route_name,
                {"route": route_name, "pages": [], "status": "SELECTED"},
            )
            route_record["pages"].append(page["id"])

    return {
        "schemaVersion": "1.0",
        "workflow": "academic-ppt-workflow",
        "automaticRouting": True,
        "entry": {"text": entry, "containsForbiddenToolName": False, "forbiddenMatches": []},
        "target": {"format": "pptx", "outputRoot": output_root},
        "mainTrunk": {
            "route": "presentations",
            "status": "SELECTED",
            "reason": "Every deck request needs one narrative and assembly owner.",
        },
        "conditionalRoutes": list(conditional.values()),
        "pageDecisions": page_decisions,
        "gates": {
            "powerpointNative": "REQUIRED",
            "academicWorkstationQA": "REQUIRED",
            "pdfVisualQA": "REQUIRED",
            "repairLoop": "REQUIRED_IF_ISSUE_OBSERVED",
        },
        "previewDelivery": {
            "wslFormalOutput": output_root,
            "windowsLocalCopy": windows_copy,
            "copyBeforeNativeAcceptance": True,
            "hashBothCopies": True,
        },
        "repairLoop": {
            "policy": "QA_FAIL_THEN_EDIT_THEN_NATIVE_RECHECK_THEN_QA",
            "status": "PENDING_INITIAL_QA",
        },
    }


# --- Expose the route command to a shell and clean-room test ---
def main() -> int:
    """Read the entry and manifest, then write one JSON decision."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--entry-file", type=Path, required=True)
    parser.add_argument("--input-manifest", type=Path, required=True)
    parser.add_argument("--output-root", required=True)
    parser.add_argument("--windows-copy", required=True)
    parser.add_argument("--output", type=Path, required=True)
    arguments = parser.parse_args()
    record = choose_route(
        read_entry(arguments.entry_file),
        read_json(arguments.input_manifest),
        arguments.output_root,
        arguments.windows_copy,
    )
    arguments.output.parent.mkdir(parents=True, exist_ok=True)
    arguments.output.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(record, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
