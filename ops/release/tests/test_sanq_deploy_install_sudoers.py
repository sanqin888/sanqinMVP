"""Offline contract tests: never install sudoers or submit an AWS Runtime task."""
import contextlib
import io
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import sanq_install_sudoers as grants
import sanq_install_live as live

SOURCE = "a" * 40
RETENTION = "b" * 64


class ExactSudoersGrantTests(unittest.TestCase):
    def test_submit_matches_exact_existing_live_client_argv(self):
        value = grants.render(SOURCE, RETENTION, "submit")
        expected = live.fixed_operation(SOURCE, RETENTION)["remote"]
        self.assertTrue(expected.startswith("/usr/bin/sudo -n -- "))
        self.assertEqual(value.splitlines()[-1],
            "ubuntu ALL=(root) NOPASSWD: "
            + expected.removeprefix("/usr/bin/sudo -n -- "))
        self.assertEqual(value.count("NOPASSWD:"), 1)
        self.assertTrue(value.endswith("\n"))
        self.assertNotIn(" ALL=(ALL", value)
        self.assertNotIn("installation-evidence-query", value)

    def test_evidence_is_independent_grant_never_combined_with_submit(self):
        value = grants.render(SOURCE, RETENTION, "evidence")
        self.assertIn("installation-evidence-query --source-sha " + SOURCE
                      + " --retention-id " + RETENTION, value)
        self.assertNotIn("installation-submit", value)
        self.assertEqual(sum(line.startswith("ubuntu ALL=") for line in value.splitlines()), 1)
        self.assertIn("not a one-use token", value)

    def test_no_sudoers_glob_regex_or_broad_permissions(self):
        for purpose in ("submit", "evidence"):
            rule = grants.render(SOURCE, RETENTION, purpose).splitlines()[-1]
            self.assertNotIn("*", rule)
            self.assertNotIn("?", rule)
            self.assertNotIn("[", rule)
            self.assertNotIn("$", rule)
            self.assertNotIn("NOPASSWD: ALL", rule)
            self.assertEqual(rule.count(" --source-sha "), 1)
            self.assertEqual(rule.count(" --retention-id "), 1)
            self.assertEqual(rule.count(SOURCE), 2)  # path and argv
            self.assertEqual(rule.count(RETENTION), 1)
            self.assertIn(" -I -S -B ", rule)

    def test_invalid_or_ambiguous_values_fail_closed(self):
        bad = (
            (SOURCE[:-1], RETENTION, "submit"),
            (SOURCE.upper(), RETENTION, "submit"),
            (SOURCE, RETENTION[:-1], "submit"),
            (SOURCE, RETENTION.upper(), "submit"),
            (SOURCE, RETENTION + " --fake", "submit"),
            (SOURCE + "/../../tmp", RETENTION, "submit"),
            (SOURCE, RETENTION, "any"),
            (SOURCE, RETENTION, "submit,evidence"),
            (SOURCE, RETENTION, None),
            (None, RETENTION, "submit"),
            (SOURCE, None, "submit"),
        )
        for source, retention, purpose in bad:
            with self.subTest(purpose=purpose, source=source), self.assertRaises(ValueError):
                grants.render(source, retention, purpose)

    def test_cli_prints_only_candidate_and_does_not_create_file(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            self.assertEqual(grants.main(["--purpose", "submit",
                                          "--source-sha", SOURCE,
                                          "--retention-id", RETENTION]), 0)
        self.assertEqual(output.getvalue(), grants.render(SOURCE, RETENTION, "submit"))

    def test_cli_rejects_missing_unknown_and_duplicate_flags(self):
        for args in (
            ["--purpose", "submit", "--source-sha", SOURCE],
            ["--purpose", "query", "--source-sha", SOURCE, "--retention-id", RETENTION],
            ["--purpose", "submit", "--source-sha", SOURCE, "--retention-id", RETENTION,
             "--unknown", "value"],
            ["--purpose", "submit", "--source-sha", SOURCE, "--retention-id", RETENTION,
             "--source-sha", SOURCE],
        ):
            with self.subTest(args=args), contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit) as outcome:
                    grants.main(args)
                self.assertNotEqual(outcome.exception.code, 0)


if __name__ == "__main__":
    unittest.main()
