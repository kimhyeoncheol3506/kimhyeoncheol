#!/usr/bin/env python3
"""wc_check 결과에서 재녹음 후보만: python3 tools/ceo/scan.py <wc.log>"""
import sys, re
for l in open(sys.argv[1], encoding="utf-8"):
    m = re.match(r"(\d+) ([\d.]+) \| (.*?) \| (.*)", l.rstrip())
    if not m: continue
    i, e, o, h = m.groups()
    no, nh = (re.findall(r"\d+", x.replace(",", "")) for x in (o, h))
    if (no and no != nh) or float(e) > 0.15: print(i, e, "|", o, "|", h)
