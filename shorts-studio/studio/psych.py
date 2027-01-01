"""'관계의 심리' 포맷 렌더러 (v1.26, 2027-01 리셋 전략) — 롱폼 16:9 · 쇼츠 9:16 공통.

PPT 글자 나열 없이: 실사 무드 컷(비 오는 밤 카페·새벽 스마트폰) + 카톡 대화창 라이브 시뮬레이션
(타이핑 · '1' 사라짐 · Bad ✕ / Good ✓ 도장) + 심리 게이지 + 한 줄 인용.
팔레트: 딥 미드나잇 네이비 #0B101B · 웜 앰버 #F59E0B · 소프트 아이보리 #F3F4F6 · 경고 코랄 #EF4444.
자막: Pretendard Bold 52px(롱폼, 최대 2줄) / 68px(쇼츠, 한 줄), 하단 그라데이션 위 아이보리 + 앰버 강조.
오디오: 로파이 피아노+빗소리 BGM, 메시지 띵·타이핑·도장·전환 효과음.

script.json
  "concept": "psych", "format": "long"(1920x1080) | "short"(1080x1920)
  "hook": ["흰 줄", "*앰버 줄*"]   (쇼츠 상단 고정 훅 / 표지)
  "thumb_prompt", "thumb_text": ["흰 줄", "앰버 줄"]   (롱폼 썸네일: ComfyUI 실사 배경 + 좌측 글자)
  장면 visual.mode
    clip  : illust/<id>.png 전체 화면, 1.0→1.05 줌인 + 비네팅. visual.label("1단계"), visual.title
    chat  : 카톡창. visual.add=[{"from":"me"|"them","text","time"}], typing(상대 메시지 앞 입력 중),
            read_at(0~1: 내 마지막 메시지 '1'이 사라지는 시점), stamp "bad"|"good", stamp_at(0~1),
            label("BAD 카톡"), slot("top"|"bottom" 쇼츠 1:1 대비 — 이전 패널 유지)
    gauge : 심리 게이지. visual.title, visual.items=[{"label","from","to","color":"amber"|"coral"|"ivory"}]
    quote : 한 줄 인용(앰버 강조 *단어*). visual.quote
    cta   : 다음 편/본편 안내. visual.title, visual.sub
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from . import audio as A
from .core import FPS, clamp, ease_in_out, ease_out_back, ease_out_cubic, font, lerp, paste_scaled, rich_block, \
    strip_markup
from .timeline import FrameWriter, build

NAVY = (11, 16, 27)
NAVY2 = (20, 27, 42)
AMBER = (245, 158, 11)
IVORY = (243, 244, 246)
CORAL = (239, 68, 68)
GREEN = (34, 197, 94)
GRAY = (148, 156, 170)
KAKAO_ME = (254, 229, 0)
THEM = (52, 60, 78)
COLORS = {"amber": AMBER, "coral": CORAL, "ivory": IVORY, "green": GREEN}
COVER_SEC = 0.35


def wrap(text, fnt, maxw):
    lines, cur = [], ""
    for word in text.split(" "):
        cand = (cur + " " + word).strip()
        if fnt.getlength(strip_markup(cand)) <= maxw or not cur:
            cur = cand
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    out = []
    for ln in lines:  # 한 단어가 너무 길면 글자 단위로
        while fnt.getlength(strip_markup(ln)) > maxw and len(ln) > 1:
            k = len(ln)
            while k > 1 and fnt.getlength(strip_markup(ln[:k])) > maxw:
                k -= 1
            out.append(ln[:k])
            ln = ln[k:]
        out.append(ln)
    return out


def vgrad(w, h, top, bottom):
    """세로 그라데이션 RGBA (top/bottom = RGBA 튜플)."""
    a = np.linspace(0, 1, h)[:, None, None]
    arr = (np.array(top)[None, None, :] * (1 - a) + np.array(bottom)[None, None, :] * a)
    arr = np.repeat(arr, w, axis=1).astype(np.uint8)
    return Image.fromarray(arr, "RGBA")


class PsychRenderer:
    def __init__(self, project: Path):
        self.dir = project
        self.script = json.loads((project / "script.json").read_text(encoding="utf-8"))
        self.short = self.script["format"] == "short"
        self.W, self.H = (1080, 1920) if self.short else (1920, 1080)
        self.scenes, self.total = build(project, self.script)
        self.cap_font = font("semi", 68 if self.short else 52)
        self.cap_w = 940 if self.short else 1500
        self.cap_y = 1560 if self.short else 968
        self.f_msg = font("body", 38 if self.short else 40)
        self.f_small = font("body", 22 if self.short else 24)
        self.f_name = font("semi", 30)
        self._img = {}
        self._cap = {}
        self._bg = None
        self.rain = self._rain_layer()
        self._chat_state()
        self.cap_band = vgrad(self.W, 360 if self.short else 300, (0, 0, 0, 0), (0, 0, 0, 200))
        self.hook_img = self._hook_img() if self.short else None

    # ---------------- 준비 ----------------
    def _rain_layer(self):
        rng = np.random.default_rng(3)
        im = Image.new("RGBA", (self.W, self.H * 2), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        for _ in range(260 if self.short else 320):
            x, y = rng.uniform(0, self.W), rng.uniform(0, self.H * 2)
            ln = rng.uniform(18, 46)
            d.line((x, y, x - 4, y + ln), fill=(170, 190, 220, int(rng.uniform(18, 45))), width=2)
        return im

    def base_bg(self):
        if self._bg is None:
            self._bg = vgrad(self.W, self.H, NAVY + (255,), NAVY2 + (255,))
        return self._bg

    def illust(self, sid):
        if sid not in self._img:
            p = self.dir / "illust" / f"{sid}.png"
            self._img[sid] = Image.open(p).convert("RGB") if p.exists() else None
        return self._img[sid]

    def cover_fit(self, im, scale=1.0):
        W, H = self.W, self.H
        r = max(W / im.width, H / im.height) * scale
        w, h = int(im.width * r), int(im.height * r)
        im = im.resize((w, h), Image.BILINEAR)
        return im.crop(((w - W) // 2, (h - H) // 2, (w - W) // 2 + W, (h - H) // 2 + H))

    def mood_bg(self, s):
        """chat/gauge/quote 장면 배경 = 가장 가까운 앞 clip 장면 사진을 흐리고 어둡게."""
        key = ("mood", s.idx)
        if key not in self._img:
            src = None
            for x in reversed(self.scenes[: s.idx + 1]):
                if x.visual.get("mode") == "clip" and self.illust(x.id) is not None:
                    src = self.illust(x.id)
                    break
            base = self.base_bg().copy()
            if src is not None:
                ph = self.cover_fit(src).filter(ImageFilter.GaussianBlur(18)).convert("RGBA")
                base = Image.alpha_composite(ph, Image.new("RGBA", (self.W, self.H), NAVY + (205,)))
            self._img[key] = base
        return self._img[key].copy()

    def _hook_img(self):
        lines = self.script.get("hook", [])
        f = font("bold", 76)
        return rich_block([ln for ln in lines], f, IVORY, AMBER, stroke=6, stroke_fill=NAVY, line_gap=1.15)

    def _chat_state(self):
        """장면별 메시지 등장/읽음/도장 시각 계산."""
        self.chat = {}
        for s in self.scenes:
            v = s.visual
            if v.get("mode") != "chat":
                continue
            vd = max(0.5, s.voice_end - s.voice_start)
            adds = v.get("add", [])
            msgs = []
            n = max(1, len(adds))
            span = v.get("span", 0.75)
            for i, m in enumerate(adds):
                at = s.voice_start + vd * (m.get("at", span * i / n))
                msgs.append({"m": m, "at": at, "typing": m["from"] == "them" and v.get("typing", True)})
            read_t = s.voice_start + vd * v["read_at"] if "read_at" in v else None
            stamp_t = s.voice_start + vd * v.get("stamp_at", 0.86) if v.get("stamp") else None
            self.chat[s.idx] = {"msgs": msgs, "read_t": read_t, "stamp_t": stamp_t}

    # ---------------- 효과음 ----------------
    def sfx_events(self):
        ev = []
        for s in self.scenes:
            mode = s.visual.get("mode")
            if mode == "clip" and s.idx > 0:
                ev.append((s.start, "whoosh", 0.55))
            for name, off in s.data.get("sfx", []):
                ev.append((s.voice_start + off, name, 1.0))
            st = self.chat.get(s.idx)
            if st:
                for x in st["msgs"]:
                    if x["typing"]:
                        ev.append((x["at"] - 0.7, "typing", 0.7))
                    ev.append((x["at"], "ping", 0.55 if x["m"]["from"] == "me" else 0.75))
                if st["read_t"]:
                    ev.append((st["read_t"], "tick", 0.9))
                if st["stamp_t"]:
                    ev.append((st["stamp_t"], "stamp", 1.0))
        return ev

    # ---------------- 카톡 패널 ----------------
    def chat_panel(self, s, t, size, dim=0.0):
        pw, ph = size
        st = self.chat[s.idx]
        v = s.visual
        im = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((0, 0, pw - 1, ph - 1), 34, fill=(24, 30, 44, 245), outline=(60, 70, 92), width=2)
        # 헤더
        d.rounded_rectangle((0, 0, pw - 1, 92), 34, fill=(32, 40, 58))
        d.rectangle((0, 60, pw - 1, 92), fill=(32, 40, 58))
        d.ellipse((28, 20, 80, 72), fill=(90, 100, 124))
        d.text((96, 46), v.get("name", self.script.get("chat_name", "그 사람")), font=self.f_name, fill=IVORY,
               anchor="lm")
        lab = v.get("label")
        if lab:
            col = CORAL if v.get("stamp") == "bad" else GREEN if v.get("stamp") == "good" else AMBER
            lw = self.f_name.getlength(lab) + 36
            d.rounded_rectangle((pw - lw - 24, 24, pw - 24, 68), 22, fill=col)
            d.text((pw - 24 - lw / 2, 46), lab, font=self.f_name, fill=NAVY if col != CORAL else IVORY, anchor="mm")
        # 메시지 (아래부터 쌓기)
        maxw = int(pw * 0.62)
        items = []
        for x in st["msgs"]:
            if t < x["at"] - (0.7 if x["typing"] else 0):
                continue
            typing_now = x["typing"] and t < x["at"]
            lines = ["..."] if typing_now else wrap(x["m"]["text"], self.f_msg, maxw)
            k = ease_out_back(clamp((t - x["at"]) / 0.28), 1.6) if not typing_now else 1.0
            items.append((x, lines, typing_now, k))
        lh = int(self.f_msg.size * 1.32)
        y = ph - 36
        for i in range(len(items) - 1, -1, -1):
            x, lines, typing_now, k = items[i]
            me = x["m"]["from"] == "me"
            bw = max(self.f_msg.getlength(ln) for ln in lines) + 44
            bh = len(lines) * lh + 26
            y -= bh
            if y < 110:
                break
            x0 = pw - 34 - bw if me else 96
            yy = y + (1 - k) * 30
            if not me:
                d.ellipse((30, yy, 80, yy + 50), fill=(90, 100, 124))
            d.rounded_rectangle((x0, yy, x0 + bw, yy + bh), 22, fill=KAKAO_ME if me else THEM)
            if typing_now:
                for j in range(3):
                    a = 0.5 + 0.5 * math.sin(t * 9 - j * 0.9)
                    cx = x0 + bw / 2 + (j - 1) * 22
                    d.ellipse((cx - 7, yy + bh / 2 - 7, cx + 7, yy + bh / 2 + 7),
                              fill=tuple(int(lerp(120, 240, a)) for _ in range(3)))
            else:
                for j, ln in enumerate(lines):
                    d.text((x0 + 22, yy + 13 + j * lh), ln, font=self.f_msg, fill=(20, 20, 24) if me else IVORY)
            meta_x = x0 - 12 if me else x0 + bw + 12
            anc = "rb" if me else "lb"
            tm = x["m"].get("time", "")
            if me and (st["read_t"] is None or t < st["read_t"]) and not x["m"].get("read"):
                d.text((meta_x, yy + bh - 30), "1", font=font("semi", 26), fill=AMBER, anchor=anc)
            if tm:
                d.text((meta_x, yy + bh - 2), tm, font=self.f_small, fill=GRAY, anchor=anc)
            y -= 18
        if dim > 0:
            ov = Image.new("RGBA", im.size, (0, 0, 0, int(170 * dim)))
            ov.putalpha(Image.eval(im.getchannel("A"), lambda a: int(a * 0.66 * dim)))
            im = Image.alpha_composite(im, ov)
        return im

    def stamp_img(self, kind):
        key = ("stamp", kind)
        if key not in self._img:
            col = CORAL if kind == "bad" else GREEN
            text = "BAD" if kind == "bad" else "GOOD"
            f = font("impact", 96)
            tw = int(f.getlength(text))
            w, h = tw + 190, 160
            im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
            d = ImageDraw.Draw(im)
            d.rounded_rectangle((6, 6, w - 6, h - 6), 28, outline=col, width=10, fill=(12, 16, 26, 200))
            cx, cy = 80, h // 2
            if kind == "bad":
                d.line((cx - 30, cy - 30, cx + 30, cy + 30), fill=col, width=14)
                d.line((cx - 30, cy + 30, cx + 30, cy - 30), fill=col, width=14)
            else:
                d.line((cx - 34, cy + 2, cx - 8, cy + 28, cx + 34, cy - 26), fill=col, width=14, joint="curve")
            d.text((140, cy), text, font=f, fill=col, anchor="lm")
            self._img[key] = im.rotate(-8, expand=True, resample=Image.BICUBIC)
        return self._img[key]

    def draw_stamp(self, frame, s, t, center, scale=1.0):
        st = self.chat.get(s.idx)
        if not st or not st["stamp_t"] or t < st["stamp_t"]:
            return
        k = ease_out_back(clamp((t - st["stamp_t"]) / 0.22), 2.2)
        paste_scaled(frame, self.stamp_img(s.visual["stamp"]), center, lerp(1.8, 1.0, k) * scale,
                     alpha=clamp((t - st["stamp_t"]) / 0.08))

    # ---------------- 장면 그리기 ----------------
    def draw_clip(self, s, t):
        im = self.illust(s.id)
        p = clamp((t - s.start) / max(0.5, s.end - s.start))
        if im is not None:
            frame = self.cover_fit(im, lerp(1.0, 1.05, p)).convert("RGBA")
        else:
            frame = self.base_bg().copy()
        frame = Image.alpha_composite(frame, self.vignette())
        self.draw_rain(frame, t, 0.6)
        v = s.visual
        lab, title = v.get("label"), v.get("title")
        if lab or title:
            k = ease_out_cubic(clamp((t - s.start - 0.2) / 0.6))
            ov = Image.new("RGBA", frame.size, (0, 0, 0, 0))
            d = ImageDraw.Draw(ov)
            if self.short:
                cx, y = self.W / 2, 760
                anc_l = "mm"
            else:
                cx, y = 140, 420
                anc_l = "lm"
            if lab:
                f = font("semi", 44 if not self.short else 48)
                d.text((cx, y - 70 + (1 - k) * 20), lab, font=f, fill=AMBER + (int(255 * k),), anchor=anc_l)
            if title:
                f = font("bold", 84 if not self.short else 78)
                maxw = 1300 if not self.short else 940
                lines = wrap(title, f, maxw)
                for j, ln in enumerate(lines):
                    d.text((cx, y + 10 + j * 104 + (1 - k) * 24), ln, font=f, fill=IVORY + (int(255 * k),),
                           anchor=anc_l, stroke_width=4, stroke_fill=NAVY + (int(200 * k),))
                if not self.short:
                    d.rectangle((cx, y + 10 + len(lines) * 104 - 30, cx + int(160 * k), y + 10 + len(lines) * 104 - 22),
                                fill=AMBER)
            frame.alpha_composite(ov)
        return frame

    def vignette(self):
        key = "vignette"
        if key not in self._img:
            W, H = self.W, self.H
            yy, xx = np.mgrid[0:H, 0:W]
            r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
            a = np.clip((r - 0.55) / 0.9, 0, 1) * 200 + 40
            arr = np.zeros((H, W, 4), np.uint8)
            arr[..., :3] = NAVY
            arr[..., 3] = a.astype(np.uint8)
            self._img[key] = Image.fromarray(arr, "RGBA")
        return self._img[key]

    def draw_rain(self, frame, t, alpha=1.0):
        off = int((t * 900) % self.H)
        crop = self.rain.crop((0, self.H - off, self.W, 2 * self.H - off))
        if alpha < 1:
            crop.putalpha(Image.eval(crop.getchannel("A"), lambda a: int(a * alpha)))
        frame.alpha_composite(crop)

    def draw_gauge(self, frame, s, t):
        v = s.visual
        ov = Image.new("RGBA", frame.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)
        items = v.get("items", [])
        vd = max(0.5, s.voice_end - s.voice_start)
        p = ease_in_out(clamp((t - s.voice_start) / (vd * 0.7)))
        if self.short:
            x0, x1, y0, gap, bh = 110, 970, 620, 190, 40
        else:
            x0, x1, y0, gap, bh = 420, 1500, 300, 170, 44
        if v.get("title"):
            f = font("bold", 64 if not self.short else 60)
            d.text(((x0 + x1) / 2, y0 - 110), v["title"], font=f, fill=IVORY, anchor="mm")
        lf = font("semi", 44)
        for i, it in enumerate(items):
            y = y0 + i * gap
            k = clamp((t - s.start - 0.15 * i) / 0.4)
            col = COLORS.get(it.get("color", "amber"), AMBER)
            val = lerp(it.get("from", 0), it.get("to", 0), p) / 100
            d.text((x0, y), it["label"], font=lf, fill=IVORY + (int(255 * k),), anchor="ls")
            d.text((x1, y), f"{int(round(val * 100))}", font=lf, fill=col + (int(255 * k),), anchor="rs")
            d.rounded_rectangle((x0, y + 24, x1, y + 24 + bh), bh // 2, fill=(40, 48, 66, int(255 * k)))
            wv = x0 + (x1 - x0) * val
            if wv > x0 + bh:
                d.rounded_rectangle((x0, y + 24, wv, y + 24 + bh), bh // 2, fill=col + (int(255 * k),))
        frame.alpha_composite(ov)

    def draw_quote(self, frame, s, t):
        v = s.visual
        f = font("bold", 86 if not self.short else 76)
        maxw = 1400 if not self.short else 900
        lines = wrap(v.get("quote", ""), f, maxw)
        img = rich_block(lines, f, IVORY, AMBER, stroke=0, line_gap=1.25)
        k = ease_out_cubic(clamp((t - s.start - 0.15) / 0.7))
        cy = self.H * (0.42 if not self.short else 0.44)
        d = ImageDraw.Draw(frame)
        d.rectangle((self.W / 2 - 60 * k, cy - img.height / 2 - 60, self.W / 2 + 60 * k, cy - img.height / 2 - 52),
                    fill=AMBER)
        paste_scaled(frame, img, (self.W / 2, cy + (1 - k) * 20), 1.0, alpha=k)

    def draw_cta(self, frame, s, t):
        v = s.visual
        ov = Image.new("RGBA", frame.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)
        k = ease_out_cubic(clamp((t - s.start - 0.1) / 0.6))
        cy = self.H * (0.40 if not self.short else 0.52)
        if self.short and (v.get("title") or v.get("sub")):  # 쌓인 카톡 위에 글자가 겹치지 않게 카드 배경
            d.rounded_rectangle((70, cy - 170, self.W - 70, cy + 150), 36, fill=NAVY + (int(238 * k),),
                                outline=AMBER + (int(255 * k),), width=4)
        if v.get("sub"):
            d.text((self.W / 2, cy - 90), v["sub"], font=font("semi", 48), fill=AMBER + (int(255 * k),), anchor="mm")
        f = font("bold", 80 if not self.short else 72)
        lines = wrap(v.get("title", ""), f, 1500 if not self.short else 920)
        for j, ln in enumerate(lines):
            d.text((self.W / 2, cy + j * 100), ln, font=f, fill=IVORY + (int(255 * k),), anchor="mm")
        frame.alpha_composite(ov)

    # ---------------- 프레임 ----------------
    def scene_at(self, t):
        return next((x for x in self.scenes if x.start <= t < x.end), self.scenes[-1])

    def caption_img(self, text):
        if text not in self._cap:
            lines = wrap(text, self.cap_font, self.cap_w)[:2]
            self._cap[text] = rich_block(lines, self.cap_font, IVORY, AMBER, stroke=4, stroke_fill=NAVY,
                                         line_gap=1.2)
        return self._cap[text]

    def body_frame(self, s, t):
        mode = s.visual.get("mode", "quote")
        if mode == "clip":
            return self.draw_clip(s, t)
        frame = self.mood_bg(s)
        self.draw_rain(frame, t, 0.35)
        if mode == "chat":
            if self.short:
                self.draw_short_chats(frame, s, t)
            else:
                pw, ph = 760, 800
                panel = self.chat_panel(s, t, (pw, ph))
                k = ease_out_cubic(clamp((t - s.start) / 0.35))
                frame.alpha_composite(panel, (int((self.W - pw) / 2), int(70 + (1 - k) * 40)))
                self.draw_stamp(frame, s, t, (self.W / 2 + 330, 640))
        elif mode == "gauge":
            self.draw_gauge(frame, s, t)
        elif mode == "quote":
            self.draw_quote(frame, s, t)
        elif mode == "cta":
            if self.short:
                self.draw_short_chats(frame, s, t, dim_all=True)
            self.draw_cta(frame, s, t)
        return frame

    def draw_short_chats(self, frame, s, t, dim_all=False):
        """쇼츠 1:1 대비: slot top/bottom 패널을 유지하며 쌓는다."""
        pw, ph = 960, 540
        slots = {}
        for x in self.scenes[: s.idx + 1]:
            if x.visual.get("mode") == "chat":
                slots[x.visual.get("slot", "top")] = x
        for slot, x in slots.items():
            y = 430 if slot == "top" else 1000
            tt = t if x.idx == s.idx else x.end - 0.01
            dim = 0.55 if (dim_all or x.idx != s.idx) else 0.0
            if dim_all:
                dim = 0.35
            panel = self.chat_panel(x, tt, (pw, ph), dim=dim)
            k = ease_out_cubic(clamp((t - x.start) / 0.35)) if x.idx == s.idx else 1.0
            frame.alpha_composite(panel, (60, int(y + (1 - k) * 40)))
            self.draw_stamp(frame, x, tt, (300, y + 230), 0.8)  # 메시지는 우하단 → 도장은 비어 있는 좌상단

    def render_frame(self, t):
        if self.short and t < COVER_SEC:
            return self.cover()
        s = self.scene_at(t)
        frame = self.body_frame(s, t)
        lt = t - s.start
        if s.idx > 0 and lt < 0.3:  # 장면 전환 크로스페이드
            prev = self.scenes[s.idx - 1]
            pf = self.body_frame(prev, prev.end - 0.01)
            frame = Image.blend(pf, frame, ease_in_out(lt / 0.3))
        if self.short and self.hook_img is not None:
            k = ease_out_back((t - COVER_SEC) / 0.25, 2.0)
            paste_scaled(frame, self.hook_img, (self.W / 2, 230), lerp(1.1, 1.0, k) * min(1.0, 1000 / self.hook_img.width))
        frame.alpha_composite(self.cap_band, (0, self.H - self.cap_band.height))
        i, c = s.chunk_at(t)
        if c is not None and t >= s.voice_start - 0.05:
            k = ease_out_cubic(clamp((t - c.start) / 0.14))
            paste_scaled(frame, self.caption_img(c.text), (self.W / 2, self.cap_y + (1 - k) * 10), 1.0, alpha=k)
        ImageDraw.Draw(frame).rectangle((0, 0, int(self.W * t / self.total), 6), fill=AMBER)
        return frame

    def cover(self):
        """쇼츠 표지 = 0초 프레임: 상단 훅 크게 + BAD vs GOOD."""
        if "cover" not in self._img:
            frame = self.base_bg().copy()
            self.draw_rain(frame, 0.0, 0.5)
            lines = self.script.get("cover", self.script.get("hook", []))
            f = font("bold", 104)
            img = rich_block(lines, f, IVORY, AMBER, stroke=6, stroke_fill=NAVY, line_gap=1.18)
            paste_scaled(frame, img, (self.W / 2, 760), min(1.0, 980 / img.width))
            paste_scaled(frame, self.stamp_img("bad"), (self.W / 2 - 265, 1250), 0.8)
            paste_scaled(frame, self.stamp_img("good"), (self.W / 2 + 265, 1250), 0.8)
            d = ImageDraw.Draw(frame)
            d.text((self.W / 2, 1250), "vs", font=font("bold", 64), fill=IVORY, anchor="mm")
            self._img["cover"] = frame
        return self._img["cover"].copy()

    def thumbnail(self, path: Path):
        """롱폼 썸네일: illust/thumb.png(실사) + 좌측 네이비 여백에 흰 볼드 + 앰버 글자."""
        W, H = 1280, 720
        bg = self.illust("thumb")
        frame = Image.new("RGBA", (W, H), NAVY + (255,))
        if bg is not None:
            r = max(W / bg.width, H / bg.height)
            im = bg.resize((int(bg.width * r), int(bg.height * r)), Image.LANCZOS).convert("RGBA")
            frame.alpha_composite(im, ((W - im.width) // 2, (H - im.height) // 2))
        a = np.linspace(1, 0, W)[None, :] ** 1.3
        arr = np.zeros((H, W, 4), np.uint8)
        arr[..., :3] = NAVY
        arr[..., 3] = (np.clip(a * 1.5, 0, 1) * 235).astype(np.uint8)
        frame.alpha_composite(Image.fromarray(arr, "RGBA"))
        d = ImageDraw.Draw(frame)
        t1, t2 = (self.script.get("thumb_text") or ["", ""])[:2]
        def fit(text, size, maxw=780):  # 한 줄에 들어가도록 글자 크기를 줄인다 (단어 하나만 다음 줄로 넘어가는 것 방지)
            while size > 56 and d.textlength(text, font=font("bold", size)) > maxw:
                size -= 4
            return font("bold", size), size
        f1, s1 = fit(t1, 92)
        f2, s2 = fit(t2, 104)
        y = (H - (s1 * 1.2 + 24 + s2 * 1.2)) // 2
        d.text((70, y), t1, font=f1, fill=IVORY, stroke_width=4, stroke_fill=NAVY)
        y += int(s1 * 1.2) + 24
        d.text((70, y), t2, font=f2, fill=AMBER, stroke_width=4, stroke_fill=NAVY)
        frame.convert("RGB").save(path, quality=95)

    def render(self, out: Path, preview_only_frames=None):
        out.parent.mkdir(parents=True, exist_ok=True)
        if preview_only_frames:
            for ft in preview_only_frames:
                self.render_frame(ft).convert("RGB").save(out.parent / f"frame_{ft:06.2f}.png")
            return
        voices = [(s.voice_start, A.read_wav(s.audio)) for s in self.scenes if s.audio]
        bgm = A.bgm_rainpiano(self.total)
        mixed = A.mix(self.total, voices, self.sfx_events(), bgm,
                      bgm_gain=(0.55 if self.short else 0.45) if voices else 1.0, duck=0.45)
        wav = out.with_suffix(".wav")
        A.write_wav(wav, mixed)
        fw = FrameWriter(out, (self.W, self.H), wav)
        for i in range(int(self.total * FPS)):
            fw.write(self.render_frame(i / FPS))
        fw.close()
        wav.unlink()
        return out
