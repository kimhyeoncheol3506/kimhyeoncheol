# -*- coding: utf-8 -*-
"""연말 적정가 쇼츠(v2: 0~3초 큰 숫자 + 킹크랩 영상, 1품목, 30~40초) → short1.json"""
import json, os, runpy
HERE = os.path.dirname(os.path.abspath(__file__)); G = runpy.run_path(f"{HERE}/build_data.py", run_name="short"); S = G["S"]
kc, P_KC, FAIR, WARN = G["kc"], G["P_KC"], G["KC_FAIR"], G["KC_WARN"]
SS, C = [], {}
def add(t, k, c): SS.append(S(t, c=k)); C[k] = c
add(f"킹크랩 {{k:1}}에 {{e:{WARN}}}, 넘으면 바가지 주의선이에요.", "q", dict(kick="킹크랩 1kg · 주의선 (추정)", big="11만 원 ↑", size=190))
add(f"노량진 경매가는 최근 두 주 {{k:1}}에 약 {{e:{kc}}}, 지난달보다 {{pc:{P_KC}}} 올랐어요.", "a", dict(kick="노량진 활 킹크랩 경매가 · 1kg · 12/5~18", big=f"{kc:,}원<br>+{P_KC}%", size=150))
add(f"찜과 손질, 매장 비용을 더한 적정가는 {{e:{FAIR[0]}}}에서 {{e:{FAIR[1]}}} 사이로 봤어요.", "b", dict(kick="소매 적정가 · 1kg (추정)", big="9만 5천~<br>10만 원", size=150))
add("저울에 올리기 전엔, 물 좀 빼 주세요. 바구니째 재면 오백 그램 넘게 늘 수 있어요.", "c", dict(kick="저울 앞 한마디", big="물 · 바구니<br>무게 빼기", size=150))
add("전체 정리는 관련 영상에서 확인하세요.", "g", dict(t="warn"))
add("여러분은 킹크랩 {k:1}, 얼마에 사 보셨어요?", "ask", dict(t="ask", q="1kg<br>얼마에?"))
json.dump(dict(title="short1", hook="킹크랩 1kg<br>11만 원 넘으면?", market_label="노량진", cards=C, sections=[dict(id="short1", kind="short", name="short1", sentences=SS)]),
          open(f"{HERE}/short1.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for x in SS: print(x[2])
