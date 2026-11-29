#!/usr/bin/env python3
"""설명란 챕터 검사 (2026-11-30 일일분석: lf01 설명에 "11:59 5." "12:54 5." 처럼 번호가 두 번 들어간 사고 방지).

사용: python3 tools/chapter_lint.py <upload.json | description.txt> [--long]
  - 묶음 도구(rm_package.py·make_upload.py)가 묶기 전에 자동으로 부른다. 문제가 있으면 묶음을 만들지 않는다.
  - 롱폼 lf 빌드(PC 쪽)도 묶기 전에 이 파일로 설명란을 검사한다.

막는 것(오류):
  1) 챕터 앞 번호 중복("5." 두 번), 번호 건너뜀·거꾸로
  2) 같은 시각 두 번, 시각이 거꾸로, 첫 챕터가 00:00이 아님, 챕터 사이 10초 미만(유튜브가 챕터를 안 만듦)
  3) 같은 챕터 이름 두 번
알려만 주는 것(경고, --long 일 때):
  4) 챕터 수가 7~10개가 아님
  5) 정보형 이름("구조", "배경", "정리", "결론" 같은 한 낱말·번호 이름) — 이야기형 이름 권장(예: "세운상가의 문지기")
"""
import sys, re, json

TS = re.compile(r"^\s*((?:\d+:)?\d{1,2}:\d\d)\s+(.*\S)\s*$")
NUM = re.compile(r"^(\d+)[.)]\s*")
INFO = set("구조 배경 정리 결론 요약 서론 도입 개요 현황 전망 분석 역사 소개 마무리 결말 원인 결과 문제 해법 시작 끝 오프닝 엔딩 인트로 아웃트로".split())


def sec(t):
    p = [int(x) for x in t.split(":")]
    return p[0] * 3600 + p[1] * 60 + p[2] if len(p) == 3 else p[0] * 60 + p[1]


def chapters(desc):
    out = []
    for line in desc.splitlines():
        m = TS.match(line)
        if m:
            out.append((sec(m.group(1)), m.group(1), m.group(2)))
    return out


def lint(desc, long=False):
    errs, warns = [], []
    ch = chapters(desc)
    if not ch:
        return errs, warns
    if ch[0][0] != 0:
        errs.append(f"첫 챕터가 00:00이 아님({ch[0][1]})")
    nums, names = [], {}
    for i, (s, t, name) in enumerate(ch):
        if i and s <= ch[i - 1][0]:
            errs.append(f"시각이 같거나 거꾸로: {ch[i - 1][1]} → {t}")
        elif i and s - ch[i - 1][0] < 10:
            errs.append(f"챕터 사이 10초 미만: {ch[i - 1][1]} → {t}")
        m = NUM.match(name)
        if m:
            nums.append((int(m.group(1)), t))
        bare = NUM.sub("", name).strip()
        if bare in names:
            errs.append(f"같은 챕터 이름 두 번: '{bare}' ({names[bare]}, {t})")
        names.setdefault(bare, t)
        if long and (bare in INFO or len(bare) <= 2):
            warns.append(f"정보형 이름 '{name}' ({t}) → 이야기형 이름 권장")
    seen = {}
    for n, t in nums:
        if n in seen:
            errs.append(f"챕터 번호 {n}. 중복: {seen[n]}, {t}")
        seen.setdefault(n, t)
    for (a, ta), (b, tb) in zip(nums, nums[1:]):
        if b != a and b != a + 1:
            errs.append(f"챕터 번호가 이어지지 않음: {ta} {a}. → {tb} {b}.")
    if long and not 7 <= len(ch) <= 10:
        warns.append(f"챕터 {len(ch)}개(권장 7~10개)")
    return errs, warns


def check_or_die(desc, where, long=False):
    errs, warns = lint(desc, long)
    for w in warns:
        print(f"[챕터 경고] {where}: {w}")
    if errs:
        for e in errs:
            print(f"[챕터 오류] {where}: {e}")
        sys.exit(f"챕터 검사 실패({len(errs)}건): {where} — 고친 뒤 다시 묶을 것")


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    long = "--long" in sys.argv
    txt = open(a[0], encoding="utf-8").read()
    if a[0].endswith(".json"):
        d = json.loads(txt)
        txt = (d.get("long") or d).get("description", "")
    check_or_die(txt, a[0], long)
    print("챕터 검사 통과:", len(chapters(txt)), "개")
