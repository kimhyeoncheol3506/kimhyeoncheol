# -*- coding: utf-8 -*-
"""Flow 큐에 요청 파일을 남긴다 (Claude Code / Orca 용). Aside가 Pro 계정 Flow에서 처리한다.

예) python flow_request.py --channel "역사가 지운 그날" --kind thumbnail --count 2 \
       --aspect 16:9 --out "C:\\out\\thumbs" --prompt "주제/장면/글자 두 줄"
"""
import argparse, json, os, sys, datetime, uuid

QUEUE = os.environ.get("FLOW_QUEUE", r"C:\Users\Admin\AsideTools\flow-queue")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--channel", required=True)
    ap.add_argument("--kind", choices=["thumbnail", "image", "video"], default="thumbnail")
    ap.add_argument("--count", type=int, default=2)
    ap.add_argument("--aspect", choices=["16:9", "9:16", "1:1", "4:3", "3:4"], default="16:9")
    ap.add_argument("--model", default="", help="video: veo-lite-8s(기본) | omni-360p | omni-720p")
    ap.add_argument("--seconds", type=int, default=8)
    ap.add_argument("--out", required=True, help="결과 파일을 넣을 폴더")
    ap.add_argument("--prompt", required=True)
    ap.add_argument("--by", default=os.environ.get("FLOW_REQUESTER", "claude-code"))
    a = ap.parse_args()

    if a.kind == "video":
        model = a.model or "veo-lite-8s"
        est = {"veo-lite-8s": 10, "omni-360p": a.seconds, "omni-720p": 3 * a.seconds}.get(model, 10)
    else:
        model, est = "nano-banana-pro", 0

    now = datetime.datetime.now()
    rid = now.strftime("%Y%m%d-%H%M%S-") + uuid.uuid4().hex[:4]
    req = {
        "id": rid, "created": now.isoformat(timespec="seconds"), "by": a.by,
        "channel": a.channel, "kind": a.kind, "count": a.count, "aspect": a.aspect,
        "model": model, "seconds": a.seconds if a.kind == "video" else None,
        "est_credits": est * (a.count if a.kind == "video" else 1),
        "out": a.out, "prompt": a.prompt, "status": "pending", "result": None,
    }
    inbox = os.path.join(QUEUE, "inbox")
    os.makedirs(inbox, exist_ok=True)
    os.makedirs(os.path.join(QUEUE, "done"), exist_ok=True)
    p = os.path.join(inbox, rid + ".json")
    with open(p, "w", encoding="utf-8") as f:
        json.dump(req, f, ensure_ascii=False, indent=2)
    sys.stdout.reconfigure(encoding="utf-8")
    print(p)
    print(f"예상 크레딧 {req['est_credits']} / 결과: {os.path.join(QUEUE, 'done', rid + '.json')}")

if __name__ == "__main__":
    main()
