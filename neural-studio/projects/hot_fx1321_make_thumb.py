"""hot_fx1321 어두운 에디토리얼 썸네일 A (시의성 롱폼: 환율 1,321원).
큰 숫자 하나(-8.2% = 첫 판 숫자와 같음) + 짧은 글자 '내 달러'. 검정 바탕, 강조색 빨강 하나, 실존 인물·채널 배지 없음, 오른쪽 아래(재생시간 자리) 비움.
숫자: 2025/12/30 종가 1,439.0원 → 2026/12/3 종가 1,321.3원, 달러의 원화 가치 -8.18% (채널 계산).
렌더(PIL 직접): python3 projects/hot_fx1321_make_thumb.py → assets/thumbs/hot_fx1321_thumb_A.png, _B.png(같은 그림)"""
import os
import shutil

from PIL import Image, ImageDraw, ImageFilter, ImageFont

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = os.path.join(R, "assets/fonts/BlackHanSans.ttf")
W, H = 1920, 1080
BG, RED, WHITE, GRAY = (11, 11, 13), (255, 59, 59), (244, 241, 234), (120, 124, 133)


def font(px):
    return ImageFont.truetype(F, px)


im = Image.new("RGB", (W, H), BG)
# 빨간 빛 번짐(숫자 뒤)
glow = Image.new("L", (W, H), 0)
ImageDraw.Draw(glow).ellipse((520, 330, 1700, 1000), fill=70)
glow = glow.filter(ImageFilter.GaussianBlur(160))
im = Image.composite(Image.new("RGB", (W, H), (90, 14, 14)), im, glow)
d = ImageDraw.Draw(im)

# 윗줄: 환율 1,321원 (작은 회색 숫자 + 흰 글자)
d.text((96, 80), "환율", font=font(130), fill=WHITE)
d.text((96 + d.textlength("환율 ", font=font(130)), 80), "1,321원", font=font(130), fill=RED)
# 가운데: 내 달러
d.text((96, 300), "내 달러", font=font(190), fill=WHITE)
# 큰 숫자
big = "-8.2%"
fb = font(430)
d.text((80, 520), big, font=fb, fill=RED)
# 오른쪽: 아래로 꺾이는 화살표(달러 가치 하락)
pts = [(1280, 260), (1430, 470), (1560, 400), (1760, 780)]
d.line(pts, fill=RED, width=34, joint="curve")
d.polygon([(1700, 820), (1810, 700), (1830, 860)], fill=RED)
# 아래 한 줄
d.text((100, 975), "작년 말 1,439원 대비 (계산)", font=font(56), fill=GRAY)

out_a = os.path.join(R, "assets/thumbs/hot_fx1321_thumb_A.png")
im.resize((1280, 720), Image.LANCZOS).save(out_a, optimize=True)
shutil.copy(out_a, out_a.replace("_A.png", "_B.png"))
print(out_a)
