#!/usr/bin/env python3
"""이미 만든 CEO 쇼츠 묶음의 마지막 2초 안내를 "전체 이야기는 / 본편 '<회사명>'에서"로 바꾼다 (2026-11-27 현철님 지시).
사용: python3 tools/short_endcard.py <편번호> <회사명>
- release_upload/ceo/epN-shorts 조각을 git 객체에서 이어 붙여 sha 확인 → 마지막 2초에 불투명 안내판을 덮어 다시 인코딩(소리는 그대로 복사).
- 예전 안내판(70,760~1010,1160)을 완전히 덮는 같은 자리·불투명 판. 조각·sha256 을 새로 쓴다. READY 는 만들지 않는다."""
import re
import sys, os, json, hashlib, subprocess, glob
from PIL import Image, ImageDraw, ImageFont, ImageFilter
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FONT = os.path.join(REPO, "neural-studio/assets/fonts/BlackHanSans.ttf")
FONT2 = os.path.join(REPO, "neural-studio/assets/fonts/Pretendard-ExtraBold.otf")
W = "/home/user/sh"

def card(company):
    im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((60, 750, 1020, 1170), 40, fill=(217, 119, 87, 255))
    for t, y, sz in (("전체 이야기는", 790, 100), (f"본편 '{company}'에서", 930, 92)):
        while True:
            f = ImageFont.truetype(FONT, sz)
            if d.textlength(t, font=f) <= 900 or sz < 50: break
            sz -= 4
        w = d.textlength(t, font=f)
        # Black Han Sans '야' 글리프는 stroke_width 외곽선이 깨진다 → 글자 마스크를 넓혀(MaxFilter) 외곽선을 만든다
        m = Image.new("L", im.size, 0); ImageDraw.Draw(m).text(((1080 - w) / 2, y), t, font=f, fill=255)
        im.paste((0, 0, 0, 255), (0, 0), m.filter(ImageFilter.MaxFilter(11))); im.paste((255, 255, 255, 255), (0, 0), m)
    f = ImageFont.truetype(FONT2, 44); t = "▲ 화면 위 링크를 눌러 주세요"; w = d.textlength(t, font=f)
    d.text(((1080 - w) / 2, 1085), t, font=f, fill=(255, 255, 255))
    return im


def card_search(name):
    """34편부터 (2026-12-03 현철님): 설명 링크는 쇼츠에서 잘 안 눌린다 → 본편 제목을 그대로 크게 + '채널에서 검색'.
    12/04 현철님(9일차): 맨 위 줄 '구독하면 다음 편 알림' + 본편 제목. 12/08: 제목이 길면 너비에 맞춰 여러 줄(최대 3줄).
    Black Han Sans 에는 '…'·'·' 글자가 없어 공백으로 바꿔 쓴다."""
    name = re.sub(r"\s+", " ", name.replace("'", "").replace("...", " ").replace("…", " ").replace("·", " ")).strip()
    im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    def lines_for(sz):
        f = ImageFont.truetype(FONT, sz); out, cur = [], ""
        for w in name.split(" "):
            t = (cur + " " + w).strip()
            if d.textlength(f"'{t}'", font=f) <= 900 or not cur: cur = t
            else: out.append(cur); cur = w
        return out + [cur]
    sz = 96
    while sz > 52 and len(lines_for(sz)) > (1 if sz >= 88 else 3): sz -= 4
    L = lines_for(sz); lh = int(sz * 1.18)
    top = 700; h = 560 + lh * (len(L) - 1)
    d.rounded_rectangle((50, top, 1030, top + h), 40, fill=(217, 119, 87, 255))
    def outlined(t, y, sz, maxw=920, col=(255, 255, 255, 255)):
        while True:
            f = ImageFont.truetype(FONT, sz)
            if d.textlength(t, font=f) <= maxw or sz < 44: break
            sz -= 4
        w = d.textlength(t, font=f)
        m = Image.new("L", im.size, 0); ImageDraw.Draw(m).text(((1080 - w) / 2, y), t, font=f, fill=255)
        im.paste((0, 0, 0, 255), (0, 0), m.filter(ImageFilter.MaxFilter(11))); im.paste(col, (0, 0), m)
    outlined("구독하면 다음 편 알림", top + 35, 92)
    outlined("본편 제목", top + 160, 52)
    y = top + 235
    for i, t in enumerate(L):
        t = ("'" if i == 0 else "") + t + ("'" if i == len(L) - 1 else "")
        outlined(t, y, sz, maxw=940, col=(255, 228, 92, 255)); y += lh
    y += 30
    outlined("채널에서 검색", y, 80)
    f = ImageFont.truetype(FONT2, 40); t = "검색창에 위 제목을 그대로 입력하세요"; w = d.textlength(t, font=f)
    d.text(((1080 - w) / 2, y + 110), t, font=f, fill=(255, 255, 255))
    return im


def search_name(long_title):
    """본편 제목에서 검색어: '…' 뒤 부분(예: '운동회 날 … 프로스펙스 몰락의 전말' → '프로스펙스 몰락의 전말')."""
    t = long_title.replace("...", "…").split("…")[-1].strip()
    return t or long_title.strip()

if __name__ == "__main__":
    n, co = sys.argv[1], sys.argv[2]
    rel = f"release_upload/ceo/ep{n}-shorts"; dst = os.path.join(REPO, rel); os.makedirs(W, exist_ok=True)
    src = f"{W}/old{n}.mp4"
    parts = sorted(p for p in subprocess.check_output(["git", "-C", REPO, "ls-tree", "-r", "HEAD", "--name-only", rel], text=True).split() if ".part" in p)
    with open(src, "wb") as fo:
        for p in parts: fo.write(subprocess.check_output(["git", "-C", REPO, "show", f"HEAD:{p}"]))
    want = subprocess.check_output(["git", "-C", REPO, "show", f"HEAD:{rel}/video.mp4.sha256"], text=True).split()[0]
    assert hashlib.sha256(open(src, "rb").read()).hexdigest() == want, "옛 쇼츠 sha 불일치"
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src], text=True))
    cp = f"{W}/card{n}.png"; card(co).save(cp)
    out = f"{W}/new{n}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-loop", "1", "-i", cp, "-filter_complex",
                    f"[0:v][1:v]overlay=0:0:enable='gte(t,{dur - 2:.2f})':shortest=1,format=yuv420p[v]", "-map", "[v]", "-map", "0:a",
                    "-r", "30", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-c:a", "copy", "-movflags", "+faststart", "-t", f"{dur:.3f}", out], check=True)
    for f in glob.glob(os.path.join(dst, "video.mp4.part*")): os.remove(f)
    subprocess.run(["split", "-b", "90m", "-d", "-a", "3", out, os.path.join(dst, "video.mp4.part")], check=True)
    h = hashlib.sha256(open(out, "rb").read()).hexdigest(); open(os.path.join(dst, "video.mp4.sha256"), "w").write(h + "\n")
    nd = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out], text=True))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{nd - 1:.2f}", "-i", out, "-frames:v", "1", "-vf", "scale=540:-2", f"{W}/chk{n}.png"], check=True)
    os.remove(src)
    print(f"ep{n}-shorts 끝 안내 교체: 본편 '{co}' · 길이 {dur:.2f}→{nd:.2f}s · sha {h[:12]} · 확인 그림 {W}/chk{n}.png")
