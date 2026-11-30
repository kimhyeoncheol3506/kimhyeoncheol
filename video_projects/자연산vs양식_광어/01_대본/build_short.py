# -*- coding: utf-8 -*-
"""광어 쇼츠 '자연산이 양식보다 싸다?' (패턴 10 숫자 충격 1개 — 두 숫자 VS) → short1.json"""
import json, os, runpy
HERE = os.path.dirname(os.path.abspath(__file__)); G = runpy.run_path(f"{HERE}/build_data.py", run_name="short"); S = G["S"]
JW, OT = G["JW"], G["OT"]
SS, C = [], {}
def add(t, k, c): SS.append(S(t, c=k)); C[k] = c
add("자연산 광어가 양식보다 싸다고요?", "q", dict(kick="자연산 > 양식?", big="싸다?", size=240))
add(f"십일월 노량진 새벽 경매에서 대표 양식 산지인 제주·완도 활광어는 킬로그램당 {{e:{JW}}}.", "a", dict(kick="제주·완도 활광어 · kg 경락가", big=f"{JW:,}원", size=170))
add(f"그 밖의 국내 산지 광어는 {{e:{OT}}}이었어요.", "b", dict(kick="그 밖의 국내 산지 · kg 경락가", big=f"{OT:,}원", size=170))
add("경락 자료엔 자연산 표시가 없어 산지로 나눈 값이지만, 차이가 꽤 크죠.", "c", dict(kick="산지로 나눈 값", big=f"{JW - OT:,}원 차이", size=150))
add("전문가들은 봄 산란기엔 자연산이 오히려 싸질 때가 많다고 해요. 대신 살이 빠질 수 있죠.", "d", dict(kick="봄 산란기", big="자연산이<br>더 쌀 때도", size=140))
add("그래서 겨울엔 자연산 큰 광어, 봄엔 양식 광어가 이득일 가능성이 큽니다.".replace("그래서 ", "결국 "), "e", dict(kick="같은 돈이면", big="겨울 자연산<br>봄 양식", size=140))
add("도매 경락가 기준이에요. 세 라운드 판정 전체는 관련 영상에서 보세요.", "g", dict(t="warn"))
add("여러분은 자연산파인가요, 양식파인가요?", "ask", dict(t="ask", q="자연산?<br>양식?"))
json.dump(dict(title="short1", hook="자연산이<br>양식보다 싸다?", market_label="노량진", cards=C, sections=[dict(id="short1", kind="short", name="short1", sentences=SS)]),
          open(f"{HERE}/short1.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for x in SS: print(x[2])
