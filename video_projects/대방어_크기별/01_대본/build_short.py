# -*- coding: utf-8 -*-
"""대방어 크기별 쇼츠 '같은 국산 방어, kg당 15,200원 vs 8,000원' → short1.json"""
import json, os, runpy
HERE = os.path.dirname(os.path.abspath(__file__)); G = runpy.run_path(f"{HERE}/build_data.py", run_name="short"); S = G["S"]
K1, K2, RAT, C1, VLO, VHI, DRAT = G["K1"], G["K2"], G["RAT"], G["C1"], G["VLO"], G["VHI"], G["DRAT"]
SS, C = [], {}
def add(t, k, c): SS.append(S(t, c=k)); C[k] = c
add(f"같은 국산 활방어, 킬로그램당 {{e:{K1}}}과 {{e:{K2}}}.", "q", dict(kick="노량진 · 국산 활방어 · kg당 경락가", big=f"{K1:,}원<br>vs {K2:,}원", size=150))
add("경매 규격 표시만 다른데 두 배 가까이 차이 납니다.", "a", dict(kick="규격 '1미' vs '2미' · 최근 4주", big=f"약 {RAT}배", size=200))
add(f"그럼 비싼 쪽이 대방어일까요? 같은 표시 안에서도 하루 평균이 {{e:{VLO}}}에서 {{e:{VHI}}}까지 출렁였어요.", "b", dict(kick="국산 '1미' · 하루 평균", big=f"{VLO:,}원<br>~ {VHI:,}원", size=130))
add("경매 기록엔 무게가 없어서, 대방어라고 단정할 순 없습니다. 살 땐 이름 말고 무게와 산지를 물어보세요.", "c", dict(kick="고르는 법 한 줄", big="무게<br>+ 산지", size=190))
add("도매 경락가, 지난 기록이라 이번 주는 다를 수 있어요. 전체는 관련 영상에서 보세요.", "g", dict(t="warn"))
add("여러분은 방어 살 때 뭘 물어보세요?", "ask", dict(t="ask", q="무게?<br>산지?"))
json.dump(dict(title="short1", hook=f"같은 방어<br>kg당 {RAT}배 차이", market_label="노량진", cards=C, sections=[dict(id="short1", kind="short", name="short1", sentences=SS)]),
          open(f"{HERE}/short1.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for x in SS: print(x[2])
