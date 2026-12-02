#!/usr/bin/env python3
"""완성본(묶음 mp4)에서 문장 하나만 다시 녹음해 갈아 끼운다 — 작업 폴더(tts·voice.wav·stem)를 이미 지운 편용.

사용: cd .claude/skills/reachmora-2d-longform && QWEN_TTS_HOME=~/.cache/yeouido-tts \
      python3 /…/neural-studio/tools/ceo/patch_sentence.py <P> <원본 mp4> <출력 mp4> <문장번호> '<원문>=<읽는 대로>' '<꼭 들릴 표기1|표기2>' [--takes 12]
1) 엔진의 배경음악·효과음을 같은 난수로 다시 만들고(완성본 소리를 목소리 대용으로 써 크기·더킹을 맞춤),
   문장 앞뒤 쉼 구간에서 완성본과 비교해 배율을 맞춘다(남는 소리로 재현 정확도 확인).
2) 문장 구간 = 다시 만든 음악·효과음 + 새 녹음(옛 목소리와 같은 크기). 앞뒤 쉼에서 짧게 이어 붙인다.
3) 영상은 그대로 복사, 소리만 바꿔 저장. 새 녹음은 받아쓰기(medium)에 꼭 들릴 표기가 있어야 고른다.
"""
import sys, os, re, json, subprocess, difflib
from pathlib import Path
import numpy as np, soundfile as sf
sys.path.insert(0, os.getcwd())
NS = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(NS)); sys.path.insert(0, str(NS / "shorts"))
from engine import audio as EA
from engine.render import setup, _G, whip_flags
from engine.shots import build as build_shot

P, SRC, OUT, I = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
orig, say = sys.argv[5].split("=", 1); MUST = sys.argv[6].split("|")
NT = int(sys.argv[sys.argv.index("--takes") + 1]) if "--takes" in sys.argv else 12
SR = EA.SR

# ---- 완성본 소리
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", SRC, "-vn", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
AF = np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).copy(); del raw

# ---- 음악·효과음 다시 만들기(engine.audio.build 와 같은 순서·난수, 목소리 = 완성본 소리)
setup(P); tl = _G["tl"]; story = _G["story"]; mood = story.get("mood", "mystery")
L = tl.duration; N = int(L * SR) + SR
mutes = [(s["t0"], s["t1"]) for s in tl.shots if s["silent"] and s["spec"].get("kind") == "title"]
music = EA.music_bed(L, mood, mutes)[:N]; sfx = np.zeros((N, 2)); whips = whip_flags(tl); rng = EA.rng
for (a, b) in mutes: EA.place(sfx, EA.boom(), a, .6)
for i, s in enumerate(tl.shots):
    if whips[i]: EA.place(sfx, EA.whoosh(.45), s["t1"] - .3, .45, rng.uniform(-.3, .3))
    if s["spec"].get("kind") == "title" and not s["silent"]: EA.place(sfx, EA.boom(), s["t0"], .4)
    shot = build_shot(s, tl, _G["cast"], _G["env"])
    for name, t in shot.sfx_events():
        if name == "steps":
            walk_d = (s["t1"] - s["t0"]) if any(a.walk for a in shot.actors) else 1.1
            for k in range(int(walk_d / .285)): EA.place(sfx, EA.step(), t + .1 + k * .285, .35, -.4 + .03 * k)
        elif name == "tick":
            for k in range(18): EA.place(sfx, EA.tick(), t + .05 + k * .07, .35, .2)
        elif name in EA.SFX: EA.place(sfx, EA.SFX[name](), t, .8 if name != "thud" else 1.0, rng.uniform(-.3, .3))
    if shot.pol: EA.place(sfx, EA.sting(), shot.pol["t"], .5)
sfx += (EA.lp(rng.standard_normal(N), 400) * 0.003)[:, None]
vm = np.zeros(N); n = min(N, len(AF)); vm[:n] = np.abs(AF[:n]).mean(1); env = EA.lp(vm, 6, 1); gate = env > np.percentile(env[env > 0], 40) * .5
vref = np.sqrt(np.mean(AF[:n][gate[:n]].astype(np.float64) ** 2)); del vm; mref = np.sqrt(np.mean(music[np.abs(music).mean(1) > 1e-5] ** 2)) + 1e-9
music *= vref * 10 ** (-17.0 / 20) / mref
speech = np.clip(env / (np.percentile(env[gate], 50) + 1e-9), 0, 1)
music[:int(.4 * SR)] *= (np.arange(int(.4 * SR)) / SR / .4)[:, None]  # 끝 페이드는 문장 구간과 무관
srms = np.sqrt(np.mean(sfx[np.abs(sfx).mean(1) > 1e-3] ** 2)) + 1e-9
sfx *= vref * 10 ** (-9.0 / 20) / srms

# ---- 문장 위치(출력 시각)
T = json.load(open(os.path.join(P, "timing.json"), encoding="utf-8")); S = {s["i"]: s for s in T["sentences"]}
va = S[I]["start"] + (0.06 if S[I]["start"] > 0 else 0); slot = S[I]["end"] - S[I]["start"]
o = tl.out(va); a0 = int((o - 0.20) * SR); a1 = int((tl.out(S[I]["end"]) + 0.38) * SR)
# 앞뒤 쉼(목소리 없음)에서 배율 맞추기: 더킹은 쉼에서 거의 1
gp = np.r_[int((o - 0.40) * SR):int((o - 0.08) * SR), int((tl.out(S[I]["end"]) + 0.02) * SR):int((tl.out(S[I]["end"]) + 0.30) * SR)]
# 완성본(AAC)은 다시 만든 소리보다 몇 ms 늦다(인코더 지연) → 쉼 구간에서 지연을 찾아 맞춘다
Y = AF[gp].astype(np.float64); best = None
for lag in range(0, 1200):
    M = music[gp - lag] + sfx[gp - lag]; c = float((M * Y).sum() / ((M * M).sum() + 1e-12))
    r = 10 * np.log10((((Y - c * M) ** 2).mean() + 1e-15) / ((Y ** 2).mean() + 1e-15))
    if best is None or r < best[0]: best = (r, lag, c)
r_db, LAG, c = best
print(f"지연 {LAG}샘플, 쉼 구간 음악 배율 c={c:.3f}, 재현 뒤 남는 소리 {r_db:+.1f} dB (낮을수록 정확)", flush=True)
if r_db > -12: sys.exit("음악·효과음 재현이 부정확해 중단(남는 소리가 큼)")
# 문장 구간의 더킹 재현: 옛 목소리 = 완성본 - 음악(더킹 적용). 더킹은 완성본 소리 기준으로 다시 계산
duck = 1 - .45 * EA.lp(speech, 3, 1).clip(0, 1)
w0, w1 = a0 - LAG, a1 - LAG          # 지연만큼 앞의 재현 소리가 완성본 a0~a1 에 해당
bed = c * (music[w0:w1] * duck[w0:w1, None] + sfx[w0:w1])
del music, sfx, duck, speech, env, gate
oldv = AF[a0:a1] - bed

# ---- 새 녹음
from facetube import textnorm, audio as A
from facetube.voice import Voice
from facetube.textnorm import to_speech
from faster_whisper import WhisperModel
textnorm.SAY_AS.update({orig: say})
sa = Path(P) / "say_as.json"
if sa.exists(): textnorm.SAY_AS.update(json.load(open(sa, encoding="utf-8"))); textnorm.SAY_AS.update({orig: say})
W = WhisperModel("medium", device="cpu", compute_type="int8", cpu_threads=2)
norm = lambda s: re.sub(r"[^가-힣0-9a-zA-Z]", "", s)
def hear(x, sr):
    m = int(len(x) * 16000 / sr); a = np.interp(np.linspace(0, len(x) - 1, m), np.arange(len(x)), x).astype("float32")
    return " ".join(s.text for s in W.transcribe(a, language="ko", beam_size=3)[0]).strip()
v = Voice(backend="voicebox", voice=["여의도여자", "엠마"], speed=1.15, cer_retry=0.35)
text = S[I]["text"]; best = None; rep = []
for k in range(NT):
    v.speed = 1.15 if k < NT - 2 else 1.22; v.seed_base = 301 + 23 * k
    x, info = v.say(text); xsr = A.SR
    h = hear(x, xsr); over = len(x) / xsr - slot; ok = any(norm(m) in norm(h) for m in MUST)
    e = 1 - difflib.SequenceMatcher(None, norm(text), norm(h)).ratio()
    rep.append(dict(k=k + 1, heard=h, over=round(over, 2), ok=ok, cer=round(e, 3))); print(f"  후보{k + 1} 일치={ok} 넘침={over:+.2f}초 | {h}", flush=True)
    if ok and over <= 0.38 and (best is None or e < best[3]): best = (x, xsr, h, e, over)
    if best and best[3] == 0: break
json.dump(rep, open(os.path.join(P, f"patch_{I}_report.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
if not best: sys.exit("받아쓰기에 꼭 들릴 표기가 맞는 후보가 없음 — 완성본 그대로 둠")
x, xsr, h, e, over = best
from scipy.signal import resample_poly
from math import gcd
g_ = gcd(SR, xsr); x = resample_poly(x, SR // g_, xsr // g_)
nv = np.zeros_like(oldv); s0 = int(0.20 * SR)
seg = np.stack([x, x], 1)[: len(nv) - s0]; nv[s0:s0 + len(seg)] = seg
k_ = np.sqrt((oldv ** 2).mean() / ((nv ** 2).mean() + 1e-12)); nv *= k_
new = bed + nv
# 순간 최대치를 앞뒤 완성본 수준으로 묶는다(새 녹음이 더 튀면 그 구간만 리미터)
lim = float(np.abs(AF[max(0, a0 - 10 * SR):a0]).max()); pk_ = np.abs(new).max(1)
if pk_.max() > lim:
    from scipy.ndimage import minimum_filter1d, uniform_filter1d
    gl = np.minimum(1.0, lim / (pk_ + 1e-9)); gl = minimum_filter1d(gl, int(0.008 * SR)); gl = uniform_filter1d(gl, int(0.004 * SR))
    new = new * np.minimum(gl, 1.0)[:, None]; print(f"리미터: 최대 {pk_.max():.2f} → {np.abs(new).max():.2f} (기준 {lim:.2f})", flush=True)
fade = int(0.03 * SR); w = np.ones(len(new)); w[:fade] = np.linspace(0, 1, fade); w[-fade:] = np.linspace(1, 0, fade)
out = AF; out[a0:a1] = AF[a0:a1] * (1 - w[:, None]) + new * w[:, None]
pk = np.abs(out).max(); print(f"새 녹음 선택: 넘침 {over:+.2f}초, 받아쓰기 '{h}', 크기 배율 {k_:.3f}, 최대 {20 * np.log10(pk):.1f} dBFS", flush=True)
wav = OUT + ".wav"; sf.write(wav, out.astype(np.float32), SR)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", SRC, "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k",
                "-shortest", "-movflags", "+faststart", OUT], check=True)
os.remove(wav)
# 갈아 끼운 구간 다시 받아쓰기(최종 확인)
chk = out[a0:a1].mean(1); print("최종 구간 받아쓰기:", hear(chk.astype(np.float32), SR), flush=True)
