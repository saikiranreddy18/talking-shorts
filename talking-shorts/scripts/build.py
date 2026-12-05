#!/usr/bin/env python3
"""Turn a plan.json into a HyperFrames project that animates on top of a talking-head video.

Usage:
  python build.py plan.json OUT_DIR            # writes OUT_DIR/index.html + assets/
  python build.py plan.json OUT_DIR --check    # only validate the plan (face safety, timing)

The plan format and every overlay type are documented in references/pattern-library.md.
"""
import json, os, re, shutil, sys, html

SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

STYLES = {
    # Varun Mayya-like: black, white line art, small yellow chips
    "mono": dict(bg="#000000", ink="#FFFFFF", sub="#9A9A9A", accent="#FFD23F", card="#FFFFFF", cardInk="#111111",
                 chipBg="rgba(0,0,0,.82)", chipInk="#FFFFFF", chipHi="#FFD23F", head="Inter", body="Inter", serif="Playfair Display",
                 numFont="Inter", hl="rgba(255,210,63,.55)"),
    # Vaibhav Sisinty-like: cinematic, lime badges, italic serif captions
    "editorial": dict(bg="#0B0B0C", ink="#FFFFFF", sub="#BDBDBD", accent="#E8875A", card="#FFFFFF", cardInk="#111111",
                      chipBg="rgba(10,10,10,.0)", chipInk="#FFFFFF", chipHi="#E8875A", head="Inter", body="Inter", serif="Newsreader",
                      numFont="Inter", hl="rgba(200,255,46,.55)"),
    # Finance With Sharan-like: cream paper, red + blue, serif numbers
    "print": dict(bg="#F2EADB", ink="#1B1B1B", sub="#6B6257", accent="#D62828", card="#FFFDF8", cardInk="#1B1B1B",
                  chipBg="#1B1B1B", chipInk="#F2EADB", chipHi="#D62828", head="Playfair Display", body="Inter", serif="Playfair Display",
                  numFont="Playfair Display", hl="rgba(255,214,0,.6)", blue="#1F4E99"),
    # Finance With Sharan, beige paper + blue data graphics (Jio-IPO look)
    "print-blue": dict(bg="#E9DFC9", ink="#14348F", sub="#5B6B8F", accent="#1E73E8", card="#FFFFFF", cardInk="#14348F",
                       chipBg="#14348F", chipInk="#FFFFFF", chipHi="#1E73E8", head="Inter", body="Inter", serif="Newsreader",
                       numFont="Inter", hl="rgba(30,115,232,.25)"),
    # Kowshik Maridi-like Telugu utility, made premium: deep navy + yellow fact boxes
    "utility-te": dict(bg="#0A1430", ink="#FFFFFF", sub="#AFC0E8", accent="#FFD400", card="#FFFFFF", cardInk="#0A1430",
                       chipBg="#FFD400", chipInk="#000000", chipHi="#0A1430", head="Poppins", body="Poppins", serif="Playfair Display",
                       numFont="Poppins", hl="rgba(255,212,0,.6)"),
}

FULL = {"pip", "checklist", "broll", "chapter", "title-word", "diagram", "bars", "donut", "waffle", "phone", "before-after", "endcard", "counter-full", "gauge"}
TELUGU = re.compile(r"[ఀ-౿]")


def is_full(o):
    return o["type"] in FULL or (o["type"] == "counter" and o.get("full", True))


def esc(s):
    return html.escape(str(s if s is not None else ""))


def tfont(text, default):
    return "'Noto Sans Telugu'" if TELUGU.search(str(text or "")) else f"'{default}'"


class Builder:
    def __init__(self, plan, out, base="."):
        self.base = base
        self.p = plan
        self.out = out
        self.W = int(plan.get("width", 1080))
        self.H = int(plan.get("height", 1920))
        self.D = float(plan["duration"])
        reg = json.load(open(os.path.join(SKILL, "references", "creators.json"), encoding="utf-8"))["creators"]
        c = reg.get(plan.get("creator", ""), {})
        if plan.get("creator") and not c.get("studied"):
            raise SystemExit(f"creator '{plan.get('creator')}' has not been studied yet: study them first (references/study-method.md)")
        plan.setdefault("style", c.get("style", "mono"))
        plan.setdefault("max_cutaway", c.get("max_cutaway", 9))
        self.S = STYLES[plan["style"]]
        f = plan.get("face") or {}
        # face box as fractions [x, y, w, h]; head = face grown for hair/chin
        self.face = f.get("face", [0.3, 0.18, 0.4, 0.22])
        self.head = f.get("head") or self.grow(self.face)
        self.html, self.js, self.css, self.audio = [], [], [], []
        self.events = []  # (kind, time) for sound effects
        self.rects = []   # (start, end, rect) of cards on screen, so captions dodge them
        self.punch_list = []
        self.assets = []
        self.warn = []
        self.n = 0

    @staticmethod
    def grow(b):
        x, y, w, h = b
        return [max(0, x - w * .12), max(0, y - h * .35), min(1, w * 1.24), min(1, h * 1.55)]

    def px(self, fx, axis):
        return round(fx * (self.W if axis == "x" else self.H))

    def asset(self, path):
        if not path:
            return ""
        if not re.match(r"^https?://", path) and not os.path.isabs(path):
            path = os.path.join(self.base, path)
        if re.match(r"^https?://", path):
            self.warn.append(f"remote media {path}: download it into the project, renders must not fetch")
            return path
        name = os.path.basename(path)
        self.assets.append((path, name))
        return "assets/" + name

    def media(self, src, cls="fill", extra=""):
        u = self.asset(src)
        if re.search(r"\.(mp4|mov|webm|m4v)$", src or "", re.I):
            cur = getattr(self, "_cur", None) or {"start": 0, "end": self.D}
            s0, e0 = float(cur["start"]), min(float(cur["end"]), self.D)
            if cur.get("type") == "split" and any(o["type"] == "split" and abs(float(o["start"]) - e0) < .06 for o in self.p["overlays"]):
                e0 = min(self.D, e0 + .4)  # keep playing under the next panel's slide
            ms = float(cur.get("media_start", 0))
            self.vid_n = getattr(self, "vid_n", 0) + 1
            return (f'<video id="fv{self.vid_n}" class="clip {cls}" data-start="{s0:.3f}" data-duration="{e0-s0:.3f}" data-media-start="{ms:.3f}" '
                    f'data-track-index="7" src="{u}" muted playsinline {extra}></video>')
        return f'<img class="{cls}" src="{u}" {extra}>'

    # ---------- zones (rects in fractions) ----------
    def zone(self, name, w=0.78, h=0.2):
        w = min(w, 0.80)
        hx, hy, hw, hh = self.head
        top_safe, bot_safe = 0.085, 0.90
        if name == "above-head":
            room = hy - top_safe - 0.015
            if room < 0.12:
                self.warn.append("not enough room above the head; card moved to 'chest'")
                return self.zone("chest", w, h)
            hh2 = min(h, room)
            return [0.46 - w / 2, top_safe + (room - hh2) / 2, w, hh2]
        if name == "chest":
            y = min(hy + hh + 0.03, 0.62)
            return [0.46 - w / 2, y, w, min(h, 0.86 - y)]
        if name == "lower":
            return [0.46 - w / 2, 0.70, w, min(h, 0.18)]
        if name == "beside":
            left_room, right_room = hx, 1 - (hx + hw)
            if max(left_room, right_room) < 0.28:
                return self.zone("chest", w, h)
            if right_room >= left_room:
                return [hx + hw + 0.02, hy, min(w, right_room - 0.04), h]
            return [max(0.02, hx - min(w, left_room - 0.04) - 0.02), hy, min(w, left_room - 0.04), h]
        if name == "badge":
            return [0.08, min(max(0.58, hy + hh + 0.015), 0.68), 0.6, 0.07]
        return [0, 0, 1, 1]

    def check_face(self, rect, label):
        cur = getattr(self, "_cur", None)
        if cur:
            self.rects.append((float(cur["start"]), float(cur["end"]), rect))
        if getattr(self, "_cur", None) and self.in_split(self._cur):
            return
        x, y, w, h = rect
        hx, hy, hw, hh = self.head
        if x < hx + hw and x + w > hx and y < hy + hh and y + h > hy:
            self.warn.append(f"{label}: overlaps the head/face zone {self.head} -> pick another zone or shrink it")

    def box(self, rect):
        x, y, w, h = rect
        return f"left:{self.px(x,'x')}px;top:{self.px(y,'y')}px;width:{self.px(w,'x')}px;"

    # ---------- overlay host ----------
    def host(self, ov, inner, z=10, full=False):
        self.n += 1
        oid = f"o{self.n}"
        s, e = float(ov["start"]), float(ov["end"])
        if e > self.D:
            self.warn.append(f"{oid} {ov['type']}: end {e} past video end {self.D}, clamped")
            e = self.D
        if e - s < 0.6:
            self.warn.append(f"{oid} {ov['type']}: shorter than 0.6 s, viewers will not read it")
        self.events.append(("full" if full else ov["type"], s))
        bg = f"background:{self.S['bg']};" if full else ""
        if "<video" in inner:
            # a timed <video> may not sit inside another timed element: host is a plain layer shown by the timeline
            self.html.append(f'<div id="{oid}" class="ov" style="position:absolute;inset:0;z-index:{z};opacity:0;{bg}">{inner}</div>')
            self.js.append(f"tl.set('#{oid}',{{opacity:1}},{s:.3f});tl.set('#{oid}',{{opacity:0}},{e:.3f});")
        else:
            self.html.append(
                f'<div id="{oid}" class="clip ov" data-start="{s:.3f}" data-duration="{e-s:.3f}" data-track-index="{1 + self.n % 3}" '
                f'style="position:absolute;inset:0;z-index:{z};{bg}">{inner}</div>')
        return oid, s, e

    def pop(self, sel, s, e, kind="up"):
        frm = {"up": "y:60,scale:.94", "down": "y:-60,scale:.94", "left": "x:-80", "right": "x:80", "scale": "scale:.6", "fade": ""}[kind]
        self.js.append(f"tl.fromTo('{sel}',{{opacity:0,{frm}}},{{opacity:1,x:0,y:0,scale:1,duration:.38,ease:'back.out(1.6)'}},{s:.3f});")
        self.js.append(f"tl.to('{sel}',{{opacity:0,y:-20,duration:.25,ease:'power2.in'}},{max(s+.4, e-.27):.3f});")

    # ---------- patterns ----------
    def p_card(self, ov):
        zone = ov.get("zone", "above-head")
        w = float(ov.get("w", 0.78))
        rect = [0.06, 0.1, min(w, .8), 0.36] if self.in_split(ov) else self.zone(zone, w, float(ov.get("h", 0.22)))
        if not self.in_split(ov):
            self.check_face(rect, "card")
        S = self.S
        if ov.get("src"):
            body = self.media(ov["src"], "cardimg")
        else:
            t = ov.get("title", "")
            body = (f'<div style="font:700 {round(self.W*.042)}px {tfont(t,S["head"])};color:{S["cardInk"]};line-height:1.15">{esc(t)}</div>'
                    + (f'<div style="margin-top:10px;font:400 {round(self.W*.03)}px {tfont(ov.get("body"),S["body"])};color:#555">{esc(ov.get("body",""))}</div>' if ov.get("body") else ""))
        inner = (f'<div class="c" style="position:absolute;{self.box(rect)}max-height:{self.px(rect[3],"y")}px;background:{S["card"]};border-radius:{round(self.W*.03)}px;'
                 f'padding:{"0" if ov.get("src") else round(self.W*.035)}px;overflow:hidden;box-shadow:0 24px 60px rgba(0,0,0,.35)">{body}</div>')
        oid, s, e = self.host(ov, inner, 20)
        self.pop(f"#{oid} .c", s, e, "down" if zone == "above-head" else "up")

    def p_article(self, ov):
        zone = ov.get("zone", "above-head")
        rect = self.zone(zone, float(ov.get("w", 0.84)), float(ov.get("h", 0.24)))
        self.check_face(rect, "article")
        S, lines, hi = self.S, ov.get("lines", []), int(ov.get("highlight", 0))
        fs = round(self.W * .033)
        rows = []
        for i, ln in enumerate(lines):
            if i == hi:
                rows.append(f'<span class="hl" style="background:linear-gradient({S["hl"]},{S["hl"]}) no-repeat 0 85%/0% 70%;font-weight:700">{esc(ln)}</span>')
            else:
                rows.append(f'<span style="color:#444">{esc(ln)}</span>')
        src = f'<div style="font:700 {round(fs*.75)}px Inter;color:#888;margin-bottom:8px;letter-spacing:.06em">{esc(ov.get("source","").upper())}</div>' if ov.get("source") else ""
        inner = (f'<div class="c" style="position:absolute;{self.box(rect)}background:#fff;border-radius:{round(self.W*.025)}px;padding:{round(self.W*.04)}px;'
                 f'box-shadow:0 24px 60px rgba(0,0,0,.35);font:400 {fs}px {tfont(" ".join(lines),"Inter")};line-height:1.45;color:#111">{src}{"<br>".join(rows)}</div>')
        oid, s, e = self.host(ov, inner, 20)
        self.pop(f"#{oid} .c", s, e, "down")
        self.js.append(f"tl.to('#{oid} .hl',{{backgroundSize:'100% 70%',duration:.6,ease:'power2.out'}},{s+.45:.3f});")

    def in_split(self, ov):
        return any(o["type"] == "split" and o["start"] <= ov["start"] < o["end"] for o in self.p["overlays"])

    def p_chip(self, ov):
        S, t = self.S, ov["text"]
        rect = [0.06, 0.44, 0.8, 0.06] if self.in_split(ov) else self.zone(ov.get("zone", "lower"), .9, .06)
        self.check_face(rect, "chip")
        style = self.p.get("style")
        if style == "editorial":
            txt = f'<span style="font:italic 400 {round(self.W*.075)}px \'Instrument Serif\',{tfont(t,"Inter")};color:{S["ink"]};text-shadow:0 4px 24px rgba(0,0,0,.6)">{esc(t)}</span>'
        else:
            txt = (f'<span style="display:inline-block;background:{S["chipBg"]};color:{S["chipInk"]};padding:{round(self.W*.012)}px {round(self.W*.028)}px;'
                   f'border-radius:{round(self.W*.02)}px;font:800 {round(self.W*.045)}px {tfont(t,S["head"])}">{esc(t)}</span>')
        inner = f'<div class="c" style="position:absolute;{self.box(rect)}text-align:center">{txt}</div>'
        oid, s, e = self.host(ov, inner, 30)
        self.pop(f"#{oid} .c", s, e, "scale")

    def p_fact(self, ov):
        ov = dict(ov)
        S, t = self.S, ov["text"]
        rect = [0.06, 0.44, 0.8, 0.08] if self.in_split(ov) else self.zone(ov.get("zone", "chest"), .8, .08)
        self.check_face(rect, "fact")
        inner = (f'<div class="c" style="position:absolute;{self.box(rect)}text-align:center"><span style="display:inline-block;background:#FFD400;color:#000;'
                 f'padding:{round(self.W*.016)}px {round(self.W*.035)}px;font:900 {round(self.W*.055)}px {tfont(t,"Poppins")};box-shadow:0 10px 30px rgba(0,0,0,.35)">{esc(t)}</span></div>')
        oid, s, e = self.host(ov, inner, 30)
        self.pop(f"#{oid} .c", s, e, "left")

    def p_badge(self, ov):
        S = self.S
        n, t = ov.get("n", 1), ov.get("text", "")
        if self.p.get("style") == "editorial":
            acc = self.p.get("accent", S["accent"])
            inner = (f'<div class="c" style="position:absolute;left:{self.px(.03,"x")}px;top:{self.px(.055,"y")}px;display:flex;align-items:center;gap:14px;'
                     f'background:rgba(20,16,14,.88);border:1px solid rgba(255,255,255,.14);border-radius:14px;padding:6px 22px 8px 16px">'
                     f'<span style="font:italic 400 {round(self.W*.06)}px \'{S["serif"]}\';color:{acc}">{int(n):02d}</span>'
                     f'<span style="font:600 {round(self.W*.032)}px {tfont(t,"Inter")};color:#fff">{esc(t)}</span></div>')
            oid, s0, e0 = self.host(ov, inner, 56)
            self.js.append(f"tl.fromTo('#{oid} .c',{{opacity:0,x:-30}},{{opacity:1,x:0,duration:.3,ease:'power2.out'}},{s0:.3f});")
            self.js.append(f"tl.to('#{oid} .c',{{opacity:0,duration:.2}},{max(s0+.4,e0-.2):.3f});")
            return
        rect = self.zone("badge")
        self.check_face(rect, "list badge")
        inner = (f'<div class="c" style="position:absolute;{self.box(rect)}display:flex;align-items:center;gap:{round(self.W*.02)}px">'
                 f'<span style="font:900 {round(self.W*.085)}px Inter;color:{S["accent"]};text-shadow:0 0 30px {S["accent"]}66">#{int(n):02d}</span>'
                 f'<span style="font:700 {round(self.W*.034)}px {tfont(t,"Inter")};color:#fff;line-height:1.1;text-shadow:0 2px 12px rgba(0,0,0,.7)">{esc(t)}</span></div>')
        oid, s, e = self.host(ov, inner, 50)
        self.pop(f"#{oid} .c", s, e, "left")

    def p_headline(self, ov):
        S, t, hw = self.S, ov["text"], ov.get("highlight", "")
        look = ov.get("look")
        if look == "pill":  # Varun selfie: white rounded title pill held at the top
            inner = (f'<div class="c" style="position:absolute;left:0;right:0;top:{self.px(.12,"y")}px;text-align:center">'
                     f'<span style="display:inline-block;background:#fff;color:#111;font:700 {round(self.W*.048)}px {tfont(t,"Inter")};padding:10px 26px;border-radius:14px;'
                     f'box-shadow:0 8px 24px rgba(0,0,0,.25)">{esc(t)}</span></div>')
            oid, s0, e0 = self.host(ov, inner, 50)
            self.pop(f"#{oid} .c", s0, e0, "down")
            return
        if look == "impact":  # Kowshik: condensed caps, white/yellow with black stroke, words pop in one by one
            words = t.split()
            spans = "".join(f'<span class="w w{i}" style="display:inline-block;margin:0 .12em;color:{("#FFD400" if (hw and w in hw) else "#fff")}">{esc(w)}</span>'
                            for i, w in enumerate(words))
            fam = "'Noto Sans Telugu'" if TELUGU.search(t) else "'Anton'"
            inner = (f'<div class="c" style="position:absolute;left:{self.px(.06,"x")}px;width:{self.px(.86,"x")}px;top:{self.px(.06,"y")}px;text-align:center;'
                     f'font:900 {round(self.W*.075)}px {fam},Anton;line-height:1.12;-webkit-text-stroke:3px #000;paint-order:stroke;text-shadow:0 4px 0 #000">{spans}</div>')
            oid, s0, e0 = self.host(ov, inner, 50)
            for i in range(len(words)):
                self.js.append(f"tl.fromTo('#{oid} .w{i}',{{opacity:0,scale:1.8,filter:'blur(8px)'}},{{opacity:1,scale:1,filter:'blur(0px)',duration:.22,ease:'power3.out'}},{s0+i*.12:.3f});")
            self.js.append(f"tl.to('#{oid} .c',{{opacity:0,duration:.2}},{max(s0+.4,e0-.2):.3f});")
            return
        words = esc(t).replace(esc(hw), f'<span style="color:{S["accent"]}">{esc(hw)}</span>', 1) if hw else esc(t)
        inner = (f'<div class="c" style="position:absolute;left:{self.px(.08,"x")}px;top:{self.px(.10,"y")}px;width:{self.px(.80,"x")}px;text-align:center;'
                 f'font:800 {round(self.W*.058)}px {tfont(t,S["head"])};color:#fff;line-height:1.15;text-shadow:0 4px 20px rgba(0,0,0,.6)">{words}</div>')
        rect = [.08, .10, .80, .11]
        self.check_face(rect, "headline")
        oid, s, e = self.host(ov, inner, 50)
        self.pop(f"#{oid} .c", s, e, "down")

    def p_quote(self, ov):
        S = self.S
        lab, t = ov.get("label", ""), ov["text"]
        hx, hy, hw, hh = self.head
        y = .355 if self.in_split(ov) else min(max(hy + hh + .03, .55), .66)
        acc = self.p.get("accent", S["accent"])
        inner = (f'<div class="c" style="position:absolute;left:{self.px(.07,"x")}px;width:{self.px(.80,"x")}px;top:{self.px(y,"y")}px;text-align:center;'
                 f'text-shadow:0 4px 24px rgba(0,0,0,.8)">'
                 + (f'<div style="font:600 {round(self.W*.03)}px {tfont(lab,"Inter")};color:#fff;letter-spacing:.02em;margin-bottom:6px">{esc(lab)}</div>' if lab else "")
                 + f'<div style="font:italic 400 {round(self.W*(.085 if len(t) <= 16 else .068))}px \'{S["serif"]}\',{tfont(t,"Inter")};color:#fff;line-height:1.08;text-wrap:balance">{esc(t)}</div></div>')
        oid, s, e = self.host(ov, inner, 55)
        self.js.append(f"tl.fromTo('#{oid} .c',{{opacity:0,y:16}},{{opacity:1,y:0,duration:.3,ease:'power2.out'}},{s:.3f});")
        self.js.append(f"tl.to('#{oid} .c',{{opacity:0,duration:.2}},{max(s+.4,e-.2):.3f});")

    def p_pip(self, ov):
        S = self.S
        s0, e0 = float(ov["start"]), float(ov["end"])
        bg = ov.get("bg", "#FFFFFF")
        body = self.media(ov["src"], "fill", 'style="width:100%;height:100%;object-fit:contain"') if ov.get("src") else ""
        t = ov.get("title", "")
        title = (f'<div style="position:absolute;top:{self.px(.08,"y")}px;width:100%;text-align:center;font:900 {round(self.W*.08)}px {tfont(t,"Anton")},Anton;'
                 f'color:#fff;-webkit-text-stroke:3px #000;paint-order:stroke">{esc(t)}</div>') if t else ""
        inner = (f'<div class="pp" style="position:absolute;inset:0;opacity:0;background:{bg}"><div style="position:absolute;left:4%;right:4%;top:16%;height:52%">{body}</div>{title}</div>')
        oid, s0, e0 = self.host(ov, inner, 30, full=False)
        sc = float(ov.get("scale", .36))
        self.js.append(f"tl.fromTo('#{oid} .pp',{{opacity:0}},{{opacity:1,duration:.15}},{s0:.3f});")
        self.js.append(f"tl.set('#spk',{{zIndex:35}},{s0:.3f});")
        self.js.append(f"tl.to('#spk',{{scale:{sc},xPercent:{(1-sc)/2*100:.1f},yPercent:{(1-sc)/2*100 - 4:.1f},borderRadius:24,duration:.3,ease:'power3.out'}},{s0:.3f});")
        self.js.append(f"tl.to('#spk',{{scale:1,xPercent:0,yPercent:0,borderRadius:0,duration:.25,ease:'power2.in'}},{max(s0+.4,e0-.25):.3f});")
        self.js.append(f"tl.set('#spk',{{zIndex:'auto'}},{e0:.3f});")
        self.js.append(f"tl.to('#{oid} .pp',{{opacity:0,duration:.15}},{max(s0+.4,e0-.15):.3f});")

    def p_checklist(self, ov):
        S = self.S
        acc = self.p.get("accent", S["accent"])
        items, done = ov["items"], int(ov.get("done", len(ov["items"])))
        rows = ""
        for i, it in enumerate(items):
            on = i < done
            mark = (f'<span style="display:inline-flex;width:30px;height:30px;border-radius:50%;background:{acc};color:#1a1210;align-items:center;justify-content:center;font:800 20px Inter">&#10003;</span>'
                    if on else '<span style="display:inline-block;width:26px;height:26px;border-radius:50%;border:2px solid rgba(255,255,255,.35)"></span>')
            txt = esc(it) if on else '<span style="display:inline-block;width:240px;height:14px;border-radius:7px;background:rgba(255,255,255,.12)"></span>'
            rows += (f'<div class="row r{i}" style="display:flex;align-items:center;gap:18px;margin:16px 0;font:500 {round(self.W*.034)}px {tfont(it,"Inter")};color:#fff">'
                     f'<span style="font:500 16px Inter;color:rgba(255,255,255,.4);width:24px">{i+1:02d}</span>{mark}{txt}</div>')
        tag = f'<span style="float:right;font:700 18px Inter;letter-spacing:.14em;color:{acc}">{esc(ov.get("tag","IN THE FULL VIDEO"))}</span>' if done < len(items) else ""
        inner = (f'<div class="c" style="position:absolute;inset:0;background:radial-gradient(120% 70% at 50% 25%,#3a2216 0%,#160d09 55%,#0b0b0c 100%)">'
                 f'<div style="position:absolute;top:{self.px(.1,"y")}px;width:100%;text-align:center;color:#fff">'
                 f'<div style="font:400 {round(self.W*.04)}px \'{S["serif"]}\'">{esc(ov.get("kicker",""))}</div>'
                 f'<div style="font:italic 400 {round(self.W*.085)}px \'{S["serif"]}\';line-height:1.08;padding:0 10%">{esc(ov.get("title",""))}</div></div>'
                 f'<div class="card" style="position:absolute;left:{self.px(.06,"x")}px;width:{self.px(.82,"x")}px;top:{self.px(.33,"y")}px;'
                 f'background:rgba(255,255,255,.04);border:1px solid rgba(255,255,255,.1);border-radius:22px;padding:30px 36px">'
                 f'<div style="font:600 20px Inter;letter-spacing:.16em;color:rgba(255,255,255,.75);text-transform:uppercase;margin-bottom:10px">{esc(ov.get("label",""))}{tag}</div>{rows}</div></div>')
        oid, s0, e0 = self.host(ov, inner, 46, full=True)
        self.js.append(f"tl.fromTo('#{oid} .c',{{opacity:0}},{{opacity:1,duration:.3}},{s0:.3f});")
        self.js.append(f"tl.fromTo('#{oid} .row',{{opacity:0,y:12}},{{opacity:1,y:0,duration:.25,stagger:.08}},{s0+.25:.3f});")
        if ov.get("dip", True):  # dip to black at the end, as he does before the final face shot
            self.js.append(f"tl.to('#{oid} .c',{{opacity:0,duration:.25,ease:'power2.in'}},{max(s0+.5,e0-.25):.3f});")

    def p_counter(self, ov):
        S = self.S
        full = ov.get("full", True)
        pre, suf, lab = ov.get("prefix", ""), ov.get("suffix", ""), ov.get("label", "")
        frm, to = float(ov.get("from", 0)), float(ov["to"])
        dec = int(ov.get("decimals", 0))
        if full and ov.get("circle"):  # Sharan: number inside a circle that grows from a dot while counting up
            d = round(self.W * .56)
            title = ov.get("title", "")
            inner = (f'<div class="c" style="position:absolute;inset:6% 0 16% 0;display:flex;flex-direction:column;align-items:center;justify-content:center">'
                     f'<div class="tt" style="font:700 {round(self.W*.06)}px {tfont(title,S["head"])};color:{S["ink"]};margin-bottom:34px">{esc(title)}</div>'
                     f'<div class="ci" style="width:{d}px;height:{d}px;border-radius:50%;background:{S["accent"]};display:flex;flex-direction:column;align-items:center;justify-content:center;'
                     f'box-shadow:0 20px 50px rgba(0,0,0,.18)"><div style="font:800 {round(self.W*.1)}px \'{S["numFont"]}\';color:#fff">{esc(pre)}<span class="num">{frm:,.{dec}f}</span>{esc(suf)}</div>'
                     f'<div style="font:500 {round(self.W*.032)}px {tfont(lab,S["body"])};color:#ffffffcc">{esc(lab)}</div></div></div>')
            oid, s, e = self.host(ov, inner, 40, full=True)
            self.js.append(f"tl.fromTo('#{oid} .ci',{{scale:.05}},{{scale:1,duration:.5,ease:'back.out(1.4)'}},{s+.05:.3f});")
            self.js.append(f"tl.fromTo('#{oid} .tt',{{opacity:0,y:-10}},{{opacity:1,y:0,duration:.3}},{s+.3:.3f});")
            self.js.append(f"(function(){{const o={{v:{frm}}},el=document.querySelector('#{oid} .num');tl.to(o,{{v:{to},duration:{max(.6,min(1.8,e-s-.6)):.2f},ease:'power3.out',"
                           f"onUpdate:()=>{{el.textContent=o.v.toLocaleString('en-IN',{{minimumFractionDigits:{dec},maximumFractionDigits:{dec}}})}}}},{s+.25:.3f});}})();")
            return
        if full:
            inner = (f'<div class="c" style="position:absolute;inset:6% 0 16% 0;display:flex;flex-direction:column;align-items:center;justify-content:center">'
                     f'<div style="font:800 {round(self.W*.15)}px \'{S["numFont"]}\';color:{S["accent"] if self.p.get("style")!="print" else S["accent"]};letter-spacing:-.02em">'
                     f'{esc(pre)}<span class="num">{frm:,.{dec}f}</span>{esc(suf)}</div>'
                     f'<div style="margin-top:18px;font:500 {round(self.W*.045)}px {tfont(lab,S["body"])};color:{S["sub"]}">{esc(lab)}</div></div>')
            oid, s, e = self.host(ov, inner, 40, full=True)
        else:
            rect = self.zone(ov.get("zone", "above-head"), .8, .16)
            self.check_face(rect, "counter")
            inner = (f'<div class="c" style="position:absolute;{self.box(rect)}text-align:center;font:800 {round(self.W*.12)}px \'{S["numFont"]}\';color:{S["accent"]};text-shadow:0 6px 30px rgba(0,0,0,.5)">'
                     f'{esc(pre)}<span class="num">{frm:,.{dec}f}</span>{esc(suf)}<div style="font:600 {round(self.W*.04)}px {tfont(lab,S["body"])};color:#fff">{esc(lab)}</div></div>')
            oid, s, e = self.host(ov, inner, 30)
        self.pop(f"#{oid} .c", s, e, "scale")
        self.js.append(f"(function(){{const o={{v:{frm}}},el=document.querySelector('#{oid} .num');tl.to(o,{{v:{to},duration:{max(.6,min(1.8,e-s-.6)):.2f},ease:'power3.out',"
                       f"onUpdate:()=>{{el.textContent=o.v.toLocaleString('en-IN',{{minimumFractionDigits:{dec},maximumFractionDigits:{dec}}})}}}},{s+.2:.3f});}})();")

    def p_gauge(self, ov):
        S = self.S
        val, txt, lab = float(ov["value"]), ov.get("display", f'{ov["value"]}%'), ov.get("label", "")
        r = round(self.W * .26)
        c = 2 * 3.14159 * r
        inner = (f'<div class="c" style="position:absolute;inset:6% 0 16% 0;display:flex;flex-direction:column;align-items:center;justify-content:center">'
                 f'<svg width="{2*r+60}" height="{2*r+60}" viewBox="0 0 {2*r+60} {2*r+60}"><circle cx="{r+30}" cy="{r+30}" r="{r}" fill="none" stroke="{S["sub"]}33" stroke-width="22"/>'
                 f'<circle class="arc" cx="{r+30}" cy="{r+30}" r="{r}" fill="none" stroke="{S["accent"]}" stroke-width="22" stroke-linecap="round" '
                 f'stroke-dasharray="{c:.1f}" stroke-dashoffset="{c:.1f}" transform="rotate(-90 {r+30} {r+30})"/>'
                 f'<text x="50%" y="53%" text-anchor="middle" fill="{S["ink"]}" font-family="{S["numFont"]}" font-weight="800" font-size="{round(r*.55)}">{esc(txt)}</text></svg>'
                 f'<div style="margin-top:20px;font:500 {round(self.W*.045)}px {tfont(lab,S["body"])};color:{S["sub"]}">{esc(lab)}</div></div>')
        oid, s, e = self.host(ov, inner, 40, full=True)
        self.pop(f"#{oid} .c", s, e, "fade")
        self.js.append(f"tl.to('#{oid} .arc',{{attr:{{'stroke-dashoffset':{c*(1-val/100):.1f}}},duration:1.2,ease:'power3.out'}},{s+.25:.3f});")

    def p_chapter(self, ov):
        S = self.S
        n, t = ov.get("n", 1), ov.get("text", "")
        inner = (f'<div class="c" style="position:absolute;inset:6% 0 16% 0;display:flex;flex-direction:column;align-items:center;justify-content:center">'
                 f'<div class="num" style="font:900 {round(self.W*.42)}px \'{S["numFont"]}\';color:{S["accent"]};line-height:1;text-shadow:0 0 80px {S["accent"]}55">{esc(n)}</div>'
                 f'<div style="font:700 {round(self.W*.055)}px {tfont(t,S["head"])};color:{S["ink"]};text-align:center;padding:0 8%">{esc(t)}</div></div>')
        oid, s, e = self.host(ov, inner, 40, full=True)
        self.js.append(f"tl.fromTo('#{oid} .num',{{scale:1.6,opacity:0}},{{scale:1,opacity:1,duration:.5,ease:'expo.out'}},{s:.3f});")
        self.pop(f"#{oid} .c > div:last-child", s + .2, e, "up")

    def p_title_word(self, ov):
        S, t = self.S, ov["text"]
        size = round(self.W * (.26 if len(t) <= 5 else .16 if len(t) <= 9 else .11))
        font = f"italic 400 {size}px 'Instrument Serif'" if self.p.get("style") == "editorial" else f"900 {size}px {tfont(t,S['head'])}"
        inner = f'<div class="c" style="position:absolute;inset:6% 0 16% 0;display:flex;align-items:center;justify-content:center;text-align:center;font:{font};color:{S["ink"]};padding:0 6%">{esc(t)}</div>'
        oid, s, e = self.host(ov, inner, 40, full=True)
        self.js.append(f"tl.fromTo('#{oid} .c',{{opacity:0,scale:1.25}},{{opacity:1,scale:1,duration:.55,ease:'expo.out'}},{s:.3f});")

    def p_diagram(self, ov):
        S, nodes = self.S, ov["nodes"]
        n = len(nodes)
        gap = .52 / max(1, n)
        parts = []
        for i, lab in enumerate(nodes):
            y = .16 + i * gap
            parts.append(f'<div class="nd n{i}" style="position:absolute;left:{self.px(.18,"x")}px;top:{self.px(y,"y")}px;width:{self.px(.64,"x")}px;'
                         f'box-sizing:border-box;padding:{round(self.W*.03)}px;border:3px solid {S["ink"]};border-radius:{round(self.W*.025)}px;text-align:center;'
                         f'font:600 {round(self.W*.045)}px {tfont(lab,S["body"])};color:{S["ink"]}">{esc(lab)}</div>')
            if i < n - 1:
                parts.append(f'<div class="ln l{i}" style="position:absolute;left:{self.px(.5,"x")-2}px;top:{self.px(y+gap*.55,"y")}px;width:4px;'
                             f'height:{self.px(gap*.42,"y")}px;background:{S["accent"]};transform-origin:top"></div>')
        oid, s, e = self.host(ov, "".join(parts), 40, full=True)
        step = min(.6, max(.25, (e - s - .8) / max(1, n)))
        for i in range(n):
            self.js.append(f"tl.fromTo('#{oid} .n{i}',{{opacity:0,y:30}},{{opacity:1,y:0,duration:.35,ease:'power3.out'}},{s+i*step:.3f});")
            if i < n - 1:
                self.js.append(f"tl.fromTo('#{oid} .l{i}',{{scaleY:0}},{{scaleY:1,duration:.3,ease:'power2.out'}},{s+i*step+.25:.3f});")

    def p_bars(self, ov):
        S, items = self.S, ov["items"]
        mx = max(float(i["value"]) for i in items) or 1
        bw = .7 / len(items)
        parts = [f'<div style="position:absolute;top:{self.px(.12,"y")}px;width:100%;text-align:center;font:700 {round(self.W*.055)}px {tfont(ov.get("title",""),S["head"])};color:{S["ink"]}">{esc(ov.get("title",""))}</div>']
        for i, it in enumerate(items):
            h = .45 * float(it["value"]) / mx
            x = .15 + i * bw
            col = S["accent"] if i == int(ov.get("highlight", len(items) - 1)) else S["sub"]
            parts.append(f'<div class="b b{i}" style="position:absolute;left:{self.px(x+bw*.15,"x")}px;width:{self.px(bw*.7,"x")}px;top:{self.px(.75-h,"y")}px;height:{self.px(h,"y")}px;background:{col};border-radius:12px 12px 0 0;transform-origin:bottom"></div>')
            parts.append(f'<div style="position:absolute;left:{self.px(x,"x")}px;width:{self.px(bw,"x")}px;top:{self.px(.765,"y")}px;text-align:center;font:600 {round(self.W*.032)}px {tfont(it["label"],S["body"])};color:{S["ink"]}">{esc(it["label"])}</div>')
            parts.append(f'<div class="v v{i}" style="position:absolute;left:{self.px(x,"x")}px;width:{self.px(bw,"x")}px;top:{self.px(.75-h-.045,"y")}px;text-align:center;font:800 {round(self.W*.04)}px \'{S["numFont"]}\';color:{S["ink"]}">{esc(it.get("display", it["value"]))}</div>')
        oid, s, e = self.host(ov, "".join(parts), 40, full=True)
        self.js.append(f"tl.fromTo('#{oid} .b',{{scaleY:0}},{{scaleY:1,duration:.7,ease:'power3.out',stagger:.12}},{s+.15:.3f});")
        self.js.append(f"tl.fromTo('#{oid} .v',{{opacity:0,y:20}},{{opacity:1,y:0,duration:.3,stagger:.12}},{s+.5:.3f});")

    def p_donut(self, ov):
        ov = dict(ov, display=ov.get("display", f'{ov["value"]}%'))
        self.p_gauge(ov)

    def p_waffle(self, ov):
        S, val, lab = self.S, int(round(float(ov["value"]))), ov.get("label", "")
        cell = round(self.W * .062)
        cells = "".join(f'<div class="q{" on" if i < val else ""}" style="width:{cell}px;height:{cell}px;border-radius:4px;background:{S["accent"] if i < val else S["sub"]+"40"}"></div>' for i in range(100))
        inner = (f'<div class="c" style="position:absolute;inset:6% 0 16% 0;display:flex;flex-direction:column;align-items:center;justify-content:center">'
                 f'<div style="font:800 {round(self.W*.13)}px \'{S["numFont"]}\';color:{S["accent"]}">{val}%</div>'
                 f'<div style="display:grid;grid-template-columns:repeat(10,{cell}px);gap:8px;margin:24px 0">{cells}</div>'
                 f'<div style="font:500 {round(self.W*.045)}px {tfont(lab,S["body"])};color:{S["ink"]};text-align:center;padding:0 8%">{esc(lab)}</div></div>')
        oid, s, e = self.host(ov, inner, 40, full=True)
        self.js.append(f"tl.fromTo('#{oid} .q.on',{{scale:0}},{{scale:1,duration:.25,stagger:{min(.02, 1.0/max(1,val)):.3f},ease:'back.out(2)'}},{s+.2:.3f});")

    def p_broll(self, ov):
        m = self.media(ov["src"], "fill", 'style="width:100%;height:100%;object-fit:cover"')
        lab = ov.get("label")
        tag = (f'<div style="position:absolute;left:0;right:0;bottom:{self.px(.2,"y")}px;text-align:center"><span style="background:{self.S["chipBg"]};color:{self.S["chipInk"]};'
               f'padding:10px 24px;border-radius:14px;font:800 {round(self.W*.042)}px {tfont(lab,self.S["head"])}">{esc(lab)}</span></div>') if lab else ""
        inner = f'<div class="c" style="position:absolute;inset:0;overflow:hidden">{m}</div>{tag}'
        oid, s, e = self.host(ov, inner, 35, full=True)
        self.js.append(f"tl.fromTo('#{oid} .fill',{{scale:1.0}},{{scale:{ov.get('push',1.12)},duration:{e-s:.2f},ease:'none'}},{s:.3f});")
        self.js.append(f"tl.fromTo('#{oid} .c',{{opacity:0}},{{opacity:1,duration:.15}},{s:.3f});")

    def p_phone(self, ov):
        m = self.media(ov["src"], "fill", 'style="width:100%;height:100%;object-fit:cover"')
        w, h = self.px(.62, "x"), round(self.px(.62, "x") * 2.05)
        t = ov.get("title", "")
        top = f'<div style="position:absolute;top:{self.px(.05,"y")}px;width:100%;text-align:center;font:800 {round(self.W*.05)}px {tfont(t,self.S["head"])};color:{self.S["ink"]};padding:0 6%;box-sizing:border-box">{esc(t)}</div>' if t else ""
        inner = (f'{top}<div class="c" style="position:absolute;left:{(self.W-w)//2}px;top:{(self.H-h)//2+self.px(.03,"y")}px;width:{w}px;height:{h}px;border-radius:{round(w*.13)}px;'
                 f'border:{round(w*.03)}px solid #1a1a1a;overflow:hidden;background:#000;box-shadow:0 40px 90px rgba(0,0,0,.5)">{m}</div>')
        oid, s, e = self.host(ov, inner, 40, full=True)
        self.pop(f"#{oid} .c", s, e, "up")

    def p_before_after(self, ov):
        a = self.media(ov["a"], "fill", 'style="width:100%;height:100%;object-fit:cover"')
        b = self.media(ov["b"], "fill", 'style="width:100%;height:100%;object-fit:cover"')
        tag = lambda t: f'<span style="position:absolute;left:24px;top:24px;background:rgba(0,0,0,.7);color:#fff;padding:8px 18px;border-radius:10px;font:700 {round(self.W*.035)}px Inter">{esc(t)}</span>'
        inner = (f'<div class="a" style="position:absolute;left:0;top:0;width:100%;height:50%;overflow:hidden">{a}{tag(ov.get("tagA","Before"))}</div>'
                 f'<div class="b" style="position:absolute;left:0;top:50%;width:100%;height:50%;overflow:hidden">{b}{tag(ov.get("tagB","After"))}</div>')
        oid, s, e = self.host(ov, inner, 40, full=True)
        self.js.append(f"tl.fromTo('#{oid} .a',{{x:-{self.W}}},{{x:0,duration:.4,ease:'power3.out'}},{s:.3f});")
        self.js.append(f"tl.fromTo('#{oid} .b',{{x:{self.W}}},{{x:0,duration:.4,ease:'power3.out'}},{s+.15:.3f});")

    def p_logos(self, ov):
        srcs = ov["srcs"]
        rect = self.zone(ov.get("zone", "above-head"), .86, .12)
        self.check_face(rect, "logos")
        tile = round(self.px(rect[2], "x") / max(3, len(srcs)) * .8)
        tiles = "".join(f'<div class="t" style="width:{tile}px;height:{tile}px;background:#fff;border-radius:{round(tile*.22)}px;display:flex;align-items:center;justify-content:center;box-shadow:0 14px 34px rgba(0,0,0,.35)">'
                        f'{self.media(sr, "lg", f"style=\"max-width:{round(tile*.72)}px;max-height:{round(tile*.72)}px\"")}</div>' for sr in srcs)
        inner = f'<div class="c" style="position:absolute;{self.box(rect)}display:flex;justify-content:center;gap:{round(tile*.2)}px">{tiles}</div>'
        oid, s, e = self.host(ov, inner, 25)
        self.js.append(f"tl.fromTo('#{oid} .t',{{opacity:0,scale:.5,y:30}},{{opacity:1,scale:1,y:0,duration:.35,ease:'back.out(1.8)',stagger:.12}},{s:.3f});")
        self.js.append(f"tl.to('#{oid} .c',{{opacity:0,duration:.25}},{max(s+.5,e-.27):.3f});")

    def p_endcard(self, ov):
        S, t, sub = self.S, ov.get("title", ""), ov.get("sub", "")
        if ov.get("look") == "follow":  # white follow pill over the speaker's chest, speaker stays
            av = f'<div style="width:64px;height:64px;border-radius:50%;overflow:hidden;flex:none">{self.media(ov["src"], "fill", "style=\"width:100%;height:100%;object-fit:cover\"")}</div>' if ov.get("src") else ""
            hx, hy, hw, hh = self.head
            y = min(max(hy + hh + .04, .56), .68)
            inner = (f'<div class="c" style="position:absolute;left:{self.px(.1,"x")}px;width:{self.px(.74,"x")}px;top:{self.px(y,"y")}px;display:flex;align-items:center;gap:18px;'
                     f'background:#fff;border-radius:22px;padding:16px 20px;box-shadow:0 18px 40px rgba(0,0,0,.35)">{av}'
                     f'<div style="flex:1;font:700 {round(self.W*.034)}px Inter;color:#111">{esc(ov.get("handle", t))}<div style="font:400 {round(self.W*.022)}px Inter;color:#777">{esc(sub)}</div></div>'
                     f'<span style="background:#1E73E8;color:#fff;font:700 {round(self.W*.03)}px Inter;padding:10px 24px;border-radius:12px">Follow</span></div>')
            oid, s0, e0 = self.host(ov, inner, 45)
            self.pop(f"#{oid} .c", s0, e0, "up")
            return
        img = f'<div class="im" style="width:{"90%" if self.p.get("style") == "editorial" else "78%"};margin:28px auto;border-radius:24px;overflow:hidden;box-shadow:0 30px 70px rgba(0,0,0,.5)">{self.media(ov["src"], "fill", "style=\"width:100%;display:block\"")}</div>' if ov.get("src") else ""
        if self.p.get("style") == "editorial":  # Vaibhav: warm dark gradient, white italic serif "Full video ↓"
            acc = self.p.get("accent", S["accent"])
            lab = ov.get("label", "")
            subhtml = (f'<div style="font:400 {round(self.W*.075)}px \'{S["serif"]}\',{tfont(sub,"Inter")};color:#fff">{esc(sub)}</div>'
                       f'<div style="font:300 {round(self.W*.09)}px Inter;color:{acc};line-height:1">&#8595;</div>')
            if lab:
                img = f'<div style="font:600 {round(self.W*.026)}px Inter;letter-spacing:.18em;color:{acc};text-transform:uppercase;margin-bottom:6px">{esc(lab)}</div>' + img
            bgx = "background:radial-gradient(120% 70% at 50% 45%,#3a2216 0%,#160d09 60%,#0b0b0c 100%);"
        else:
            subhtml = f'<div style="font:700 {round(self.W*.045)}px {tfont(sub,S["body"])};color:{self.p.get("accent", S["accent"])}">{esc(sub)}</div>'
            bgx = ""
        inner = (f'<div class="ec" style="position:absolute;inset:0;{bgx}display:flex;flex-direction:column;justify-content:center;text-align:center;padding-bottom:10%">'
                 + (f'<div style="font:900 {round(self.W*.07)}px {tfont(t,S["head"])};color:{S["ink"]};padding:0 14%">{esc(t)}</div>' if t else "")
                 + f'{img}{subhtml}</div>')
        oid, s, e = self.host(ov, inner, 45, full=True)
        self.js.append(f"tl.fromTo('#{oid} .ec',{{opacity:0}},{{opacity:1,duration:.2}},{s:.3f});")
        self.js.append(f"tl.fromTo('#{oid} .ec > *',{{opacity:0,y:40}},{{opacity:1,y:0,duration:.4,stagger:.12,ease:'power3.out'}},{s:.3f});")

    def p_split(self, ov):
        """Top half: a visual or a title; bottom half: the speaker (video moved down, face kept whole)."""
        S = self.S
        s, e = float(ov["start"]), float(ov["end"])
        hx, hy, hw, hh = self.head
        # move the speaker so the head's centre lands at 74% height, inside the bottom half
        shift = round((.74 - (hy + hh / 2)) * self.H)
        if hy * self.H + shift < .5 * self.H + 10:
            shift = round(.5 * self.H + 10 - hy * self.H)
        acc = self.p.get("accent", S["accent"])
        if ov.get("src") and ov.get("frame"):
            # footage shown inside orange corner brackets, the way Vaibhav plays a clip
            m = self.media(ov["src"], "fill", 'style="width:100%;height:100%;object-fit:cover"')
            b = lambda pos: f'<div style="position:absolute;width:44px;height:44px;border-color:{acc};border-style:solid;border-width:0;{pos}"></div>'
            br = (b("left:-10px;top:-10px;border-left-width:4px;border-top-width:4px") + b("right:-10px;top:-10px;border-right-width:4px;border-top-width:4px")
                  + b("left:-10px;bottom:-10px;border-left-width:4px;border-bottom-width:4px") + b("right:-10px;bottom:-10px;border-right-width:4px;border-bottom-width:4px"))
            subl = f'<div style="position:absolute;left:28px;bottom:22px;font:500 {round(self.W*.026)}px Inter;color:#fff;text-shadow:0 2px 10px #000">{esc(ov.get("sub",""))}</div>' if ov.get("sub") else ""
            top = (f'<div style="position:absolute;inset:0;background:radial-gradient(120% 90% at 50% 30%,#2a1c15,#0d0b0a)"></div>'
                   f'<div style="position:absolute;left:6%;right:6%;top:13%;height:58%"><div style="position:absolute;inset:0;overflow:hidden">{m}</div>{br}{subl}</div>')
        elif ov.get("src"):
            top = self.media(ov["src"], "fill", 'style="width:100%;height:100%;object-fit:cover"')
        else:
            t = ov.get("title", "")
            top = (f'<div style="width:100%;height:100%;display:flex;align-items:center;justify-content:center;background:{S["bg"]};font:900 {round(self.W*.1)}px {tfont(t,S["head"])};'
                   f'color:{S["ink"]};text-align:center;padding:0 6%;box-sizing:border-box">{esc(t)}</div>')
        shade = '<div style="position:absolute;left:0;right:0;bottom:0;height:38%;background:linear-gradient(rgba(0,0,0,0),rgba(0,0,0,.62))"></div>'
        lab = (f'<div style="position:absolute;left:34px;top:30px;font:600 {round(self.W*.024)}px Inter;letter-spacing:.16em;color:#fff;text-transform:uppercase;'
               f'text-shadow:0 2px 8px rgba(0,0,0,.6)"><span style="color:{acc}">&#9679;</span> {esc(ov["label"])}</div>') if ov.get("label") else ""
        inner = f'<div class="top" style="position:absolute;left:0;top:0;width:100%;height:50%;overflow:hidden;border-bottom:4px solid {S["bg"]}">{top}{shade}{lab}</div>'
        splits = [o for o in self.p["overlays"] if o["type"] == "split"]
        prev = any(abs(float(o["end"]) - s) < .06 for o in splits if o is not ov)
        nxt = any(abs(float(o["start"]) - e) < .06 for o in splits if o is not ov)
        hov = dict(ov, end=min(self.D, float(ov["end"]) + .4)) if nxt else ov  # stay underneath while the next panel slides over
        oid, s, _ = self.host(hov, inner, 15)
        if prev:  # next panel pushes in from the right over ~0.3 s, no sound
            self.js.append(f"tl.fromTo('#{oid} .top',{{xPercent:100}},{{xPercent:0,duration:.32,ease:'power2.inOut'}},{s:.3f});")
        else:
            self.js.append(f"tl.fromTo('#{oid} .top',{{yPercent:-100}},{{yPercent:0,duration:.35,ease:'power3.out'}},{s:.3f});")
            self.js.append(f"tl.to('#spk',{{y:{shift},duration:.35,ease:'power3.out'}},{s:.3f});")
        if ov.get("src"):
            self.js.append(f"tl.fromTo('#{oid} .top .fill',{{scale:1}},{{scale:{ov.get('push',1.06)},duration:{e-s:.2f},ease:'none'}},{s:.3f});")
        if not nxt:
            self.js.append(f"tl.to('#{oid} .top',{{yPercent:-100,duration:.3,ease:'power2.in'}},{max(s+.4,e-.3):.3f});")
            self.js.append(f"tl.to('#spk',{{y:0,duration:.3,ease:'power2.in'}},{max(s+.4,e-.3):.3f});")


    # ---------- words, punch-ins, captions, sound ----------
    def words(self):
        src = (self.p.get("captions") or {}).get("words") or (self.p.get("punches") or {}).get("words")
        if not src:
            return []
        path = src if os.path.isabs(src) else os.path.join(self.base, src)
        data = json.load(open(path, encoding="utf-8"))
        if isinstance(data, dict):
            data = data.get("words") or [w for seg in data.get("segments", []) for w in seg.get("words", [])]
        out = []
        for w in data:
            t = (w.get("text") or w.get("word") or "").strip()
            if t and not re.fullmatch(r"[\W_]+", t):
                out.append({"text": t, "start": float(w["start"]), "end": float(w["end"])})
        return out

    def full_at(self, t):
        return any(is_full(o) and o["start"] <= t < o["end"] for o in self.p["overlays"])

    def p_punch(self, ov):
        z = float(ov.get("zoom", 1.15))
        s, e = float(ov["start"]), float(ov["end"])
        # a cut-in, not a slow zoom: instant change, the way the creators do it
        self.js.append(f"tl.set('#spkz',{{scale:{z}}},{s:.3f});tl.set('#spkz',{{scale:1}},{e:.3f});")
        self.punch_list.append((s, e, z))

    def auto_punches(self, words):
        cfg = self.p.get("punches")
        if not cfg or not words:
            return
        z = float(cfg.get("zoom", 1.14))
        # sentence = ends with . ? ! । or a pause over 0.35 s; every other sentence is punched in
        sents, cur = [], [words[0]]
        for a, b in zip(words, words[1:]):
            if re.search(r"[.?!।]$", a["text"]) or b["start"] - a["end"] > .35:
                sents.append(cur); cur = []
            cur.append(b)
        sents.append(cur)
        for i, sn in enumerate(sents):
            if i % 2 == 1 and sn[-1]["end"] - sn[0]["start"] > .8:
                self.p_punch({"start": sn[0]["start"], "end": sn[-1]["end"], "zoom": z})

    def captions(self, words):
        cfg = self.p.get("captions")
        if not cfg or not words:
            return
        mode, n = cfg.get("mode", "serif"), int(cfg.get("group", 3))
        S = self.S
        groups, cur = [], []
        for w in words:
            if cur and (len(cur) >= n or w["start"] - cur[-1]["end"] > .15 or re.search(r"[.?!,।]$", cur[-1]["text"])):
                groups.append(cur); cur = []
            cur.append(w)
        if cur:
            groups.append(cur)
        hx, hy, hw, hh = self.head
        base_y = min(max(hy + hh + .04, .60), .66)
        parts, js = [], []
        for i, g in enumerate(groups):
            s, e = g[0]["start"], max(g[-1]["end"], g[0]["start"] + .35)
            if i + 1 < len(groups):
                e = min(e + .1, groups[i + 1][0]["start"])
            txt = " ".join(w["text"] for w in g)
            split = any(o["type"] == "split" and o["start"] <= s < o["end"] for o in self.p["overlays"])
            texty = any(o["type"] in ("checklist", "chapter", "title-word", "counter", "gauge", "donut", "waffle", "bars", "endcard", "diagram")
                        and o["start"] <= s < o["end"] for o in self.p["overlays"])
            if texty or any(o["type"] == "quote" and o["start"] <= s < o["end"] for o in self.p["overlays"]):
                continue  # the graphic or the held quote already says it
            band = .07
            # head box, grown when a punch-in is active at this moment
            z = max([pz for ps, pe, pz in self.punch_list if ps <= s < pe] or [1.0])
            cx, cy = self.face[0] + self.face[2] / 2, self.face[1] + self.face[3] / 2
            H0 = [cx + (hx - cx) * z, cy + (hy - cy) * z, hw * z, hh * z]
            def clear(yy):
                if yy < .1 or yy + band > .76:
                    return False
                if not split and not self.full_at(s) and yy < H0[1] + H0[3] and yy + band > H0[1]:
                    return False
                return not any(rs < e and re_ > s and r[1] < yy + band and r[1] + r[3] > yy for rs, re_, r in self.rects)
            if split:
                cands = [.43]
            elif self.full_at(s):
                cands = [.62]
            else:
                cands = [base_y, H0[1] + H0[3] + .02] + [r[1] + r[3] + .02 for rs, re_, r in self.rects if rs < e and re_ > s] \
                        + [r[1] - band - .01 for rs, re_, r in self.rects if rs < e and re_ > s] + [H0[1] - band - .01]
            y = next((c for c in cands if clear(c)), None)
            if y is None:
                self.warn.append(f"caption '{' '.join(w['text'] for w in g)}' at {s:.1f}s has no free spot (head and cards fill the frame); skipped")
                continue
            on_footage = any(o["type"] == "split" and o.get("frame") and o["start"] <= s < o["end"] for o in self.p["overlays"])
            if mode == "serif" and on_footage:
                # over playing footage he switches to a plain sans caption; the accent word stays serif italic
                acc = self.p.get("accent", self.S["accent"])
                st = f"font:500 {round(self.W*.046)}px {tfont(txt,'Inter')};color:#fff;text-shadow:0 2px 14px rgba(0,0,0,.8)"
                inner = re.sub(r"\*([^*]+)\*", lambda m: f'<span style="font:italic 400 {round(self.W*.058)}px \'{self.S["serif"]}\';color:{acc}">{m.group(1)}</span>', esc(txt))
            elif mode == "serif":
                st = f"font:italic 400 {round(self.W*.078)}px '{self.S["serif"]}',{tfont(txt,'Inter')};color:#fff;text-shadow:0 4px 24px rgba(0,0,0,.7)"
                acc = self.p.get("accent", self.S["accent"])
                inner = re.sub(r"\*([^*]+)\*", lambda m: f'<span style="color:{acc}">{m.group(1)}</span>', esc(txt))
            elif mode == "bold":
                st = f"font:900 {round(self.W*.07)}px {tfont(txt,'Inter')};color:#fff;text-transform:uppercase;-webkit-text-stroke:3px #000;paint-order:stroke"
                inner = esc(txt)
            elif mode == "plain":
                st = f"font:600 {round(self.W*.046)}px {tfont(txt,'Inter')};color:#fff;text-shadow:0 2px 6px rgba(0,0,0,.9),0 0 18px rgba(0,0,0,.5)"
                inner = esc(txt)
            else:  # chip: Varun's small pill on every phrase
                col = (self.p.get("captions") or {}).get("color", "#FFFFFF")
                st = f"font:700 {round(self.W*.034)}px {tfont(txt,'Inter')}"
                inner = f'<span style="background:rgba(0,0,0,.82);color:{col};padding:5px 14px 7px;border-radius:10px">{esc(txt)}</span>'
            parts.append(f'<div id="cg{i}" style="position:absolute;left:{self.px(.06,"x")}px;width:{self.px(.80,"x")}px;top:{self.px(y,"y")}px;text-align:center;opacity:0;{st}">{inner}</div>')
            js.append(f"tl.fromTo('#cg{i}',{{opacity:0,y:14}},{{opacity:1,y:0,duration:.12,ease:'power2.out'}},{s:.3f});")
            js.append(f"tl.set('#cg{i}',{{opacity:0}},{e:.3f});")
        self.html.append(f'<div id="caps" class="clip" data-start="0" data-duration="{self.D:.3f}" data-track-index="8" data-track-kind="captions" style="position:absolute;inset:0;z-index:60;pointer-events:none">{"".join(parts)}</div>')
        self.js.extend(js)

    def sounds(self):
        if not self.p.get("sfx", True):
            return
        lib = {"pop": ("pop.mp3", .72, .35), "whoosh": ("whoosh-short.mp3", .57, .4), "whoosh2": ("whoosh.mp3", .57, .32),
               "click": ("click-soft.mp3", .37, .45), "impact": ("impact-bass-1.mp3", 2.1, .35), "key": ("key-press.mp3", .43, .3)}
        kind = {"card": "pop", "article": "pop", "logos": "pop", "chip": "click", "fact": "pop", "badge": "pop", "headline": "whoosh",
                "counter": "key", "split": "whoosh", "full": "whoosh"}
        used, last, n = set(), -9, 0
        for k, t in sorted(self.events, key=lambda x: x[1]):
            key = kind.get(k)
            if not key or t - last < .35:
                continue
            if key == "whoosh" and n % 2:
                key = "whoosh2"  # rotate takes so it never sounds like a template
            f, d, vol = lib[key]
            n += 1
            last = t
            used.add(f)
            self.audio.append(f'<audio id="sfx{n}" class="clip" data-start="{max(0,t-.03):.3f}" data-duration="{min(d, self.D-t):.3f}" data-track-index="9" data-volume="{vol}" src="assets/sfx/{f}"></audio>')
        self.sfx_used = used
        m = self.p.get("music")
        if m:
            self.audio.append(f'<audio id="bed" class="clip" data-start="0" data-duration="{self.D:.3f}" data-track-index="10" data-volume="{m.get("volume",.12)}" src="{self.asset(m["src"])}"></audio>')

    # ---------- assemble ----------
    def build(self):
        types = {"card": self.p_card, "article": self.p_article, "chip": self.p_chip, "fact": self.p_fact, "badge": self.p_badge,
                 "headline": self.p_headline, "counter": self.p_counter, "gauge": self.p_gauge, "donut": self.p_donut, "chapter": self.p_chapter,
                 "title-word": self.p_title_word, "diagram": self.p_diagram, "bars": self.p_bars, "waffle": self.p_waffle, "broll": self.p_broll,
                 "phone": self.p_phone, "before-after": self.p_before_after, "punch": self.p_punch, "quote": self.p_quote, "checklist": self.p_checklist, "pip": self.p_pip, "logos": self.p_logos, "endcard": self.p_endcard, "split": self.p_split}
        ends = [o["start"] for o in self.p["overlays"] if o["type"] == "endcard"]
        if ends:
            for o in self.p["overlays"]:
                if o["type"] in ("headline", "badge") and o["end"] > min(ends):
                    o["end"] = max(o["start"] + .6, min(ends))
        for ov in sorted(self.p["overlays"], key=lambda o: o["start"]):
            t = ov["type"]
            if t not in types:
                self.warn.append(f"unknown overlay type '{t}' skipped")
                continue
            self._cur = ov
            types[t](ov)
        w = self.words()
        self.auto_punches(w)
        self.captions(w)
        self.sounds()
        # speaker should come back at least every ~6 s in talking-head styles
        fulls = sorted((o["start"], o["end"]) for o in self.p["overlays"] if is_full(o))
        run_s = run_e = None
        for s, e in fulls:
            if run_e is not None and s - run_e < .3:
                run_e = max(run_e, e)
            else:
                if run_s is not None and run_e - run_s > float(self.p.get("max_cutaway", 9)):
                    self.warn.append(f"cutaways {run_s:.1f}-{run_e:.1f}s hide the speaker for {run_e-run_s:.1f}s; bring the face back")
                run_s, run_e = s, e
        if run_s is not None and run_e - run_s > float(self.p.get("max_cutaway", 9)):
            self.warn.append(f"cutaways {run_s:.1f}-{run_e:.1f}s hide the speaker for {run_e-run_s:.1f}s; bring the face back")
        return self

    def write(self):
        os.makedirs(os.path.join(self.out, "assets", "fonts"), exist_ok=True)
        video = self.asset(self.p["video"])
        if not re.search(r"\.(mp4|mov|webm|m4v)$", self.p["video"], re.I):
            self.warn.append("speaker video should be mp4/mov/webm")
        for src, name in self.assets:
            dst = os.path.join(self.out, "assets", name)
            if os.path.abspath(src) != os.path.abspath(dst):
                if not os.path.exists(src):
                    self.warn.append(f"missing media file: {src}")
                    continue
                shutil.copyfile(src, dst)
        if getattr(self, "sfx_used", None):
            os.makedirs(os.path.join(self.out, "assets", "sfx"), exist_ok=True)
            for f in self.sfx_used | {"CREDITS.md"}:
                shutil.copyfile(os.path.join(SKILL, "assets", "sfx", f), os.path.join(self.out, "assets", "sfx", f))
        for f in ("InstrumentSerif-Regular.ttf", "InstrumentSerif-Italic.ttf", "NotoSansTelugu.ttf", "Newsreader-Italic.ttf", "Newsreader-Regular.ttf", "Anton-Regular.ttf"):
            shutil.copyfile(os.path.join(SKILL, "assets", "fonts", f), os.path.join(self.out, "assets", "fonts", f))
        fonts = ("@font-face{font-family:'Anton';src:url('assets/fonts/Anton-Regular.ttf')}"
                 "@font-face{font-family:'Newsreader';src:url('assets/fonts/Newsreader-Italic.ttf');font-style:italic;font-weight:200 800}"
                 "@font-face{font-family:'Newsreader';src:url('assets/fonts/Newsreader-Regular.ttf');font-style:normal;font-weight:200 800}"
                 "@font-face{font-family:'Instrument Serif';src:url('assets/fonts/InstrumentSerif-Regular.ttf');font-style:normal}"
                 "@font-face{font-family:'Instrument Serif';src:url('assets/fonts/InstrumentSerif-Italic.ttf');font-style:italic}"
                 "@font-face{font-family:'Noto Sans Telugu';src:url('assets/fonts/NotoSansTelugu.ttf');font-weight:100 900}")
        doc = f"""<!doctype html>
<html><head><meta charset="utf-8"><style>
{fonts}
html,body{{margin:0;background:#000}}
#root{{position:relative;width:{self.W}px;height:{self.H}px;overflow:hidden;background:#000}}
#spk{{position:absolute;inset:0;overflow:hidden}}
#spkz{{position:absolute;inset:0}}
#v{{width:100%;height:100%;object-fit:cover}}
.cardimg{{display:block;width:100%;height:auto}}
</style></head><body>
<div id="root" data-composition-id="short" data-start="0" data-duration="{self.D:.3f}" data-width="{self.W}" data-height="{self.H}">
<div id="spk"><div id="spkz"><video id="v" class="clip" data-start="0" data-duration="{self.D:.3f}" data-track-index="0" data-has-audio="true" src="{video}" playsinline></video></div></div>
{chr(10).join(self.audio)}
{chr(10).join(self.html)}
<script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/gsap.min.js"></script>
<script>
const tl = gsap.timeline({{ paused: true }});
tl.set('#spkz',{{transformOrigin:'{round((self.face[0]+self.face[2]/2)*self.W)}px {round((self.face[1]+self.face[3]/2)*self.H)}px'}},0);
{chr(10).join(self.js)}
window.__timelines = window.__timelines || {{}};
window.__timelines["short"] = tl;
</script>
</div></body></html>
"""
        with open(os.path.join(self.out, "index.html"), "w", encoding="utf-8") as fh:
            fh.write(doc)


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    plan = json.load(open(sys.argv[1], encoding="utf-8"))
    b = Builder(plan, sys.argv[2], os.path.dirname(os.path.abspath(sys.argv[1]))).build()
    if "--check" not in sys.argv:
        b.write()
    print(json.dumps({"overlays": b.n, "warnings": b.warn, "out": None if "--check" in sys.argv else os.path.join(sys.argv[2], "index.html")}, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
