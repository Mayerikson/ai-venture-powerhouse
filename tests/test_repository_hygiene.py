"""Cheap checks on tracked files: relative links resolve and no credential-shaped text is committed."""
import importlib.util
from pathlib import Path
import re
import subprocess
import unittest
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("avc_security", ROOT / "runtime/src/avc/security.py")
SECURITY = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(SECURITY)

def tracked():
    out = subprocess.run(["git", "ls-files", "-z"], cwd=ROOT, check=True, capture_output=True, text=True).stdout
    return [ROOT / name for name in out.split("\0") if name and (ROOT / name).is_file()]

def broken_links(path, text):
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    targets = (m[1] for m in re.finditer(r"\]\(([^)\s]+)\)", text))
    local = (t.split("#")[0] for t in targets if not re.match(r"[a-z]+:|#", t))
    return [t for t in local if not (path.parent / unquote(t)).exists()]

class RepositoryHygieneTests(unittest.TestCase):
    def test_relative_links_resolve(self):
        broken = {str(p.relative_to(ROOT)): found for p in tracked() if p.suffix == ".md"
                  if (found := broken_links(p, p.read_text(encoding="utf-8")))}
        self.assertEqual(broken, {})

    def test_link_check_detects_a_missing_file(self):
        self.assertEqual(broken_links(ROOT / "README.md", "[x](no-such-file.md) [y](README.md)"), ["no-such-file.md"])

    def test_no_credential_shaped_text(self):
        found = [str(p.relative_to(ROOT)) for p in tracked()
                 if SECURITY.contains_secret_material(p.read_text(encoding="utf-8", errors="ignore"))]
        self.assertEqual(found, [])

if __name__ == "__main__":
    unittest.main()
