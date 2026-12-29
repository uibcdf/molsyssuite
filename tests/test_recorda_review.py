"""Check the review process without requiring Recorda or a member checkout."""

import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from devtools.scripts import (
    bootstrap_component,
    bootstrap_typescript,
    suite_policy,
    validate_governance,
)

ROOT = Path(__file__).resolve().parents[1]
REVIEW = """
[alpha]
status = "outside"
family = "Test reporting"
basis = "The reporter presents the outcome chosen by its caller."
recheck = "Review the first persistent scientific decision."
record = "README.md"
owner_issue = "https://git.uibcdf.org/MolI/alpha/issues/7"
"""


class RecordaReviewTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.inventory = self.root / "reviews.toml"

    def check(self, contents):
        self.inventory.write_text(contents, encoding="utf-8")
        return validate_governance._recorda_review_findings(
            {"alpha": "uibcdf/alpha"}, self.inventory
        )

    def test_admission_and_owner(self):
        self.assertEqual(self.check(REVIEW), [])
        self.assertEqual(len(self.check(REVIEW.replace("[alpha]", "[former]"))), 2)
        for invalid in (
            REVIEW.replace("/alpha/", "/other/"),
            REVIEW.replace("issues/7", "pulls/7"),
            REVIEW.replace("outside", "complete"),
            REVIEW.replace("basis =", "other ="),
            REVIEW.replace("recheck =", "other ="),
            "alpha = 1",
            REVIEW + REVIEW,
        ):
            with self.subTest(contents=invalid):
                self.assertTrue(self.check(invalid))

    def test_review_does_not_require_a_runtime_dependency(self):
        for status in ("outside", "pending", "deferred"):
            with self.subTest(status=status):
                self.assertEqual(self.check(REVIEW.replace("outside", status)), [])

    def test_execution_claims_require_provider_and_local_record(self):
        for status in ("source", "delegated", "installed"):
            with self.subTest(status=status):
                row = REVIEW.replace("outside", status)
                self.assertEqual(len(self.check(row)), 2)
                row += 'provider = "Recorda fixture"\n'
                for path in ("devguide/missing.md", "devguide/../README.md", "/tmp"):
                    self.assertTrue(self.check(row + f'evidence = "{path}"'))
                self.assertEqual(
                    self.check(row + 'evidence = "devguide/recorda_review.md"'), []
                )

    def test_both_starters_link_the_local_workflow(self):
        policy = suite_policy.load_effective_registry()
        with patch.object(
            bootstrap_component, "_published_policy", return_value=policy
        ):
            python = bootstrap_component.bootstrap(
                self.root / "python", "uibcdf/topomt", "Test fixture"
            )
        typescript = bootstrap_typescript.render_stage(
            self.root / "typescript", "uibcdf/molsyssketcher", "Test fixture", policy
        )
        for root in (python, typescript):
            with self.subTest(root=root):
                self.assertIn(
                    "(devguide/recorda_review.md)", (root / "AGENTS.md").read_text()
                )
                self.assertEqual(
                    (root / "devguide/recorda_review.md").read_bytes(),
                    (ROOT / "devtools/templates/recorda_review.md").read_bytes(),
                )

    def test_review_is_registered_for_every_member(self):
        policy = suite_policy.load_effective_registry()
        review = policy["policies"]["recorda-review"]
        self.assertEqual(review["applies-to"], ["repository"])
        self.assertEqual(
            review["issue"], "https://git.uibcdf.org/MolI/MolSysSuite/issues/139"
        )
        self.assertIn(review["normative"], (ROOT / "MOLSYSSUITE_GUIDE.md").read_text())
