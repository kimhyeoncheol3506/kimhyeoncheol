# -*- coding: utf-8 -*-
"""메타데이터 v2 (채널_제작규칙_v2.md): topic.json의 제목·설명·출처 + 챕터 + 고정댓글 + 쇼츠
+ 장보기 링크 칸(topic.json "shop": [{"label","url"}], 쿠팡 파트너스 고지 자동) + 제목 중복·공식 점검"""
import json, os, glob, re
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
CFG = json.load(open('00_data/topic.json', encoding='utf-8')); TL = json.load(open('03_장면/timeline.json', encoding='utf-8')); meta = json.load(open('09_소재/img_final/meta.json', encoding='utf-8'))
D = json.load(open('01_대본/대본데이터.json', encoding='utf-8')); PL = "https://www.youtube.com/playlist?list=PLe7bZbwVOrCE"
ts = lambda t: f"{int(t // 60):02d}:{int(t % 60):02d}"
ch, _seen = [], set()   # 챕터: section.part 가 있으면 파트(6개) 첫 장면 시각만
for s, x in zip(TL['sections'], D['sections']):
    k = x.get('part') or x['name']
    if k in _seen: continue
    _seen.add(k); ch.append(f"{ts(0 if not ch else s['start'])} {k}")
SHOP = CFG.get("shop") or []
DISC = "이 포스팅은 쿠팡 파트너스 활동의 일환으로, 이에 따른 일정액의 수수료를 제공받습니다."
shop_txt = ("🛒 이번 편 장보기 링크 (도매가 기준으로 고른 상품)\n" + "".join(f"- {x['label']}: {x['url']}\n" for x in SHOP) + DISC + "\n\n") if SHOP else ""
desc = (CFG["desc"] + "\n\n" + shop_txt + "⏱ 챕터\n" + "\n".join(ch) + "\n\n📰 출처\n" + "".join(f"- {x}\n" for x in CFG["sources"]) + "\n" + CFG["note"] + "\n"
        "※ 화면 속 영상은 무료 스톡 영상(Mixkit)이며 실제 노량진 시장 화면이 아닙니다. 출처는 고정댓글에 있습니다. 내레이션은 AI 음성(여의도남자)입니다.\n\n"
        f"💬 {CFG['ask']}\n📅 노량진·가락시장 등 전국 시장 이야기와 도매가를 정리합니다.\n\n{CFG['hashtags']}\n\n▶ 시세 재생목록: {PL}\n")
open('05_메타데이터/설명란_업로드용.txt', 'w', encoding='utf-8').write(desc)
pin = [CFG["titles"][0]] + ([shop_txt.strip(), ""] if SHOP else []) + ["📰 출처"] + [f"- {x}" for x in CFG["sources"]] + [CFG["note"], f"▶ 시세 재생목록 {PL}", "", "🎬 영상 출처 (Mixkit 무료 스톡 영상 · Mixkit Free License)"] + [f"- \"{m.get('title', '')[:60]}\" by {m.get('creator') or 'unknown'} ({m.get('license', '').upper()} {m.get('license_version', '') or ''}) {m.get('foreign', '')}" for m in meta]
open('05_메타데이터/고정댓글.txt', 'w', encoding='utf-8').write("\n".join(pin) + "\n")
open('05_메타데이터/제목_후보 3개.txt', 'w', encoding='utf-8').write("".join(f"{i + 1}. {t}\n" for i, t in enumerate(CFG["titles"])))
open('05_메타데이터/쇼츠_제목_설명.txt', 'w', encoding='utf-8').write(f"제목: {CFG['short_title']}\n설명:\n{CFG['short_desc']}\n" + (f"🛒 {SHOP[0]['label']}: {SHOP[0]['url']}\n{DISC}\n" if SHOP else "") + f"▶ 본편: {CFG['titles'][0]}\n▶ 시세 재생목록 {PL}\n")
print("\n".join(ch))
# ── 제목 점검: 행동/숫자 앞쪽, 기존 편과 중복 금지 ──
me = os.path.basename(HERE); old = []
for f in glob.glob(os.path.join(HERE, "../../upload_ready/*/제목_3안.txt")) + glob.glob(os.path.join(HERE, "../../upload_ready/*/쇼츠_제목_설명.txt")):
    if f"/{me}/" in f: continue
    old += [re.sub(r"^(\d\.|제목:)\s*", "", l).strip() for l in open(f, encoding="utf-8") if l.strip()][:3]
norm = lambda s: re.sub(r"[^가-힣0-9a-zA-Z]", "", s)
for t in CFG["titles"][:1] + [CFG["short_title"]]:
    if not re.search(r"\d", t[:15]): print("⚠ 제목 앞 15자에 숫자 없음:", t)
    for o in old:
        if norm(o) and (norm(o) == norm(t) or norm(o)[:12] == norm(t)[:12]): print("⚠ 기존 제목과 겹침:", t, "↔", o)
