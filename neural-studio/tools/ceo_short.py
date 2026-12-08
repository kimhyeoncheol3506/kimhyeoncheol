#!/usr/bin/env python3
"""CEO 본편 → 약 58초 세로 쇼츠 + 업로드 묶음 (2026-11-25 현철님 지정: 삼성 쇼츠와 같은 형식).
사용: python3 tools/ceo_short.py <편번호> <본편 유튜브 ID 또는 -(아직 없음)> "<쇼츠 제목(#shorts 포함)>" "<위 큰 글자 1줄>" "<위 큰 글자 2줄>" [시작초] [회사명]
- 본편: release_upload/ceo/epN 조각을 git 객체에서 이어 붙여 sha256 확인 후 사용(디스크 절약, 끝나면 지움).
- 길이(2026-12-08 현철님: 25~45초): 시작초부터 44.6초 안, 36초 이후 마지막 무음(문장 끝)에서 자름(없으면 25초 이후).
  12/08부터 모든 편 마지막 2초 = '구독하면 다음 편 알림' + 본편 제목 + 채널에서 검색(card_search).
- 화면 1080x1920: 흐린 확대 배경 + 가운데 본편(16:9, 자막 포함) + 위 큰 제목 2줄 + 아래 '풀버전은 설명란 링크'.
- 마지막 2초: "전체 이야기는 / 본편 '<회사명>'에서" 큰 안내(2026-11-27부터, 판 그림은 tools/short_endcard.py card()).
  34편부터(2026-12-03): 본편 제목 그대로('○○ 몰락의 전말') + '채널에서 검색'(card_search), 아래 띠도 "풀버전은 채널에서 제목 검색".
- 묶음 release_upload/ceo/epN-shorts/: video.mp4.part000 · video.mp4.sha256 · thumb.png(1080x1920, 2MB 이하) · upload.json.
- 설명 첫 줄 '풀버전: https://youtu.be/<ID>'. READY 는 만들지 않는다(2026-11-27부터 쇼츠는 PC 스케줄러가 직접 올림)."""
import sys, os, re, json, hashlib, subprocess, glob
from PIL import Image, ImageDraw, ImageFont, ImageFilter

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FONT = os.path.join(REPO, "neural-studio/assets/fonts/BlackHanSans.ttf")
FONT2 = os.path.join(REPO, "neural-studio/assets/fonts/Pretendard-ExtraBold.otf")
n, vid, title, l1, l2 = sys.argv[1:6]
start = float(sys.argv[6]) if len(sys.argv) > 6 else 0.0
src_dir = f"release_upload/ceo/ep{n}"; dst = os.path.join(REPO, f"release_upload/ceo/ep{n}-shorts")
W = "/home/user/sh"; os.makedirs(W, exist_ok=True); os.makedirs(dst, exist_ok=True)
run = lambda *a, **k: subprocess.run(a, check=True, **k)

# 1) 본편 꺼내기 + sha 확인
src = f"{W}/ep{n}.mp4"
parts = sorted(subprocess.check_output(["git", "-C", REPO, "ls-tree", "-r", "HEAD", "--name-only", src_dir], text=True).split())
parts = [p for p in parts if ".part" in p]
with open(src, "wb") as fo:
    for p in parts: fo.write(subprocess.check_output(["git", "-C", REPO, "show", f"HEAD:{p}"]))
want = subprocess.check_output(["git", "-C", REPO, "show", f"HEAD:{src_dir}/video.mp4.sha256"], text=True).split()[0]
h = hashlib.sha256(open(src, "rb").read()).hexdigest()
assert h == want, f"본편 sha 불일치 {h[:12]} != {want[:12]}"

# 2) 자를 위치: 36~44.6초 사이 마지막 무음 시작 (2026-12-08: 쇼츠 25~45초)
out = subprocess.run(["ffmpeg", "-hide_banner", "-ss", str(start), "-t", "46", "-i", src, "-af",
                      "silencedetect=noise=-38dB:d=0.15", "-f", "null", "-"], capture_output=True, text=True).stderr
sil = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", out)]
cands = [s for s in sil if 33 <= s <= 44.6] or [s for s in sil if 25 <= s <= 44.6]
dur = (max(cands) + 0.2) if cands else 44.0

# 3) 위·아래 글자 판(투명 PNG)
def ov():
    im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    def fit(t, size):
        while True:
            f = ImageFont.truetype(FONT, size)
            if d.textlength(t, font=f) <= 1000 or size < 50: return f
            size -= 4
    y = 250
    for t, col in ((l1, (255, 255, 255)), (l2, (255, 213, 64))):
        f = fit(t, 112); w = d.textlength(t, font=f)
        d.text(((1080 - w) / 2, y), t, font=f, fill=col, stroke_width=8, stroke_fill=(0, 0, 0))
        y += 150
    f = ImageFont.truetype(FONT2, 46); t = "풀버전은 채널에서 제목 검색"
    w = d.textlength(t, font=f); d.rounded_rectangle(((1080 - w) / 2 - 36, 1500, (1080 + w) / 2 + 36, 1590), 45, fill=(217, 119, 87, 235))
    d.text(((1080 - w) / 2, 1517), t, font=f, fill=(255, 255, 255))
    f = ImageFont.truetype(FONT2, 38); t = "월급쟁이 재테크 스킬 · CEO 계보"
    w = d.textlength(t, font=f); d.text(((1080 - w) / 2, 1640), t, font=f, fill=(230, 230, 230), stroke_width=3, stroke_fill=(0, 0, 0))
    return im
ovp = f"{W}/ov{n}.png"; ov().save(ovp)
# 마지막 2초: "전체 이야기는 / 본편 '<회사명>'에서" 큰 안내 (2026-11-27 현철님 지시 — 쇼츠→본편 전환). 회사명 = 7번째 인자, 없으면 쇼츠 제목 끝 '…, 회사명 #shorts'에서 뽑음
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from short_endcard import card, card_search, search_name
company = sys.argv[7] if len(sys.argv) > 7 else re.sub(r"\s*#shorts.*$", "", title).split(",")[-1].strip().split()[-1]
# 34편부터 (2026-12-03): 마지막 2초 = 본편 제목 그대로('○○ 몰락의 전말') + '채널에서 검색'. 33편까지는 예전 안내
SEARCH = True   # 2026-12-08: 새로 만드는 쇼츠는 모두(13~30편 포함) 구독 알림 + 본편 제목 끝 카드
_long_title = json.load(open(os.path.join(REPO, src_dir, "upload.json"), encoding="utf-8"))["long"]["title"]
endcard = (lambda: card_search(search_name(_long_title) if len(search_name(_long_title)) >= 8 else _long_title)) if SEARCH else (lambda: card(company))
endp = f"{W}/end{n}.png"; endcard().save(endp)

# 4) 세로 영상
mp4 = f"{W}/short{n}.mp4"
fc = ("[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=24:3,eq=brightness=-0.28[bg];"
      "[0:v]scale=1080:-2[fg];[bg][fg]overlay=0:(H-h)/2+40[v1];[v1][1:v]overlay=0:0[v2];"
      f"[v2][2:v]overlay=0:0:enable='gte(t,{dur - 2:.2f})',format=yuv420p[v]")
run("ffmpeg", "-v", "error", "-y", "-ss", str(start), "-t", f"{dur:.2f}", "-i", src, "-loop", "1", "-i", ovp, "-loop", "1", "-i", endp,
    "-filter_complex", fc, "-map", "[v]", "-map", "0:a", "-af", f"afade=t=out:st={dur - 0.4:.2f}:d=0.4",
    "-t", f"{dur:.2f}", "-r", "30", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-c:a", "aac", "-b:a", "160k",
    "-movflags", "+faststart", mp4)

# 5) 썸네일(세로): 흐린 본편 썸네일 배경 + 가운데 본편 썸네일 + 위 큰 제목
th = Image.open(os.path.join(REPO, src_dir, [f for f in os.listdir(os.path.join(REPO, src_dir)) if f.startswith("thumb.")][0])).convert("RGB")
bg = th.resize((int(1920 * 16 / 9), 1920)).crop((int((1920 * 16 / 9 - 1080) / 2), 0, int((1920 * 16 / 9 - 1080) / 2) + 1080, 1920))
bg = bg.filter(ImageFilter.GaussianBlur(28)); bg = Image.eval(bg, lambda x: int(x * 0.6))
fg = th.resize((1080, 608)); bg.paste(fg, (0, 656)); bg = bg.convert("RGBA"); bg.alpha_composite(ov())
tp = os.path.join(dst, "thumb.png"); bg.convert("RGB").save(tp, optimize=True)
if os.path.getsize(tp) > 2_000_000:
    os.remove(tp); tp = os.path.join(dst, "thumb.jpg"); bg.convert("RGB").save(tp, quality=90)

# 6) 묶음
for f in glob.glob(os.path.join(dst, "video.mp4.part*")): os.remove(f)
run("split", "-b", "90m", "-d", "-a", "3", mp4, os.path.join(dst, "video.mp4.part"))
hh = hashlib.sha256(open(mp4, "rb").read()).hexdigest()
open(os.path.join(dst, "video.mp4.sha256"), "w").write(hh + "\n")
long_title = json.load(open(os.path.join(REPO, src_dir, "upload.json"), encoding="utf-8"))["long"]["title"]
link = f"풀버전: https://youtu.be/{vid}" if vid != "-" else "풀버전: 채널 영상 목록의 본편(아래 제목)"   # 본편 ID 아직 없으면 "-" (2026-12-02)
desc = (f"{link}\n\n{long_title}\n본편에서 CEO 계보와 숫자를 끝까지 정리했습니다.\n\n"
        "DART 공시·회사 발표·언론 보도를 바탕으로 한 교양 콘텐츠이며 투자 권유가 아닙니다. 인물은 실제 모습을 그리지 않은 일반 캐릭터입니다.\n\n"
        "#shorts #CEO #기업분석 #주식")
json.dump({"date": f"ceo-ep{n}-shorts", "long": {"file": "video.mp4", "title": title, "description": desc,
           "tags": ["shorts", "CEO", "기업분석", "주식"], "thumb": os.path.basename(tp)}, **({"main_bundle": f"ep{n}", "main_id_pending": True} if vid == "-" else {})},
          open(os.path.join(dst, "upload.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
dd = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp4], text=True))
os.remove(src)
print(f"ep{n}-shorts 길이 {dd:.1f}s 시작 {start}s sha {hh[:12]} 썸네일 {os.path.basename(tp)} → {dst}")
