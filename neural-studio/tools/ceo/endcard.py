#!/usr/bin/env python3
"""롱폼 끝 화면(같이 보기 카드) 붙이기.  python3 endcard.py <P> <src.mp4> <dst.mp4> <같이볼 썸네일.png> "<같이볼 제목>" [초=12]
마지막 장면에서 0.6초 겹쳐 넘어가 '같이 보기' 카드(썸네일+제목, 천천히 확대)를 보여 준다. 소리는 본편 음악(stem_music) 앞부분을 작게 깔고 끝에서 줄인다.
카드는 본편과 같은 형식(1080p30·aac 48k)으로 만들어 이어 붙이므로 본편은 다시 인코딩하지 않는다. 유튜브 끝 화면 요소(동영상 칸)는 스튜디오에서 이 썸네일 위에 놓는다."""
import sys, os, subprocess, tempfile, json
from PIL import Image, ImageDraw, ImageFont, ImageFilter
P, src, dst, thumb, title = sys.argv[1:6]; D = float(sys.argv[6]) if len(sys.argv) > 6 else 12.0
R = "/home/user/kimhyeoncheol"; FD = R + "/.claude/skills/reachmora-2d-longform/fonts/"
sys.path.insert(0, R + "/neural-studio/tools"); import vpattern as VP
W, H = 1920, 1080
td = tempfile.mkdtemp(dir=os.path.dirname(os.path.abspath(dst)))
def run(*a): subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)
last = f"{td}/last.png"; run("-sseof", "-0.2", "-i", src, "-frames:v", "1", "-update", "1", last)
# 카드 그림
bg = Image.new("RGB", (W, H), (246, 239, 226)); d = ImageDraw.Draw(bg)
for y in range(0, H, 6): d.line([0, y, W, y], fill=(240, 232, 216))       # 종이 결
hand = ImageFont.truetype(FD + "Gaegu-Bold.ttf", 96); body = ImageFont.truetype(FD + "Pretendard-Bold.otf", 52); small = ImageFont.truetype(FD + "Pretendard-Bold.otf", 34)
tw, th = 928, 522; tx, ty = 170, 318
sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle([tx + 14, ty + 18, tx + tw + 30, ty + th + 34], 18, fill=(60, 45, 30, 110))
bg.paste(sh.filter(ImageFilter.GaussianBlur(14)), (0, 0), sh.filter(ImageFilter.GaussianBlur(14)))
d = ImageDraw.Draw(bg); d.rounded_rectangle([tx - 16, ty - 16, tx + tw + 16, ty + th + 16], 16, fill=(255, 255, 255), outline=(58, 52, 60), width=5)
bg.paste(Image.open(thumb).convert("RGB").resize((tw, th), Image.LANCZOS), (tx, ty))
d.text((tx - 6, 168), "같이 보기", font=hand, fill=(222, 91, 65))
x2 = tx + tw + 80; words = title.split(); lines, cur = [], ""
for w_ in words:
    t = (cur + " " + w_).strip()
    if d.textlength(t, font=body) > W - x2 - 90 and cur: lines.append(cur); cur = w_
    else: cur = t
lines.append(cur)
if ", " in title and all(d.textlength(x, font=body) <= W - x2 - 90 for x in title.replace(", ", ",\n").split("\n")): lines = title.replace(", ", ",\n").split("\n")
y = ty + 120
for ln in lines: d.text((x2, y), ln, font=body, fill=(40, 36, 44)); y += 72
d.line([x2, y + 20, x2 + 120, y + 20], fill=(222, 91, 65), width=6)
d.text((x2, y + 50), "채널 본편 · 영상 목록에서", font=small, fill=(110, 100, 96))
card = f"{td}/card.png"; bg.save(card)
st = json.load(open(P + "/story.json")); fr = f"{td}/frame.png"; VP.frame_png(VP.PATTERNS[int(st["pattern"])]["frame"], VP.project_info(P, st)).save(fr)
mus = P + "/work/stem_music.wav"; N = int(D * 30)
fc = (f"[0:v]scale={W}:{H},setsar=1,fps=30,format=yuv420p[a];"
      f"[1:v]scale={W*2}:{H*2},zoompan=z='1+0.035*on/{N}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={N}:s={W}x{H}:fps=30,format=yuv420p[b];"
      f"[a][b]xfade=transition=fade:duration=0.6:offset=0[c];[c][2:v]overlay=0:0:shortest=1,format=yuv420p[v];"
      f"[3:a]volume=19dB,alimiter=limit=0.4:level=0,afade=t=in:d=0.6,afade=t=out:st={D-2.5}:d=2.5,aresample=48000[au]")
seg = f"{td}/end.mp4"
run("-loop", "1", "-t", "0.7", "-i", last, "-loop", "1", "-t", f"{D}", "-i", card, "-loop", "1", "-t", f"{D}", "-i", fr,
    "-ss", "20", "-t", f"{D}", "-i", mus, "-filter_complex", fc, "-map", "[v]", "-map", "[au]", "-t", f"{D}",
    "-c:v", "libx264", "-profile:v", "high", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-r", "30", "-video_track_timescale", "15360",
    "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-ac", "2", seg)
lst = f"{td}/list.txt"; open(lst, "w").write(f"file '{os.path.abspath(src)}'\nfile '{seg}'\n")
run("-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", "-movflags", "+faststart", dst)
os.replace(card, os.path.splitext(dst)[0] + "_endcard.png")
for f in os.listdir(td): os.remove(os.path.join(td, f))
os.rmdir(td); print(dst)
