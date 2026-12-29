"""Write evidence/MANIFEST.md: where each evidence file came from, and its SHA-256.

    python scripts/make_manifest.py          write the file
    python scripts/make_manifest.py --check  exit 1 if it is out of date or a file changed
"""
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCES = {
    "harness": "andrewgoldsteinnj-code/ai-eval-harness at 3d2cf41eff57f5fae900366b1914b65caacddd80 (public). `results/` files and `DECISIONS.md`, copied unchanged.",
    "secure-rag-reference-app": "andrewgoldsteinnj-code/secure-rag-reference-app at e040f34b91f52a2b5b5bc37145debbfe26829e36. Files copied unchanged; the two `results/` files were renamed with a `results-` prefix.",
}


def render():
    out = ["# Evidence manifest", "",
           "Copies of the files the report cites, so a reader can check a number without access to the other repos.",
           "Do not edit these files. If a source file changes, copy it again, update the commit below, and rerun `python scripts/make_manifest.py`.", ""]
    for folder, source in SOURCES.items():
        out += [f"## {folder}", "", f"Source: {source}", "", "| File | SHA-256 |", "|---|---|"]
        for path in sorted((ROOT / "evidence" / folder).glob("*.md")):
            out.append(f"| {path.name} | `{hashlib.sha256(path.read_bytes()).hexdigest()}` |")
        out.append("")
    return "\n".join(out)


if __name__ == "__main__":
    target = ROOT / "evidence" / "MANIFEST.md"
    text = render()
    if "--check" in sys.argv:
        sys.exit(0 if target.exists() and target.read_text(encoding="utf-8") == text else 1)
    target.write_text(text, encoding="utf-8")
    print("wrote", target)
