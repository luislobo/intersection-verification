import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from scripts.departure_checks import check_violation, generated_cases, observations


class SpecificationTests(unittest.TestCase):
    def test_incomplete_or_wrong_counterexamples_fail(self):
        for output in ("ERROR: bad input", "UNCHECKED: timeout",
                       "COUNTEREXAMPLE: invariant Wrong is violated, by this trace:",
                       "COUNTEREXAMPLE: invariant NoConflictingGreenWithOccupant is violated, by this trace:\n"
                       "  8. Advance (line 46): phase = \"ConflictingGreen\", physical = 0, recorded = 0"):
            with self.subTest(output=output), self.assertRaises(ValueError):
                check_violation(output)

    def test_seed_replays_stale_and_matching_deliveries(self):
        cases = generated_cases(42)
        self.assertEqual(cases, generated_cases(42))
        self.assertNotEqual(cases, generated_cases(43))
        self.assertEqual(len(cases), 1000)
        self.assertTrue(any(a == b for a, b in cases))
        self.assertTrue(any(a != b for a, b in cases))
        self.assertEqual(observations("python", cases), [0 if a == b else a for a, b in cases])

    def test_unknown_adapter_and_out_of_domain_inputs_fail(self):
        for mode, pairs in (("unknown", [(1, 2)]), ("python", [(-1, 2)]),
                            ("lean", [(2, 0)]), ("lean", [(1, "2")])):
            with self.subTest(mode=mode, pairs=pairs), self.assertRaises(ValueError):
                observations(mode, pairs)


@unittest.skipUnless(sys.platform.startswith("linux"), "Linux pilot runner")
class ReceiptTests(unittest.TestCase):
    def test_runner_forwards_one_receipt_and_preserves_exit_status(self):
        runner = Path(__file__).resolve().parents[1] / "scripts/check-pdd.sh"
        # Exercise the actual pipeline and cleanup without downloads or recursive tests.
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)

            def stub(name, body):
                path = root / name
                path.write_text("#!/bin/sh\nset -eu\n" + body + "\n")
                path.chmod(0o755)

            for name in ("node", "npm", "sha256sum", "curl"):
                stub(name, "exit 0")
            stub("uname", "echo Linux x86_64")
            stub("tar", 'mkdir -p "$4/pdd-kit"')
            stub("python3", """
if [ "$2" = venv ]; then
  mkdir -p "$3/bin"
  ln -s "$0" "$3/bin/python"
fi""")
            stub("conformance", """
case "$1" in
  doctor) echo "diagnostic" ;;
  verify) echo "$RECEIPT"; exit "$VERIFY_STATUS" ;;
  report) echo "report" >&2; exit "$REPORT_STATUS" ;;
  *) exit 99 ;;
esac""")
            for verify, report in [(1, 0), (17, 0), (0, 23), (0, 0)]:
                with self.subTest(verify=verify, report=report):
                    data = '{"error":"fault"}' if verify else '{"results":[]}'
                    env = dict(os.environ, PATH=tmp + os.pathsep + os.environ["PATH"],
                               TLA2TOOLS_JAR=str(root / "node"), PDD_KIT_ARCHIVE=str(root / "node"),
                               RECEIPT=data, VERIFY_STATUS=str(verify), REPORT_STATUS=str(report))
                    artifact = root / "result.json"
                    with artifact.open("wb") as stream:
                        run = subprocess.run([runner], env=env, stdout=stream, stderr=subprocess.PIPE,
                                             text=True, timeout=10)
                    self.assertEqual(run.returncode, verify or report, run.stderr)
                    self.assertEqual(artifact.read_text(), data + "\n")
                    self.assertEqual("report" in run.stderr.splitlines(), verify == 0)
