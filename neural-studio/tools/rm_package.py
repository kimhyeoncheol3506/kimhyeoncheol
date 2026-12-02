#!/usr/bin/env python3
"""ReachMora(v2 카툰) 편 업로드 묶음.  python3 tools/rm_package.py <P> <mp4> <thumb.png> <dst> <date>
<P>/upload_meta.json: {"pinned_comment"(선택, 고정 댓글 질문 1개), "title", "description"(줄바꿈 포함 본문), "sources":[[이름, 날짜, 제목, url]...], "tags":[...], "chapters":[[초, 제목]...]}
만드는 것: video.mp4.part000…(90MB) · video.mp4.sha256 · thumb.png(1280x720, 2MB 이하) · upload.json. READY 는 만들지 않는다."""
import sys, os, json, hashlib, subprocess, glob
from PIL import Image
P, mp4, thumb, dst, date = sys.argv[1:6]
os.makedirs(dst, exist_ok=True)
# 챕터 검사 (2026-11-30): 번호 중복·시각 순서·같은 이름이면 묶지 않는다. 롱폼은 7~10개·이야기형 이름 경고.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chapter_lint
_m0 = json.load(open(os.path.join(P, "upload_meta.json"), encoding="utf-8"))
chapter_lint.check_or_die("\n".join(f"{int(t)//60:02d}:{int(t)%60:02d} {n}" for t, n in _m0.get("chapters", [])), P, long=True)
# 트루피크 보정 (2026-11-25, Stickman Video Director b5-sound-qa 참고): -1 dBTP 넘으면 영상은 그대로 두고 소리만 낮춰 다시 묶는다.
import re as _re
_e = subprocess.run(["ffmpeg", "-hide_banner", "-i", mp4, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
_tp = [float(x) for x in _re.findall(r"Peak:\s+(-?[\d.]+) dBFS", _e)]
if _tp and _tp[-1] > -1.0:
    _g = -1.5 - _tp[-1]
    _fixed = os.path.join(os.path.dirname(os.path.abspath(mp4)), "_tpfix.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp4, "-c:v", "copy", "-af", f"volume={_g:.2f}dB", "-c:a", "aac", "-b:a", "192k",
                    "-movflags", "+faststart", _fixed], check=True)
    print(f"트루피크 {_tp[-1]} dBTP → 소리 {_g:.2f} dB 낮춤")
    mp4 = _fixed
for f in glob.glob(os.path.join(dst, "video.mp4.part*")): os.remove(f)
subprocess.run(["split", "-b", "90m", "-d", "-a", "3", mp4, os.path.join(dst, "video.mp4.part")], check=True)
h = hashlib.sha256()
with open(mp4, "rb") as f:
    for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
open(os.path.join(dst, "video.mp4.sha256"), "w").write(h.hexdigest() + "\n")
im = Image.open(thumb).convert("RGB").resize((1280, 720), Image.LANCZOS); tp = os.path.join(dst, "thumb.png"); im.save(tp, optimize=True)
if os.path.getsize(tp) > 2_000_000: os.remove(tp); tp = os.path.join(dst, "thumb.jpg"); im.save(tp, quality=92)
m = json.load(open(os.path.join(P, "upload_meta.json"), encoding="utf-8"))
# 설명 첫 2줄 (2026-12-03 현철님, 미업로드분부터): 1줄 '○○ 기억하시나요?' + 2줄 핵심 숫자 1개. 몰락의 전말(생활 추억 브랜드)에 적용
if "몰락의 전말" in m["title"] and "--skip-desc-check" not in sys.argv:
    _l = m["description"].split("\n")
    if "기억하시나요?" not in _l[0]: raise SystemExit("설명 1줄에 '기억하시나요?'가 없음: " + _l[0])
    if len(_l) < 2 or not _re.search(r"\d", _l[1]): raise SystemExit("설명 2줄에 핵심 숫자가 없음: " + (_l[1] if len(_l) > 1 else ""))
    if len(_l[0]) > 70 or len(_l[1]) > 90: raise SystemExit(f"설명 첫 2줄이 김(1줄 {len(_l[0])}자, 2줄 {len(_l[1])}자 — 70·90자 이내, 경쟁작처럼 짧게)")
def ts(s): s = int(s); return f"{s // 60:02d}:{s % 60:02d}"
desc = m["description"].rstrip() + "\n\n⏱ 챕터\n" + "\n".join(f"{ts(t)} {n}" for t, n in m["chapters"])
# 설명란 5,000바이트 안 (2026-12-02 현철님): 넘치면 출처 제목의 괄호 세부를 빼고, 그래도 넘치면 매체별 날짜 묶음으로 줄이고, 해시태그는 8개까지. 그래도 넘치면 본문을 직접 줄이라고 멈춘다.
TAIL = ("\n\n이 영상은 DART 공시와 회사 발표, 언론 보도를 바탕으로 한 교양 콘텐츠입니다. " + m.get("asof", "") +
        " 기준이며 이후 바뀔 수 있습니다. 특정 종목의 매수·매도를 권하지 않으며 투자 권유가 아닙니다. 인물은 실제 모습을 그리지 않은 일반 캐릭터입니다.")
def _src_full(): return "\n\n📚 출처\n" + "\n".join(f"· {a} {b} 「{c}」 {u}" for a, b, c, u in m["sources"])
def _src_mid(): return "\n\n📚 출처\n" + "\n".join(f"· {a} {b} 「{_re.sub(r'\s*\(.*$', '', c).strip()}」 {u}" for a, b, c, u in m["sources"])
def _src_short():
    g = {}
    for a, b, c, u in m["sources"]: g.setdefault(a.split("(")[0].strip(), []).append(b)
    return "\n\n📚 출처(매체·날짜)\n" + "\n".join(f"· {a} {', '.join(d for d in ds if d and d != '-')}".rstrip() for a, ds in g.items())
MAXB = 5000
for src, ntag in ((_src_full, None), (_src_mid, None), (_src_mid, 8), (_src_short, None), (_src_short, 8)):
    d = desc + src() + TAIL + "\n\n" + " ".join("#" + t for t in m["tags"][:ntag])
    if len(d.encode()) <= MAXB: break
else:
    raise SystemExit(f"설명란 {len(d.encode())}바이트 > {MAXB}: upload_meta.json 본문(description)을 줄일 것")
desc = d
long = {"file": "video.mp4", "title": m["title"], "description": desc, "tags": m["tags"], "thumb": os.path.basename(tp)}
# 고정 댓글 (2026-11-25, Stickman Video Director thumbnail-publishing-kit 4번): 진짜 토론을 여는 질문 1개, 지어낸 논란 금지.
if m.get("pinned_comment"):
    long["pinned_comment"] = m["pinned_comment"]
    open(os.path.join(dst, "pinned_comment.txt"), "w", encoding="utf-8").write(m["pinned_comment"] + "\n")
json.dump({"date": date, "long": long}, open(os.path.join(dst, "upload.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(dst, "조각", len(glob.glob(os.path.join(dst, "video.mp4.part*"))), "sha", h.hexdigest()[:12], "설명란", len(desc), "자", len(desc.encode()), "바이트")
