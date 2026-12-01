#!/usr/bin/env python3
"""녹음 받아쓰기 검수: python3 tools/ceo/wc_check.py <P> [--model medium]
<P>/tts/NNNN.wav 를 faster-whisper 로 받아써 대본 문장과 비교한다.
한 줄 형식: "번호 오차 | 원문 | 받아쓴 글"  (오차 = 공백·문장부호 뺀 글자 오차율)
숫자 비교: re.findall(r'\\d+', s.replace(',','')) 가 원문과 다르거나 오차 > 0.15 이면 재녹음 후보."""
import sys, os, re, json, difflib
from faster_whisper import WhisperModel
P = os.path.abspath(sys.argv[1]); a = sys.argv[2:]
M = a[a.index("--model") + 1] if "--model" in a else os.environ.get("WC_MODEL", "medium")
T = json.load(open(os.path.join(P, "timing.json"), encoding="utf-8"))["sentences"]
w = WhisperModel(M, device="cpu", compute_type="int8", cpu_threads=int(os.environ.get("WC_THREADS", "3")))
n = lambda s: re.sub(r"[\s\.,!?'\"·…:;()\-~%]", "", s)
for s in T:
    f = os.path.join(P, "tts", f"{s['i']:04d}.wav")
    segs, _ = w.transcribe(f, language="ko", beam_size=5, vad_filter=False)
    h = " ".join(x.text.strip() for x in segs)
    e = 1 - difflib.SequenceMatcher(None, n(s["text"]), n(h)).ratio()
    print(f"{s['i']} {e:.3f} | {s['text']} | {h}", flush=True)
