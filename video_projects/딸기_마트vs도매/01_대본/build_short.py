# -*- coding: utf-8 -*-
"""딸기 마트 vs 도매 쇼츠(v2: 0~3초 충격 숫자, 1품목, 35초) → short1.json"""
import json, os, runpy
HERE = os.path.dirname(os.path.abspath(__file__)); G = runpy.run_path(f"{HERE}/build_data.py", run_name="short"); S = G["S"]
RET, WK, GAP, JAN24, JAN25 = G["RET"], G["WK"], G["GAP"], G["JAN24"], G["JAN25"]
SS, C = [], {}
def add(t, k, c): SS.append(S(t, c=k)); C[k] = c
add(f"마트 딸기 오백 그램 {{e:{RET['d7']}}}, 경매장에선 칠천 원 안팎이었어요.", "q", dict(kick="설향 500g · 소매 평균 vs 가락 경매 환산", big=f"{RET['d7']:,}원<br>vs 7천 원", size=140))
add(f"약 {{x:{GAP}}} 차이. 운송과 포장, 매장 비용이 붙어서예요.", "a", dict(kick="차이", big=f"약 {GAP}배", size=200))
add(f"제일 싼 때는? 지난 두 시즌엔 일월 중순이 십이월 하순보다 {{pc:{-JAN24}}}에서 {{pc:{-JAN25}}} 쌌어요.", "b", dict(kick="지난 2시즌 · 가락 경매가", big=f"1월 중순<br>{JAN24}~{JAN25}%", size=150))
add("고를 땐 꼭지 쪽까지 고르게 붉은 걸로 고르세요.", "c", dict(kick="고르는 법 (농사로)", big="꼭지까지<br>붉은 것", size=160))
add("전체 정리는 관련 영상에서 확인하세요.", "g", dict(t="warn"))
add("여러분은 딸기 한 팩, 얼마까지 내 보셨어요?", "ask", dict(t="ask", q="한 팩<br>얼마까지?"))
json.dump(dict(title="short1", hook="마트 딸기<br>vs 경매장", market_label="가락시장", cards=C, sections=[dict(id="short1", kind="short", name="short1", sentences=SS)]),
          open(f"{HERE}/short1.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for x in SS: print(x[2])
