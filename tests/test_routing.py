"""Public route tests: ordinary language stays tool-free while source shape drives specialists."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

from scripts.route_ppt_workflow import choose_route


ROOT = Path(__file__).resolve().parents[1]


class RoutingTests(unittest.TestCase):
    """Verify the public contract without starting a native Office process."""

    def test_synthetic_manifest_selects_main_and_conditional_routes(self) -> None:
        entry = (ROOT / "examples/synthetic/entry.txt").read_text(encoding="utf-8").strip()
        manifest = json.loads((ROOT / "examples/synthetic/input-manifest.json").read_text(encoding="utf-8"))
        record = choose_route(entry, manifest, "outputs", "delivery")

        self.assertTrue(record["automaticRouting"])
        self.assertFalse(record["entry"]["containsForbiddenToolName"])
        self.assertEqual(record["mainTrunk"]["route"], "presentations")
        route_names = {route["route"] for route in record["conditionalRoutes"]}
        self.assertEqual(route_names, {"structured-page-capability", "editable-image-capability"})
        self.assertTrue(record["previewDelivery"]["hashBothCopies"])

    def test_specialist_name_in_trigger_fails_closed(self) -> None:
        manifest = {"inputs": [{"id": "ordinary", "kind": "ordinary"}]}
        with self.assertRaises(ValueError):
            choose_route("Please use PowerPoint", manifest, "outputs", "delivery")


if __name__ == "__main__":
    unittest.main()
