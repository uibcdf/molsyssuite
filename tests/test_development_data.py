"""Exercise the offline review required when a member joins or changes inputs."""

import tempfile
import unittest
from pathlib import Path

from devtools.scripts.validate_governance import _development_data_findings

LOCAL = """
[alpha]
source = "repository"
workflow = "Generate the test input in a temporary directory."
record = "tests/test_reader.py"
recheck = "When the reader starts consuming an external archive."
"""
SHARED = """
[beta]
source = "shared"
workflow = "Read the provider's pinned archive."
record = "devguide/inputs.md"
follow_up = "https://git.uibcdf.org/MolI/beta/issues/11"
"""


class DevelopmentDataTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.inventory = Path(directory.name) / "inputs.toml"

    def check(self, contents):
        self.inventory.write_text(contents, encoding="utf-8")
        return _development_data_findings({"alpha", "beta"}, self.inventory)

    def test_member_coverage_tracks_admissions_and_removals(self):
        self.assertEqual(self.check(LOCAL + SHARED), [])
        errors = self.check(LOCAL + SHARED.replace("[beta]", "[former]"))
        self.assertEqual(
            errors,
            [
                "inputs.toml: missing review for beta",
                "inputs.toml: unregistered member former",
            ],
        )

    def test_each_source_requires_its_own_review_route(self):
        for field in ("workflow", "record", "recheck", "follow_up"):
            with self.subTest(field=field):
                self.assertIn(
                    f"missing {field}",
                    self.check((LOCAL + SHARED).replace(f"{field} =", "unused =", 1))[
                        0
                    ],
                )
        for target in ("pulls/11", "issues/0", "issues/11/notes"):
            with self.subTest(target=target):
                errors = self.check(LOCAL + SHARED.replace("issues/11", target))
                self.assertIn("owning Forgejo issue", errors[0])

    def test_invalid_inventory_is_a_finding(self):
        self.assertTrue(_development_data_findings({"alpha"}, self.inventory))
        for contents in (
            LOCAL + LOCAL,
            "beta = 1\n" + LOCAL,
            LOCAL + SHARED.replace('"shared"', '"unknown"'),
            LOCAL.replace('"tests/test_reader.py"', '"  "') + SHARED,
            LOCAL.replace('"tests/test_reader.py"', "true") + SHARED,
        ):
            with self.subTest(contents=contents):
                self.assertTrue(self.check(contents))
