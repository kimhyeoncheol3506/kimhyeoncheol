# -*- coding: utf-8 -*-
"""12월 사지 마세요 쇼츠 '크리스마스 주 킹크랩, 3만 2천 원 더' (패턴 2 숫자 충격 1개) → short1.json"""
import json, os, runpy
HERE = os.path.dirname(os.path.abspath(__file__)); G = runpy.run_path(f"{HERE}/build_data.py", run_name="short"); S = G["S"]
KC, KC2, R = G["KC"], G["KC2"], G["R"]; DG = R["대게"]["w4"]
SS, C = [], {}
def add(t, k, c): SS.append(S(t, c=k)); C[k] = c
add(f"크리스마스 주에 킹크랩 사면, 두 킬로그램 한 마리에 약 {{p:{KC2}}} 더 냅니다.", "q", dict(kick="크리스마스 주 킹크랩 · 2kg", big=f"+{KC2:,}원", size=170))
add(f"작년 노량진 경락가로, 십이월 첫 주 킹크랩은 킬로그램당 {{e:{KC['x']}}}.", "a", dict(kick="12월 첫 주 · kg당 경락가", big=f"{KC['x']:,}원", size=170))
add(f"크리스마스 주엔 {{e:{KC['y']}}}이었어요.", "b", dict(kick="크리스마스 주 · kg당 경락가", big=f"{KC['y']:,}원", size=170))
add(f"같은 산지, 같은 규격끼리 비교해서 {{pc:{KC['p']}}} 오른 겁니다.", "c", dict(kick="같은 산지·규격끼리", big=f"+{KC['d']:,}원<br>+{KC['p']}%", size=140))
add(f"같은 주 대게는 {{pc:{DG['p']}}} 오르는 데 그쳤어요.", "d", dict(kick="대신 이걸 · 같은 주 대게", big=f"+{DG['p']}%", size=170))
add("크리스마스 킹크랩은 첫 주에 미리, 아니면 대게로 바꾸는 게 덜 냈던 셈이죠.", "e", dict(kick="작년 기준", big="첫 주에 미리<br>또는 대게", size=130))
add("도매 경락가, 작년 기준이라 올해는 다를 수 있어요. 다섯 가지 전체는 관련 영상에서 보세요.", "g", dict(t="warn"))
add("여러분은 크리스마스에 뭐 드시나요?", "ask", dict(t="ask", q="킹크랩?<br>대게?"))
json.dump(dict(title="short1", hook="크리스마스 주 킹크랩<br>3만 원 더?", market_label="노량진", cards=C, sections=[dict(id="short1", kind="short", name="short1", sentences=SS)]),
          open(f"{HERE}/short1.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for x in SS: print(x[2])
