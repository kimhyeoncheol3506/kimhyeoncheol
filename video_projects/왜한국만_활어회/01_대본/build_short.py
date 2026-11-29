# -*- coding: utf-8 -*-
"""활어회 쇼츠 '같은 광어인데 6배? 살아 있느냐 차이' (패턴 3 숫자 충격 1개) → short1.json"""
import json, os, runpy
HERE = os.path.dirname(os.path.abspath(__file__)); G = runpy.run_path(f"{HERE}/build_data.py", run_name="short"); S = G["S"]
L1, S1, X1, QL, QS, SH = G["L1"], G["S1"], G["X1"], G["QL"], G["QS"], G["SH"]
SS, C = [], {}
def add(t, k, c): SS.append(S(t, c=k)); C[k] = c
add("같은 광어인데, 값이 여섯 배 넘게 차이 납니다.", "q", dict(kick="같은 광어", big="6배?", size=260))
add(f"이번 주 노량진 새벽 경매에서 살아 있는 광어는 킬로그램당 {{e:{L1}}}.", "a", dict(kick="활어 광어 · kg 경락가", big=f"{L1:,}원", size=170))
add(f"죽은 광어, 선어는 {{e:{S1}}}이었어요.", "b", dict(kick="선어 광어 · kg 경락가", big=f"{S1:,}원", size=170))
add(f"차이는 약 {{x:{X1}}}. 살아 있느냐 아니냐만 다릅니다.", "c", dict(kick="살아 있느냐 차이", big=f"{X1}배", size=230))
add("물차와 수조로 살려서 옮기는 비용, 그리고 쫄깃한 식감을 좋아하는 한국 입맛이 만든 값이에요.", "d", dict(kick="왜?", big="물차 · 수조<br>씹는 맛", size=130))
add("반대로 일본은 하루쯤 재운 숙성회를 더 쳐줍니다. 감칠맛 성분이 그때 올라가거든요.", "e", dict(kick="일본은", big="숙성회", size=200))
add("도매 경락가 기준이에요. 왜 한국만 활어회인지, 전체 이야기는 관련 영상에서 보세요.", "g", dict(t="warn"))
add("여러분은 활어회파인가요, 숙성회파인가요?", "ask", dict(t="ask", q="활어회?<br>숙성회?"))
json.dump(dict(title="short1", hook="같은 광어인데<br>6배?", market_label="노량진", cards=C, sections=[dict(id="short1", kind="short", name="short1", sentences=SS)]),
          open(f"{HERE}/short1.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for x in SS: print(x[2])
