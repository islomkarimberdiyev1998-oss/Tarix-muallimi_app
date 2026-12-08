#!/usr/bin/env python3
"""Kasb standarti: 60 ta test (md fayldan) -> questions.json, «pedagogika» bo'limi.

Ishlatish: python3 jimi/kasb60.py <Kasb_standarti_60_test.md>
"""
import json
import re
import sys

TID, TITLE = "ped-ks1", "Kasb standarti: attestatsiyaga tayyorlanish"


def uz(s):
    s = re.sub(r"([OoGg])'", "\\1‘", s)  # o‘, g‘
    s = s.replace("'", "’")              # tutuq belgisi: ta’lim
    s = re.sub(r'"([^"]*)"', "«\\1»", s)
    return s.strip()


def main(path):
    md = open(path, encoding="utf-8").read()
    body, _, rest = md.partition("## Javoblar kaliti")
    key = {int(n): "ABCD".index(l) for n, l in re.findall(r"\|\s*(\d+)\s*\|\s*([A-D])\s*", rest)}
    qs = []
    for n, q, opts in re.findall(r"\*\*(\d+)\.\s*(.+?)\*\*\n((?:- [A-D]\) .*\n?)+)", body):
        a = [uz(x) for x in re.findall(r"- [A-D]\) (.*)", opts)]
        n = int(n)
        assert len(a) == 4 and len(set(a)) == 4, n
        c = key[n]
        qs.append({"q": uz(q), "a": [a[c]] + [x for i, x in enumerate(a) if i != c], "c": 0})
    assert len(qs) == 60 == len(key), (len(qs), len(key))
    d = json.load(open("questions.json", encoding="utf-8"))
    tops = d["sections"]["pedagogika"].setdefault("topics", [])
    t = next((x for x in tops if x["id"] == TID), None)
    if not t:
        t = {"id": TID, "title": TITLE}
        tops.append(t)
    t["questions"] = qs
    json.dump(d, open("questions.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    print(TID, len(qs))


if __name__ == "__main__":
    main(sys.argv[1])
