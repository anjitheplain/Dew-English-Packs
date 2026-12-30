#!/usr/bin/env python3
"""Validate standalone Dew English question packs; vocabulary coverage is advisory."""
import argparse
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
TOKEN = re.compile(r"[A-Za-z]+(?:[’'-][A-Za-z]+)*")

def norm(s):
    return s.strip().lower().replace("’", "'")

def text_ok(v):
    return isinstance(v, str) and bool(v.strip()) and len(v.encode("utf-16-le")) // 2 <= 5000

def read(path):
    raw = path.read_bytes()
    if len(raw) > 2_000_000:
        raise ValueError("file exceeds 2,000,000 bytes")
    def unique_pairs(pairs):
        obj = {}
        for key, val in pairs:
            if key in obj:
                raise ValueError(f"duplicate JSON key: {key}")
            obj[key] = val
        return obj
    arr = json.loads(raw.decode("utf-8-sig"), object_pairs_hook=unique_pairs)
    if not isinstance(arr, list) or not arr:
        raise ValueError("expected nonempty JSON array")
    return arr

def main():
    p = argparse.ArgumentParser(description="Validate a Dew English question pack JSON file.")
    p.add_argument("file", type=pathlib.Path)
    args = p.parse_args()
    try:
        target = args.file.resolve()
        arr = read(target)
        known = set()
        for folder in (ROOT / "examples", ROOT / "packs"):
            if folder.exists():
                for src in sorted(folder.rglob("*.json")):
                    if src.resolve() != target:
                        known.update(q["id"] for q in read(src))
        seen, warnings = set(), 0
        dist = {1: 0, 2: 0, 3: 0, 4: 0}
        for i, q in enumerate(arr, 1):
            def require(condition, message):
                if not condition:
                    raise ValueError(f"question {i}: {message}")
            require(isinstance(q, dict), "not an object")
            require(all(text_ok(q.get(k)) for k in ("id", "passage", "question", "explanation")), "missing or invalid text field")
            require(q["id"] not in known and q["id"] not in seen, f"duplicate ID {q['id']}")
            seen.add(q["id"])
            choices = q.get("choices")
            require(isinstance(choices, list) and len(choices) == 4 and all(text_ok(v) for v in choices), "expected four nonempty choices")
            require(len({norm(v) for v in choices}) == 4, "duplicate choices")
            answer = q.get("answer")
            require(type(answer) is int and 1 <= answer <= 4, "answer must be integer 1–4")
            dist[answer] += 1
            words = q.get("words")
            require(isinstance(words, dict) and all(text_ok(k) and text_ok(v) for k, v in words.items()), "new packs require words object")
            keys = {norm(w) for w in words}
            missing = {norm(w) for w in TOKEN.findall(" ".join([q["passage"], q["question"], *choices]))} - keys
            if missing:
                warnings += 1
                print(f"WARNING {q['id']}: missing vocabulary: {', '.join(sorted(missing))}")
        print(f"PASS: {len(arr)} questions; answer dist {dist}; {warnings} vocabulary coverage warnings. Review answer correctness separately.")
        return 0
    except (OSError, ValueError, KeyError, TypeError) as e:
        print(f"FAIL: {e}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    sys.exit(main())
