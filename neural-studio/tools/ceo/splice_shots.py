#!/usr/bin/env python3
"""완성된(패턴 입힌) work/video.mp4 에 다시 렌더한 장면 몇 개만 끼워 넣는다(전체 재렌더 없이).

사용: cd .claude/skills/reachmora-2d-longform && python3 /…/neural-studio/tools/ceo/splice_shots.py <P> 15,31,39
  1) 먼저 `python3 -m engine render <P> --shots 15,31,39` 로 work/segs/NNNN.mp4 를 만든다.
  2) 이 도구가 장면마다 패턴 껍데기(흑백→컬러 등급·액자)를 영상 전체 시각 기준으로 입혀 제자리에 덮어쓴다.
     (여는 도장 4초 안의 장면과 속보 티커 패턴은 다루지 않는다.)
  3) 그다음 `python3 -m engine final <P> --title v2` 로 소리와 다시 합친다(소리는 그대로).
"""
import sys, os, json, subprocess, tempfile
sys.path.insert(0, os.getcwd())
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import vpattern as VP
from engine.render import setup, _G, SEGS
from engine.kit import FPS

P = os.path.abspath(sys.argv[1]); shots = [int(x) for x in sys.argv[2].split(",")]
st = json.load(open(os.path.join(P, "story.json"), encoding="utf-8")); k = int(st["pattern"]); pat = VP.PATTERNS[k]
if pat["frame"] == "breaking": sys.exit("속보 티커 패턴은 지원하지 않음")
setup(P); tl = _G["tl"]
v = os.path.join(P, "work", "video.mp4")
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", v], capture_output=True, text=True).stdout)
td = tempfile.mkdtemp(dir=os.path.join(P, "work")); fp = os.path.join(td, "frame.png")
VP.frame_png(pat["frame"], VP.project_info(P, st)).save(fp)
inputs = ["-i", v]; fc = []; last = "0:v"
for n, i in enumerate(shots):
    s = tl.shots[i]; t0 = s["f0"] / FPS; t1 = s["f1"] / FPS
    if t0 < 4.0: sys.exit(f"장면 {i}는 여는 도장 구간(4초 안)이라 지원하지 않음")
    seg = os.path.join(P, "work", SEGS, f"{i:04d}.mp4"); sk = os.path.join(td, f"sk{n}.mp4")
    # 1) 장면 하나에 껍데기 입히기(영상 전체 시각 기준 등급 + 액자), 작은 파일로
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", seg, "-loop", "1", "-i", fp, "-filter_complex",
                    f"[0:v]setpts=PTS-STARTPTS+{t0:.4f}/TB,{VP._grade(pat['grade'], dur)},setpts=PTS-STARTPTS[g];[g][1:v]overlay=0:0:shortest=1",
                    "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", sk], check=True)
    inputs += ["-i", sk]; j = n + 1
    fc.append(f"[{j}:v]setpts=PTS-STARTPTS+{t0:.4f}/TB[s{n}];[{last}][s{n}]overlay=0:0:eof_action=pass:enable='between(t,{t0:.4f},{t1 - 0.5 / FPS:.4f})'[v{n}]"); last = f"v{n}"
    print(f"장면 {i}: {t0:.2f}~{t1:.2f}초", flush=True)
tmp = v + ".splice.mp4"
subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(fc), "-map", f"[{last}]", "-t", f"{dur:.3f}", "-an",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-r", str(FPS), tmp], check=True)
os.replace(tmp, v)
for f_ in os.listdir(td): os.remove(os.path.join(td, f_))
os.rmdir(td); print("끼워 넣기 완료 ->", v)
