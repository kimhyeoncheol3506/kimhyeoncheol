# -*- coding: utf-8 -*-
"""굴값 폭락? 쇼츠 → short1.json"""
import json, os, runpy
HERE = os.path.dirname(os.path.abspath(__file__)); G = runpy.run_path(f"{HERE}/build_data.py", run_name="short"); S = G["S"]
PK, NW, DROP, WS, LY, LYP = G["PK"], G["NW"], G["DROP"], G["WS"], G["LY"], G["LYP"]
SS, C = [], {}
def add(t, k, c): SS.append(S(t, c=k)); C[k] = c
add(f"굴값 폭락? 노량진 깐굴 한 상자, 두 주 만에 {{e:{PK[1]}}}에서 {{e:{NW[1]}}}.", "q", dict(kick="노량진 깐굴(중) · 주별 평균 경락가", big=f"{PK[1]:,}원<br>→ {NW[1]:,}원", size=140))
add(f"{{pc:{-DROP}}} 내렸지만, 십일월 첫 주도 {{e:{WS[0][1]}}}이었어요.", "a", dict(kick="11월 첫 주", big=f"{WS[0][1]:,}원", size=190))
add("폭락이라기보다 김장철 정점에서 제자리로 돌아온 흐름에 가깝습니다.", "b", dict(kick="점검 결과", big="정점 → 제자리", size=150))
add("가열조리용 표시가 있으면 팔십오 도 이상, 일 분 넘게 익혀 드세요. 식약처 안내예요.", "c", dict(kick="식약처 안내", big="85℃<br>1분 이상", size=170))
add("도매 경락가 기준이라 가게 값은 다를 수 있어요. 전체 점검은 관련 영상에서.", "g", dict(t="warn"))
add("여러분은 굴, 생으로 드세요 익혀 드세요?", "ask", dict(t="ask", q="생굴?<br>굴전?"))
json.dump(dict(title="short1", hook="굴값<br>폭락?", market_label="노량진", cards=C, sections=[dict(id="short1", kind="short", name="short1", sentences=SS)]),
          open(f"{HERE}/short1.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for x in SS: print(x[2])
