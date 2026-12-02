# -*- coding: utf-8 -*-
"""귤 유통구조 쇼츠 '귤 1kg, 경매장에선 2,800원' (패턴 8 숫자 충격 1개) → short1.json"""
import json, os, runpy
HERE = os.path.dirname(os.path.abspath(__file__)); G = runpy.run_path(f"{HERE}/build_data.py", run_name="short"); S = G["S"]
KG, BOX, YOY, FW, XR = G["KG"], G["BOX"], G["YOY"], G["FARMW"], G["XR"]
SS, C = [], {}
def add(t, k, c): SS.append(S(t, c=k)); C[k] = c
add(f"귤 일 킬로그램, 경매장에선 얼마일까요? 약 {{e:{KG}}}입니다.", "q", dict(kick="가락시장 감귤 · kg당 경락가", big=f"{KG:,}원", size=200))
add(f"최근 네 주 가락시장 감귤 오 킬로그램 상자, 상 등급 평균은 {{e:{BOX}}}이었어요.", "a", dict(kick="5kg 상자 '상' 등급 · 최근 4주", big=f"{BOX:,}원", size=170))
add(f"작년 같은 주보다 {{pc:{abs(YOY)}}} 낮은 값이에요. 올해 귤이 풍년이거든요.", "b", dict(kick="작년 같은 주보다", big=f"−{abs(YOY)}%", size=200))
add(f"그런데 공식 유통 조사로는, 소비자가 귤값 만 원을 내면 농가 몫은 약 {{e:{FW}}}입니다.".replace("그런데 ", "한편 "), "c", dict(kick="KAMIS 유통실태 2024 · 감귤", big=f"1만 원 → {FW:,}원", size=120))
add("나머지는 선별과 포장, 운송, 경매 수수료, 가게 임대료와 인건비 같은 유통비용이에요.", "d", dict(kick="유통비용 58.1%", big="선별 · 운송<br>수수료 · 가게", size=120))
add("도매 경락가와 공개 통계 기준이에요. 산지부터 마트까지 전체 흐름은 관련 영상에서 보세요.", "g", dict(t="warn"))
add("여러분은 귤을 박스로 사시나요, 봉지로 사시나요?", "ask", dict(t="ask", q="박스?<br>봉지?"))
json.dump(dict(title="short1", hook="귤 1kg<br>경매장에선?", market_label="가락시장", cards=C, sections=[dict(id="short1", kind="short", name="short1", sentences=SS)]),
          open(f"{HERE}/short1.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for x in SS: print(x[2])
