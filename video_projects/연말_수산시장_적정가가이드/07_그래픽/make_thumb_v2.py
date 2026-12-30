# -*- coding: utf-8 -*-
"""연말_수산시장_적정가가이드 썸네일: 본편 B안 1280x720 + 쇼츠 세로 1080x1920 (큰 글자, Mixkit 킹크랩 B-roll 프레임 배경)"""
import os, base64, subprocess, json
R = os.path.dirname(os.path.abspath(__file__)); F = os.path.expanduser("~/.cache/ranking-video/fonts")
b64 = lambda p, m: f"data:{m};base64," + base64.b64encode(open(p, "rb").read()).decode()
CSS = (f'@font-face{{font-family:BH;src:url({b64(F + "/BlackHanSans-Regular.ttf", "font/ttf")})}}'
       f'@font-face{{font-family:PX;src:url({b64(F + "/Pretendard-ExtraBold.otf", "font/otf")})}}'
       'body{margin:0;overflow:hidden;background:#000}.s{text-shadow:0 7px 0 #000,0 0 26px #000c}')
bgB = b64(f"{R}/bg_k1_4.jpg", "image/jpeg"); bgV = b64(f"{R}/bg_v2_7.jpg", "image/jpeg")
B = (f'<img src="{bgB}" style="position:absolute;inset:0;width:1280px;height:720px;object-fit:cover;filter:brightness(1.05) saturate(1.2)">'
     '<div style="position:absolute;inset:0;background:linear-gradient(90deg,#000000d0 0%,#00000090 50%,#00000000 82%)"></div>'
     '<div class="s" style="position:absolute;left:46px;top:30px;font:72px BH;color:#FFD640">킹크랩 1kg</div>'
     '<div class="s" style="position:absolute;left:38px;top:110px;font:250px BH;color:#fff;line-height:1;letter-spacing:-6px">11만 원</div>'
     '<div class="s" style="position:absolute;left:46px;top:372px;font:132px BH;color:#FF4B2B;line-height:1">넘으면 주의</div>'
     '<div style="position:absolute;left:46px;bottom:40px;padding:6px 26px;background:#FFD640;font:62px BH;color:#111">대방어 1인분 3.5만↑</div>'
     '<div style="position:absolute;right:24px;bottom:18px;font:24px PX;color:#ffffffcc">노량진 경매가 기준 · 적정가 추정</div>')
V = (f'<img src="{bgV}" style="position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover;filter:brightness(.95) saturate(1.2)">'
     '<div style="position:absolute;inset:0;background:linear-gradient(180deg,#000000b0 0%,#00000030 45%,#000000b0 100%)"></div>'
     '<div class="s" style="position:absolute;left:0;right:0;top:250px;text-align:center;font:130px BH;color:#FFD640">킹크랩 1kg</div>'
     '<div class="s" style="position:absolute;left:0;right:0;top:470px;text-align:center;font:330px BH;color:#fff;line-height:1;letter-spacing:-8px">11만 원</div>'
     '<div class="s" style="position:absolute;left:0;right:0;top:880px;text-align:center;font:190px BH;color:#FF4B2B">넘으면?</div>'
     '<div style="position:absolute;left:0;right:0;bottom:300px;text-align:center"><span style="padding:12px 40px;background:#FFD640;font:92px BH;color:#111">적정가 9.5만~10만</span></div>'
     '<div style="position:absolute;left:0;right:0;bottom:200px;text-align:center;font:38px PX;color:#ffffffcc">노량진 경매가 기준 · 적정가 추정</div>')
JOBS = [("썸네일_B안_1280x720", B, 1280, 720), ("쇼츠_세로썸네일_1080x1920", V, 1080, 1920)]
for n, h, w, hh in JOBS:
    open(f"{R}/{n}.html", "w", encoding="utf-8").write(f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body><div style='position:relative;width:{w}px;height:{hh}px;overflow:hidden'>{h}</div></body></html>")
js = """const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const J=JSON.parse(process.argv[2]);
for(const [n,w,h] of J){const p=await b.newPage({viewport:{width:w,height:h}});await p.goto('file://'+process.argv[1]+'/'+n+'.html');await p.waitForTimeout(800);await p.screenshot({path:process.argv[1]+'/'+n+'.png'});await p.close();}await b.close();})();"""
subprocess.run(["node", "-e", js, R, json.dumps([[n, w, h] for n, _, w, h in JOBS])], check=True)
for n, *_ in JOBS: os.remove(f"{R}/{n}.html")
print("ok")
