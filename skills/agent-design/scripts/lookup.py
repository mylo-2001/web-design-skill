"""Read single Supermind entries without opening a whole library.

  python -X utf8 lookup.py L032 SV012 C025      entries by code
  python -X utf8 lookup.py --sector 05          composition of a sector, expanded, with its palettes
  python -X utf8 lookup.py --find ραντεβού      entries that contain every word (accents ignored)
"""
import argparse
import re
import sys
import unicodedata
from pathlib import Path

REF = Path(__file__).resolve().parent.parent / "references" / "core"
CODE = re.compile(r"\b(?:[A-Z]{2}|[LC])\d{3}\b")
CHECK = "Έλεγχος • "


def blocks(name: str) -> list[tuple[str, str]]:
    text = (REF / name).read_text("utf-8")
    parts = re.split(r"^## ", text, flags=re.M)[1:]
    return [(p.partition("\n")[0].strip(), p.partition("\n")[2]) for p in parts if not p.startswith("Contents")]


def load() -> dict[str, dict[str, str]]:
    db: dict[str, dict[str, str]] = {}
    for family, body in blocks("layouts.md"):
        mobile, _, check = body.strip().partition("\n")[0].partition(CHECK)
        for code, name, design in re.findall(r"^- \*\*(L\d{3}) (.+?)\*\* · (.+)$", body, re.M):
            db[code] = {"family": family, "name": name, "design": design, "mobile": mobile.strip(), "check": check}
    for name in ("motion.md", "sections.md"):
        for title, body in blocks(name):
            prefix, count, family = re.match(r"([A-Z]{2})001–\1(\d{3}) · (.+)", title).groups()
            rules, _, check = body.strip().partition("\n")[0].partition(CHECK)
            rows = re.findall(r"^\| \d+\. (.+?) \| (?:\d+\. )?(.+?) \|$", body, re.M)
            ways = [b for _, b in rows if b != "—"]
            if len(rows) * len(ways) != int(count):
                raise ValueError(f"{name}: {prefix} gives {len(rows) * len(ways)} entries, {count} expected")
            for i, (subject, _) in enumerate(rows):
                for j, way in enumerate(ways):
                    db[f"{prefix}{i * len(ways) + j + 1:03}"] = {
                        "family": family, "subject": subject, "way": way, "rules": rules.strip(), "check": check}
    for sector, body in blocks("palettes.md"):
        for row in re.findall(r"^\| (C\d{3}) \| (.+) \|$", body, re.M):
            cells = [c.strip() for c in row[1].split("|")]
            db[row[0]] = {"sector": sector} | {
                part: f"{cells[2 * k]} with text {cells[2 * k + 1]}" for k, part in enumerate(("60%", "30%", "10%"))}
    return db


def plain(text: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFD", text.lower()) if not unicodedata.combining(c)).replace("ς", "σ")


def show(code: str, entry: dict[str, str]) -> None:
    print(code + "\n" + "\n".join(f"  {k}: {v}" for k, v in entry.items()))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("codes", nargs="*")
    ap.add_argument("--sector")
    ap.add_argument("--find")
    ap.add_argument("--limit", type=int, default=20)
    args = ap.parse_args()
    db = load()
    if args.find:
        words = plain(args.find).split()
        # the shared rules of a family would match every one of its entries, so search only the entry's own text
        own = ("name", "design", "subject", "way", "sector")
        hits = [c for c, e in db.items() if all(w in plain(" ".join(e.get(k, "") for k in own)) for w in words)]
        for c in hits[:args.limit]:
            e = db[c]
            print(c, "·", e.get("family", ""), "·", e.get("name") or e.get("subject") or e.get("sector"),
                  "→", e.get("design") or e.get("way") or e.get("10%"))
        print(f"{len(hits)} found, {min(len(hits), args.limit)} shown")
        return 0 if hits else 1
    codes = [c.upper() for c in args.codes]
    if args.sector:
        found = [(t, b) for t, b in blocks("sector-dna.md") if plain(args.sector) in plain(t)]
        if len(found) != 1:
            print("Choose one sector:", ", ".join(t for t, _ in found or blocks("sector-dna.md")))
            return 1
        title, body = found[0]
        print(title + "\n" + body.strip() + "\n")
        for a, b in re.findall(r"C(\d{3})–C(\d{3})", body):
            body += " " + " ".join(f"C{n:03}" for n in range(int(a), int(b) + 1))
        codes += list(dict.fromkeys(CODE.findall(body)))
    if not codes:
        ap.print_usage()
        return 2
    missing = [c for c in codes if c not in db]
    for c in codes:
        if c in db:
            show(c, db[c])
    if missing:
        print("No such code here:", ", ".join(missing), "(N, H, F, P are Atlas codes: see sectors.md in site-style-director)")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
