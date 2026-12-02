#!/usr/bin/env python3
"""짝꿍 쇼츠 설명란의 본편 링크 채우기 (본편 공개 뒤, PC 큐가 기록한 유튜브 ID로).

사용: python3 neural-studio/tools/ceo/fill_short_link.py <편번호> <본편 유튜브 ID>
  예) python3 neural-studio/tools/ceo/fill_short_link.py 31 AbCdEfGhIjK
- release_upload/ceo/ep<N>-shorts/upload.json 의 설명 첫 줄 "풀버전: 채널 영상 목록의 본편(아래 제목)" 을
  "풀버전: https://youtu.be/<ID>" 로 바꾸고, main_id_pending 을 지우고 main_id 를 남긴다.
- 영상·썸네일·sha 는 그대로. 이미 올라간 쇼츠면 PC 업로더가 설명만 고친다(영상 다시 올리지 않음).
- ID는 유튜브 형식(영문·숫자·-_ 11자)만 받는다.
"""
import sys, os, re, json

n, vid = sys.argv[1], sys.argv[2].strip()
m = re.search(r"(?:youtu\.be/|v=|shorts/)?([A-Za-z0-9_-]{11})$", vid)
if not m: sys.exit(f"유튜브 ID 형식이 아님: {vid}")
vid = m.group(1)
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
p = os.path.join(R, f"release_upload/ceo/ep{n}-shorts/upload.json")
u = json.load(open(p, encoding="utf-8")); d = u["long"]["description"]
first, _, rest = d.partition("\n")
if not first.startswith("풀버전:"): sys.exit(f"설명 첫 줄이 '풀버전:' 이 아님: {first}")
u["long"]["description"] = f"풀버전: https://youtu.be/{vid}\n" + rest
u.pop("main_id_pending", None); u["main_id"] = vid
json.dump(u, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"ep{n}-shorts 설명 첫 줄 → 풀버전: https://youtu.be/{vid}")
