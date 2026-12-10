# -*- coding: utf-8 -*-
"""절임배추 반값 검증 쇼츠 → short1.json"""
import json, os, runpy
HERE = os.path.dirname(os.path.abspath(__file__)); G = runpy.run_path(f"{HERE}/build_data.py", run_name="short"); S = G["S"]
JD, BD, JLY, BLY = G["JD"], G["BD"], G["JLY"], G["BLY"]
SS, C = [], {}
def add(t, k, c): SS.append(S(t, c=k)); C[k] = c
add(f"절임배추 이십 킬로그램, 가락시장 경매가 작년 {{p:{JD[0]}}}, 올해 {{p:{JD[1]}}}.", "q", dict(kick="가락시장 · 절임배추 20kg 상 · 12월 초", big=f"{JD[0]:,}원<br>→ {JD[1]:,}원", size=140))
add(f"정말 반값일까요? 작년보다 {{pc:{-JLY}}} 내렸어요. 반값에 가까운 건 신선 배추, {{pc:{-BLY}}}였습니다.", "a", dict(kick="작년 대비 · 도매가", big=f"절임 {JLY}%<br>배추 {BLY}%", size=150))
add("원인은 숫자로 설명됩니다. 가을배추 생산은 십팔 점 오 퍼센트 늘고, 김장배추 수요는 구 점 일 퍼센트 줄었어요.", "b", dict(kick="농경연 · 정부 자료", big="생산 +18.5%<br>수요 −9.1%", size=130))
add("원산지가 걱정되면 소문 대신 부정유통신고센터, 일오팔팔에 팔일일이로 확인하세요.", "c", dict(kick="공식 신고 경로", big="1588-8112", size=170))
add("도매가 기준이라 산지 직판 값은 다를 수 있어요. 전체 검증은 관련 영상에서.", "g", dict(t="warn"))
add("올해 김장, 절임배추로 하셨나요?", "ask", dict(t="ask", q="절임?<br>사 먹기?"))
json.dump(dict(title="short1", hook="절임배추<br>정말 반값?", market_label="가락시장", cards=C, sections=[dict(id="short1", kind="short", name="short1", sentences=SS)]),
          open(f"{HERE}/short1.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for x in SS: print(x[2])
