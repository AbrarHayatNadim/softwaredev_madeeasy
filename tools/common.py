"""Reads the chapters in docs/ into simple Python dictionaries."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LABELS = {
    "In simple words": "en_what", "Easy example": "en_easy", "Real example": "en_real",
    "সহজ কথায়": "bn_what", "উদাহরণ": "bn_easy",
}


def parse(path):
    head, *parts = re.split(r"^## ", path.read_text(encoding="utf-8"), flags=re.M)
    title, _, intro = head.strip().partition("\n")
    en, bn = title.lstrip("# ").rsplit(" · ", 1)
    paras = [p.strip() for p in intro.strip().split("\n\n")]
    chapter = {"file": path.name, "slug": path.stem[3:], "no": int(path.stem[:2]),
               "en": en, "bn": bn, "intro_en": paras[0], "intro_bn": paras[1], "topics": []}
    for part in parts:
        line, _, body = part.partition("\n")
        no, name = line.split(". ", 1)
        # "ls · cd · pwd" style titles: the Bangla half starts at the first Bangla piece
        bits = name.split(" · ")
        cut = next(i for i, b in enumerate(bits) if re.search("[\u0980-\u09ff]", b))
        t = {"no": int(no), "en": " · ".join(bits[:cut]), "bn": " · ".join(bits[cut:]), "blocks": []}
        for lang, code in re.findall(r"^```(\w+)\n(.*?)^```", body, flags=re.M | re.S):
            t["blocks"].append((lang, code.rstrip("\n")))
        prose = re.sub(r"^```.*?^```", "", body, flags=re.M | re.S)
        for label, text in re.findall(r"^\*\*(.+?):\*\* (.+)$", prose, flags=re.M):
            t[LABELS[label]] = text
        chapter["topics"].append(t)
    return chapter


def chapters():
    return [parse(p) for p in sorted((ROOT / "docs").glob("0*.md"))]
