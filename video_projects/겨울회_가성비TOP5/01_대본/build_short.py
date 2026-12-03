# -*- coding: utf-8 -*-
"""겨울회 가성비 TOP5 쇼츠 '방어 kg당 16,200원, 한 달 새 -29%' (패턴 5 숫자 충격 1개) → short1.json"""
import json, os, runpy
HERE = os.path.dirname(os.path.abspath(__file__)); G = runpy.run_path(f"{HERE}/build_data.py", run_name="short"); S = G["S"]
B1, SV, VOL, JP, OK, vp = G["B1"], G["SV"], G["VOL"], G["JP"], G["OK"], G["vp"]
SS, C = [], {}
def add(t, k, c): SS.append(S(t, c=k)); C[k] = c
add(f"방어, 킬로그램당 {{e:{B1['y']}}}. 한 달 새 {{pc:{-B1['p']}}} 내렸습니다.", "q", dict(kick="노량진 방어 · kg당 경락가", big=f"{B1['y']:,}원<br>−{-B1['p']}%", size=170))
add(f"십일월 첫 주엔 {{e:{B1['x']}}}이었어요. 같은 산지, 같은 규격끼리 비교한 값입니다.", "a", dict(kick="11월 첫 주 · 같은 산지·규격", big=f"{B1['x']:,}원", size=180))
add(f"회 일 인분, 이백 그램으로 바꾸면 도매 원가가 약 {{p:{SV['방어'][0]}}}에서 {{p:{SV['방어'][1]}}}으로 내려온 셈이에요.", "b", dict(kick="회 1인분 200g · 도매 원가", big=f"{SV['방어'][0]:,}원<br>→ {SV['방어'][1]:,}원", size=130))
add(f"한 주 평균 경매 물량은 십일월 첫 주보다 {{pc:{vp('방어')}}} 늘었고, 최근 물량의 {{pc:{JP}}}는 일본산이었어요. 산지 표시는 꼭 확인하세요.", "c", dict(kick="최근 2주 · 경매 물량", big=f"+{vp('방어')}%<br>일본산 {JP}%", size=140))
add(f"이위는 점성어, 킬로그램당 {{pc:{-OK['점성어']['p']}}} 내렸어요.".replace("이위는", "2위는"), "d", dict(kick="2위 · 점성어", big=f"−{-OK['점성어']['p']}%", size=200))
add("도매 경락가, 지난 경매 기록이라 이번 주는 다를 수 있어요. 다섯 가지 전체는 관련 영상에서 보세요.", "g", dict(t="warn"))
add("여러분은 요즘 어떤 회가 당기세요?", "ask", dict(t="ask", q="방어?<br>광어?"))
json.dump(dict(title="short1", hook=f"방어 kg당<br>한 달 새 −{-B1['p']}%", market_label="노량진", cards=C, sections=[dict(id="short1", kind="short", name="short1", sentences=SS)]),
          open(f"{HERE}/short1.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for x in SS: print(x[2])
