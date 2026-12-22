"""Checks the docs: every topic is complete, and every runnable example really gives the printed output.

Run:  python3 tools/check.py
"""
import sqlite3
import subprocess
import sys
import tempfile

from common import LABELS, chapters

SHOP = """
CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT, city TEXT);
INSERT INTO customers VALUES (1,'Karim','Dhaka'),(2,'Rina','Sylhet'),(3,'Salma','Dhaka'),(4,'Jamal','Khulna');
CREATE TABLE orders (id INTEGER PRIMARY KEY, customer_id INTEGER, item TEXT, price INTEGER);
INSERT INTO orders VALUES (1,1,'Tea',10),(2,1,'Samosa',20),(3,2,'Tea',10),(4,3,'Biryani',150),(5,3,'Tea',10);
"""


def run_sql(code):
    db = sqlite3.connect(":memory:")
    db.executescript(SHOP)
    rows = []
    for statement in filter(str.strip, code.split(";")):
        rows = db.execute(statement).fetchall() or rows
    return "\n".join(" | ".join("NULL" if v is None else str(v) for v in r) for r in rows)


def run(lang, code):
    if lang == "sql":
        return run_sql(code)
    cmd = [sys.executable, "-c", code] if lang == "python" else ["bash", "-c", code]
    with tempfile.TemporaryDirectory() as folder:
        r = subprocess.run(cmd, cwd=folder, capture_output=True, text=True, timeout=30)
    return (r.stdout + r.stderr).rstrip()


bad = ran = total = 0
for ch in chapters():
    if [t["no"] for t in ch["topics"]] != list(range(1, 21)):
        bad += 1
        print("WRONG NUMBERING", ch["file"])
    for t in ch["topics"]:
        total += 1
        where = f"{ch['file']} #{t['no']} {t['en']}"
        missing = [k for k in LABELS.values() if not t.get(k)]
        if missing or not t["blocks"]:
            bad += 1
            print("INCOMPLETE", where, missing)
            continue
        lang, code = t["blocks"][0]
        if lang in ("python", "sql", "bash"):
            ran += 1
            want = t["blocks"][1][1] if len(t["blocks"]) > 1 else None
            got = run(lang, code)
            if got != want:
                bad += 1
                print(f"DIFFERENT {where}\n--- doc says\n{want}\n--- really\n{got}")
print(f"{total} topics, {ran} examples run, {bad} problems")
sys.exit(bool(bad))
