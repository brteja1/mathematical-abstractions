import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from merge_preview import candidates, changes


class MergePreviewTest(unittest.TestCase):
    def test_three_way_presence_and_extension(self):
        base = {"x": {"a": 1}, "y": {"a": 1}}
        target = {"x": {"a": 1, "b": 2}}
        incoming = {"x": {"a": 1, "c": 3}, "y": {"a": 2}}
        x, y = changes(base, target, incoming)
        self.assertEqual((x["status"], x["targetFields"], x["incomingFields"]),
                         ("diverged", ["b"], ["c"]))
        self.assertEqual((y["status"], y["targetPresent"]), ("diverged", False))
        self.assertEqual(changes(base, base, base), [])

    def test_different_names_shared_interface(self):
        def side(key):
            op = key + "-op"
            return {key: dict(type="Concept", fullName=key, hasOperation=[op]),
                    op: dict(type="Operation", signature="A × A → A")}
        target, incoming = side("left"), side("right")
        pair, = candidates({}, target, incoming)
        self.assertEqual((pair["target"], pair["incoming"]), ("left", "right"))
        self.assertIn("interface token overlap >= 75%", pair["reasons"])
        self.assertEqual(candidates(target, target, target), [])

    def test_diverged_git_snapshots_with_dirty_checkout(self):
        import contextlib
        import io
        import json
        import subprocess
        import tempfile
        from unittest.mock import patch

        import merge_preview

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)

            def git(*args):
                subprocess.run(["git", *args], cwd=root, capture_output=True, check=True)

            def add_claim(name):
                concept = {"id": name, "type": "Concept", "shortForm": name, "hasLaw": [name + "-law"]}
                law = {"id": name + "-law", "type": "Law", "name": name + " rule",
                       "formalStatement": "combine x x = x"}
                block = json.dumps([concept, law])
                page = root / "concepts" / (name + ".md")
                page.write_text(f"<!-- graph-record:start -->\n```json\n{block}\n```\n<!-- graph-record:end -->")
                git("add", ".")
                git("commit", "-qm", name)

            git("init", "-q", "-b", "target")
            git("config", "user.name", "Merge fixture")
            git("config", "user.email", "fixture@example.invalid")
            (root / "data").mkdir()
            (root / "concepts").mkdir()
            (root / "data/shared.json").write_text('{"@context": {}, "@graph": []}')
            add_claim("Base")
            git("branch", "incoming")
            add_claim("Alpha")
            git("switch", "-q", "incoming")
            add_claim("Beta")
            (root / "concepts/Beta.md").write_text("uncommitted invalid page")

            output = io.StringIO()
            with patch.object(merge_preview, "ROOT", root), patch.object(sys, "argv", [
                "merge_preview.py", "target", "incoming"
            ]), contextlib.redirect_stdout(output):
                merge_preview.main()
            report = json.loads(output.getvalue())
            self.assertEqual(report["counts"], {"target-only": 2, "incoming-only": 2})
            self.assertIn(("Alpha-law", "Beta-law"),
                          [(p["target"], p["incoming"]) for p in report["candidatePairs"]])
