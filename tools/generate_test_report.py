"""Run pytest, then fill README.md with REAL results.

Updates:
  * per-file summary table      (<!-- TEST-SUMMARY:START/END -->)
  * Status column of case table (rows tagged  <!--F:test_file.py-->)
  * raw pytest output block     (<!-- PYTEST-OUTPUT:START/END -->)
  * docs/screenshots/09-pytest-results.svg

Usage (from the project root):   python tools/generate_test_report.py
"""
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from text_to_svg import render  # noqa: E402

README = ROOT / "README.md"
JUNIT = ROOT / "reports" / "junit.xml"
JUNIT.parent.mkdir(exist_ok=True)

proc = subprocess.run([sys.executable, "-m", "pytest", "-v", "--tb=short",
                       f"--junitxml={JUNIT}"], cwd=ROOT, capture_output=True, text=True)
output = (proc.stdout + proc.stderr).strip()
print(output)

stats = defaultdict(lambda: {"passed": 0, "failed": 0})
for case in ET.parse(JUNIT).getroot().iter("testcase"):
    parts = case.get("classname", "").split(".")
    module = next((p for p in parts if p.startswith("test_")), None)
    if not module:
        continue
    bad = case.find("failure") is not None or case.find("error") is not None
    stats[module + ".py"]["failed" if bad else "passed"] += 1

rows, tp, tf = [], 0, 0
for f in sorted(stats):
    p, fl = stats[f]["passed"], stats[f]["failed"]
    tp, tf = tp + p, tf + fl
    rows.append(f"| `{f}` | {p} | {fl} | {'✅' if fl == 0 else '❌'} |")
rows.append(f"| **Total** | **{tp}** | **{tf}** | {'✅' if tf == 0 else '❌'} |")
summary = "| Test file | Passed | Failed | Status |\n| :-- | :-: | :-: | :-: |\n" + "\n".join(rows)

text = README.read_text(encoding="utf-8")


def swap(txt, tag, body):
    pat = re.compile(rf"(<!-- {tag}:START -->)(.*?)(<!-- {tag}:END -->)", re.S)
    return pat.sub(lambda m: f"{m.group(1)}\n{body}\n{m.group(3)}", txt)


text = swap(text, "TEST-SUMMARY", summary)
tail = "\n".join(output.splitlines()[-60:])
text = swap(text, "PYTEST-OUTPUT", f"```text\n{tail}\n```")


def status_for(m):
    s = stats.get(m.group(1))
    if not s:
        return f"⬜ Not run <!--F:{m.group(1)}-->"
    return f"{'✅ Pass' if s['failed'] == 0 else '❌ Fail'} <!--F:{m.group(1)}-->"


text = re.sub(r"(?:⬜ Not run|✅ Pass|❌ Fail) <!--F:(\S+?)-->", status_for, text)
README.write_text(text, encoding="utf-8")

svg = render(["$ pytest -v --tb=short"] + output.splitlines()[-30:], "pytest results")
(ROOT / "docs" / "screenshots" / "09-pytest-results.svg").write_text(svg, encoding="utf-8")
print("\n[OK] README.md + docs/screenshots/09-pytest-results.svg updated")
sys.exit(proc.returncode)
