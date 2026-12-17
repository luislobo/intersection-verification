import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import check


class ServiceTests(unittest.TestCase):
    def assert_rejected(self, config, missing):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "Rotate.cfg").write_text(config, encoding="utf-8")
            with patch.object(check, "TLA", root), patch.object(check, "run") as run:
                run.side_effect = AssertionError("Started a tool with an incomplete Rotate.cfg")
                with self.assertRaisesRegex(SystemExit, rf"Rotate\.cfg.*{missing}"):
                    check.check_service([], "lean", root / "evidence")

    def test_each_road_needs_its_own_service_check(self):
        original = "\n".join(check.rotation_lines())
        for road in ("East", "South"):
            line = f"PROPERTY Serve{road}"
            with self.subTest(road=road):
                self.assert_rejected(original.replace(line, ""), line)
                self.assert_rejected(original.replace(line, r"\* " + line), line)

    def test_safety_alone_cannot_replace_rotation(self):
        safety = (check.TLA / "Safety.cfg").read_text(encoding="utf-8")
        self.assert_rejected(safety, "ServeEast")

    def test_progress_alternation_and_safety_are_required(self):
        original = "\n".join(check.rotation_lines())
        for line in ("SPECIFICATION Running", "CONSTANT Alternate = TRUE", "INVARIANT Safe"):
            with self.subTest(line=line):
                self.assert_rejected(original.replace(line, ""), line)
