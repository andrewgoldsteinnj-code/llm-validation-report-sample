import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPORT = ROOT / "report" / "llm-validation-report.md"
TEXT = REPORT.read_text(encoding="utf-8")


def test_every_relative_link_in_the_report_resolves():
    links = re.findall(r"\]\((?!https?://|#)([^)#]+)", TEXT)
    assert links
    for link in links:
        assert (REPORT.parent / link).resolve().exists(), link


def test_manifest_matches_the_evidence_files():
    done = subprocess.run([sys.executable, str(ROOT / "scripts/make_manifest.py"), "--check"])
    assert done.returncode == 0


def test_no_em_dashes_in_the_report_or_docs():
    for path in [REPORT, *ROOT.glob("*.md")]:
        assert chr(0x2014) not in path.read_text(encoding="utf-8"), path


def test_every_finding_row_has_severity_evidence_and_status():
    rows = [l for l in TEXT.splitlines() if re.match(r"\| F-\d\d \|", l)]
    assert len(rows) == 10
    for row in rows:
        cells = [c.strip() for c in row.strip("|").split("|")]
        assert len(cells) == 5 and all(cells), row
        assert cells[1] in {"High", "Medium", "Low"}, row


def test_report_names_its_limits_and_independence_gap():
    assert "Not an independent validation" in TEXT
    assert "## 11. Independence and effective challenge" in TEXT
    assert "was not checked" in TEXT or "were not checked" in TEXT or "not checked" in TEXT


def test_every_results_file_the_report_cites_is_in_evidence():
    cited = set(re.findall(r"evidence/harness/(\d{4}-\d\d-\d\d-[A-Za-z0-9._-]+\.md)", TEXT))
    assert cited
    for name in cited:
        assert (ROOT / "evidence/harness" / name).exists(), name


def test_no_secret_shaped_strings_in_evidence():
    patterns = [r"AKIA[0-9A-Z]{16}", r"ghp_[A-Za-z0-9]{30,}", r"sk-[A-Za-z0-9]{30,}", r"BEGIN (RSA )?PRIVATE KEY"]
    for path in (ROOT / "evidence").rglob("*.md"):
        for pat in patterns:
            assert not re.search(pat, path.read_text(encoding="utf-8")), (path, pat)
