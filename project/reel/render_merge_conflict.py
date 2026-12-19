"""Tech as People #2: "Merge conflict".  Dev: 'Just merging two branches. Easy!' -> branch feature/blue (Rahul-style): 'I made
the button BLUE!' -> branch feature/red: 'I changed the SAME line to RED!' -> Git (referee, orange cap, whistle): 'Merge
conflict!' -> code card with real markers <<<<<<< ======= >>>>>>> -> branches fight -> 'Who wins? Blue or red?!' -> Git: 'You
decide! Edit the file, then git add and commit.' (git-scm.com/docs/git-merge: How to resolve conflicts) -> dev: 'I choose...
GREEN!' -> 'GREEN?! Why green?!' -> manager: 'Make it blue.' -> 'Merge conflict... with my manager.'
Voices: tts/lines_merge_conflict_ipa.txt (mc1-mc10).  Audio: audio_merge_conflict.py."""
import cairo, math
from render import (W, H, FLOOR, SIT_Y, STAND_Y, clamp, lerp, seg, ease, ease_out, back_out, hexc, mixc,
                    draw_emoji, rrect, fill_stroke, text, text_width, limb)
from render2 import bubble, banner
import wk

DUR = 22.7
CO_SRC = 5.6
T_BLUE0, T_BLUE = 2.0, 2.4
T_RED0, T_RED = 3.5, 3.9
T_REF0, T_CONFLICT = 5.3, 5.6
T_CODE = 6.5
T_WHO = 8.0
T_DECIDE = 9.5
T_GREEN = 12.5
T_WHYG = 14.4
T_MGR0, T_BLUEPLZ = 15.3, 15.9
T_SAD = 17.0
T_END = 19.7
DX, BX, RX, GX = 100, 270, 610, 440

def arena(c, t):
    g = cairo.LinearGradient(0, 0, 0, FLOOR)
    g.add_color_stop_rgba(0, *hexc("#0F1630")); g.add_color_stop_rgba(1, *hexc("#24345E"))
    c.rectangle(0, 0, W, FLOOR); c.set_source(g); c.fill()
    c.set_source_rgba(0.4, 0.6, 1, 0.12); c.set_line_width(2)
    for x in range(0, W, 60): c.move_to(x, 0); c.line_to(x, FLOOR); c.stroke()
    for y in range(0, FLOOR, 60): c.move_to(0, y); c.line_to(W, y); c.stroke()
    # spotlights
    for x, col in ((BX, (0.3, 0.5, 1)), (RX, (1, 0.3, 0.3))):
        k = 1 if t >= (T_BLUE if x == BX else T_RED) else 0
        if k:
            gg = cairo.LinearGradient(x, 0, x, FLOOR)
            gg.add_color_stop_rgba(0, *col, 0.0); gg.add_color_stop_rgba(1, *col, 0.25)
            c.move_to(x - 30, 0); c.line_to(x + 30, 0); c.line_to(x + 140, FLOOR); c.line_to(x - 140, FLOOR); c.close_path(); c.set_source(gg); c.fill()
    c.set_source_rgba(*hexc("#1A2340")); c.rectangle(0, FLOOR, W, H - FLOOR); c.fill()
    c.set_source_rgba(0.4, 0.6, 1, 0.25); c.set_line_width(2)
    for x in range(-100, W + 200, 80): c.move_to(x, FLOOR); c.line_to(x - 120, H); c.stroke()
    # git logo-ish branch graph on the back wall
    c.set_source_rgba(1, 1, 1, 0.12); c.set_line_width(8)
    c.move_to(60, 320); c.line_to(660, 320); c.stroke(); c.move_to(200, 320); c.curve_to(260, 260, 320, 260, 380, 260); c.stroke()
    for x in (60, 200, 380, 520, 660): c.arc(x, 320 if x != 380 else 260, 12, 0, 2 * math.pi); c.fill()

def podium(c, t):
    rrect(c, DX - 80, 980, 160, 200, 8); fill_stroke(c, hexc("#2B2F3A"), 5)
    rrect(c, DX - 70, 940, 140, 50, 6); fill_stroke(c, hexc("#3A3F4C"), 4)
    c.set_source_rgba(0.5, 0.8, 1, 0.8 if int(t * 3) % 2 else 0.5); c.rectangle(DX - 60, 948, 120, 34); c.fill()
    text(c, "</>", DX, 975, 22, hexc("#0F1630"))

def whistle(c, s, t):
    x, y = s["hr"]
    c.save(); c.translate(x, y - 10); c.rotate(-0.3)
    rrect(c, -20, -12, 40, 24, 10); fill_stroke(c, hexc("#C9CED6"), 4); c.restore()

def ref_cap_text(c, s):
    text(c, "GIT", s["x"], s["hy"] - 50, 18, (1, 1, 1, 1))

def dev_state(t):
    s = wk.person("hero", DX, STAND_Y, expr="joy", look=(14, 0), scale=0.9)
    x, hy = DX, STAND_Y
    typing = math.sin(t * 22)
    s["hl"], s["hr"] = (x - 30, 950 + 6 * typing), (x + 30, 950 - 6 * typing)
    if t < T_BLUE0: s["expr"] = "joy" if t > 0.6 else "smirk"; s["look"] = (0, 10)
    elif t < T_CONFLICT: s["expr"] = "smirk"; s["look"] = (14, 0)
    elif t < T_WHO: s["expr"] = "shock"; s["twitch"] = 1; wk.arms(s, "head", t)
    elif t < T_DECIDE: s["expr"] = "worried"; s["sweat"] = 1; wk.arms(s, "shrug")
    elif t < T_GREEN: s["expr"] = "innocent"; s["look"] = (14, -4); s["sweat"] = 1
    elif t < T_WHYG: s["expr"] = "grin"; s["look"] = (14, 0)
    elif t < T_BLUEPLZ: s["expr"] = "smirk"; s["look"] = (14, 0); wk.arms(s, "cross")
    elif t < T_SAD: s["expr"] = "shock"; s["look"] = (14, 0); wk.arms(s, "down")
    else: s["expr"] = "cry"; s["tears"] = seg(t, T_SAD, T_SAD + 0.4); s["slump"] = 1; s["look"] = (0, 8)
    return s

def branch_state(t, which):
    if which == "blue":
        if t < T_BLUE0: return None
        s = wk.person("rahul", -150, STAND_Y, expr="joy", look=(14, 0), body="#3B6FD8", cap_color="#1E3A8A", scale=0.85)
        wk.walk(s, -150, BX, T_BLUE0, T_BLUE, t, speed=18)
        home, face = BX, 14
    else:
        if t < T_RED0: return None
        s = wk.person("col", 900, STAND_Y, expr="angry_smirk", look=(-14, 0), body="#E04A3F", scale=0.85)
        wk.walk(s, 900, RX, T_RED0, T_RED, t, speed=18)
        home, face = RX, -14
    t_in = T_BLUE if which == "blue" else T_RED
    if t < t_in: return s
    s["x"] = home; s["look"] = (face, 0)
    if t < T_CONFLICT:
        s["expr"] = "joy" if which == "blue" else "angry_smirk"; wk.arms(s, "up" if which == "blue" else "hips", t)
    elif t < T_WHO:
        s["expr"] = "angry"; s["steam"] = 1; wk.arms(s, "point_r" if which == "blue" else "point_l")
        s["x"] = home + (30 if which == "blue" else -30) * ease(seg(t, T_CODE, T_CODE + 0.3)) + 6 * math.sin(t * 30)
    elif t < T_GREEN: s["expr"] = "angry_closed"; wk.arms(s, "cross")
    elif t < T_BLUEPLZ: s["expr"] = "shock"; s["twitch"] = 1; wk.arms(s, "face")
    else:
        if which == "blue": s["expr"] = "joy"; wk.arms(s, "up", t); s["hy"] = STAND_Y - 20 * abs(math.sin(t * 8))
        else: s["expr"] = "cry"; s["tears"] = 1
    return s

def ref_state(t):
    if t < T_REF0: return None
    s = wk.person("clerk", GX, STAND_Y, expr="angry", look=(0, 0), body="#F2F2F2", tie=None, glasses=False, cap=True,
                  cap_color="#F05032", scale=0.85)
    s["hy"] = lerp(-300, STAND_Y, back_out(seg(t, T_REF0, T_CONFLICT)))     # drops in from above
    if t >= T_MGR0: s["x"] = lerp(GX, 900, ease(seg(t, T_MGR0, T_MGR0 + 0.4)))
    x, hy = s["x"], s["hy"]
    if t < T_CODE: s["hr"] = (x + 30, hy + 40); s["expr"] = "angry"            # whistle
    elif t < T_DECIDE: s["expr"] = "angry_closed"; wk.arms(s, "shake" if t < T_WHO else "cross", t)
    elif t < T_GREEN: s["expr"] = "smirk"; wk.arms(s, "point_l")
    else: s["expr"] = "shock" if t < T_MGR0 else "content"; wk.arms(s, "face")
    s["whistle"] = t < T_CODE
    return s

def mgr_state(t):
    if t < T_MGR0: return None
    s = wk.person("mgr", 900, STAND_Y, expr="content", look=(-14, 0), scale=0.85)
    wk.walk(s, 900, GX + 20, T_MGR0, T_BLUEPLZ - 0.1, t)
    if t >= T_BLUEPLZ - 0.1: s["x"] = GX + 20; s["expr"] = "smirk" if t < T_SAD else "content"; wk.arms(s, "point_l" if t < T_SAD else "cross")
    return s

def code_card(c, t):
    if not (T_CODE <= t < T_END): return
    k = back_out(seg(t, T_CODE, T_CODE + 0.3))
    c.save(); c.translate(W / 2, 430); c.scale(k, k)
    rrect(c, -300, -170, 600, 340, 16); fill_stroke(c, hexc("#0D1117"), 5, hexc("#F05032"))
    rrect(c, -300, -170, 600, 44, 16); c.set_source_rgba(*hexc("#21262D")); c.fill()
    for i, col in enumerate(("#FF5F57", "#FEBC2E", "#28C840")): c.set_source_rgba(*hexc(col)); c.arc(-272 + i * 24, -148, 8, 0, 2 * math.pi); c.fill()
    text(c, "style.css", 0, -140, 20, hexc("#C9D1D9"), font="DejaVu Sans Mono")
    if t < T_GREEN + 0.6:
        lines = [("button {", "#C9D1D9"), ("<<<<<<< HEAD", "#FF7B72"), ("  color: blue;", "#79C0FF"), ("=======", "#C9D1D9"),
                 ("  color: red;", "#FF7B72"), (">>>>>>> feature/red", "#FF7B72"), ("}", "#C9D1D9")]
        if t >= T_GREEN:   # dev deletes the markers line by line
            n = int(6 * seg(t, T_GREEN, T_GREEN + 0.55))
            lines = lines[:1] + lines[1 + n:] if n < 6 else [("button {", "#C9D1D9"), ("}", "#C9D1D9")]
    elif t < T_SAD + 0.4:
        lines = [("button {", "#C9D1D9"), ("  color: green;", "#56D364"), ("}", "#C9D1D9")]
    else:
        lines = [("button {", "#C9D1D9"), ("  color: blue;", "#79C0FF"), ("}", "#C9D1D9")]
    for i, (ln, col) in enumerate(lines):
        text(c, ln, -270, -90 + i * 38, 26, hexc(col), anchor="l", font="DejaVu Sans Mono")
    if T_DECIDE + 0.4 <= t < T_GREEN:   # the real fix, step by step
        steps = [("1. Edit the file", T_DECIDE + 0.5), ("2. git add", T_DECIDE + 1.4), ("3. git commit", T_DECIDE + 2.1)]
        for j, (lbl, t0) in enumerate(steps):
            if t < t0: continue
            kk = back_out(seg(t, t0, t0 + 0.2))
            c.save(); c.translate(150, -60 + j * 56); c.scale(kk, kk)
            rrect(c, -120, -22, 240, 44, 10); fill_stroke(c, hexc("#2FB463"), 3, hexc("#FFFFFF"))
            text(c, lbl, 0, 8, 22, (1, 1, 1, 1)); c.restore()
    c.restore()

def button_preview(c, t, x, y, col, t0, t1):
    if not (t0 <= t < t1): return
    k = back_out(seg(t, t0, t0 + 0.25)) * (1 - seg(t, t1 - 0.12, t1))
    c.save(); c.translate(x, y); c.scale(k, k)
    rrect(c, -90, -32, 180, 64, 32); fill_stroke(c, hexc(col), 5)
    text(c, "BUY NOW", 0, 10, 26, (1, 1, 1, 1)); c.restore()

def story(t):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(surf); c.set_antialias(cairo.ANTIALIAS_BEST)
    d, b, r, g, m = dev_state(t), branch_state(t, "blue"), branch_state(t, "red"), ref_state(t), mgr_state(t)
    sh = 0
    for t0, dd, a in ((T_CONFLICT, 0.5, 10), (T_GREEN + 0.6, 0.3, 5), (T_WHYG, 0.3, 6), (T_BLUEPLZ, 0.4, 8)):
        if t0 <= t < t0 + dd: sh = a * (1 - seg(t, t0, t0 + dd))
    z = 1.0
    if T_SAD <= t: z += 0.14 * ease(seg(t, T_SAD, T_SAD + 1.0))
    c.save(); c.translate(W / 2 + sh * math.sin(t * 97), 820 + sh * math.cos(t * 83)); c.scale(z, z); c.translate(-W / 2, -820)
    arena(c, t)
    wk.put(c, d, t); podium(c, t)
    for s in (b, r, g, m):
        wk.put(c, s, t)
    if g:
        ref_cap_text(c, g)
        if g["whistle"]: whistle(c, g, t)
    for s, lbl, col in ((b, "feature/blue", "#3B6FD8"), (r, "feature/red", "#E04A3F")):
        if s: wk.label_tag(c, s["x"], s["hy"] - 120, lbl, col, 20, (1, 1, 1, 1))
    if g and g["hy"] > 0: wk.label_tag(c, g["x"], g["hy"] - 120, "GIT", "#F05032", 22, (1, 1, 1, 1))
    c.restore()
    if T_CONFLICT <= t < T_CONFLICT + 0.25: wk.flash(c, t, T_CONFLICT, (1, 0.15, 0.1), 0.25, 0.45)
    # terminal at the start
    if t < T_BLUE0 + 0.2:
        k = back_out(seg(t, 0.1, 0.4)) * (1 - seg(t, T_BLUE0, T_BLUE0 + 0.2))
        c.save(); c.translate(W / 2, 420); c.scale(k, k)
        rrect(c, -280, -70, 560, 140, 14); fill_stroke(c, hexc("#0D1117"), 5)
        cmd = "$ git merge feature/red"; n = int(len(cmd) * seg(t, 0.3, 1.3))
        text(c, cmd[:n] + ("_" if int(t * 4) % 2 else ""), -250, 10, 30, hexc("#56D364"), anchor="l", font="DejaVu Sans Mono")
        c.restore()
    bubble(c, t, 0.1, T_BLUE0, 300, 620, ["Just merging two", "branches. Easy!"], (-170, 110), emo="smile", size=28)
    button_preview(c, t, BX, 440, "#3B6FD8", T_BLUE, T_CONFLICT)
    bubble(c, t, T_BLUE, T_RED, 330, 600, ["I made the", "button BLUE!"], (-50, 100), emo="muscle", size=28)
    button_preview(c, t, RX, 440, "#E04A3F", T_RED, T_CONFLICT)
    bubble(c, t, T_RED, T_CONFLICT, 470, 600, ["I changed the SAME", "line to RED!"], (130, 100), emo="fire", size=26)
    wk.stamp(c, t, T_CONFLICT, T_CODE + 0.3, "MERGE CONFLICT!", "#D93A3A", 440, 56, -0.06, emo="exploding")
    wk.burst(c, t, T_CONFLICT, GX, 680, "#FFD23F", 14, 120, 360, 0.5)
    code_card(c, t)
    bubble(c, t, T_WHO, T_DECIDE, 220, 690, ["Who wins?!", "Blue or red?!"], (-110, 60), emo="scream", size=28)
    bubble(c, t, T_DECIDE, T_GREEN, 470, 690, ["YOU decide! Edit the file,", "then git add + commit."], (-30, 60), emo="point", size=24)
    bubble(c, t, T_GREEN + 0.4, T_WHYG, 220, 690, ["Fine. I choose...", "GREEN!"], (-110, 60), emo="sparkle", size=28)
    bubble(c, t, T_WHYG, T_MGR0, 430, 690, ["GREEN?!", "Why green?!"], (-160, 60), emo="scream", size=28)
    wk.stamp(c, t, T_BLUEPLZ, T_SAD + 0.2, "“Make it blue.”", "#4A4F5C", 700, 56, 0.05, emo="tired" if False else "skull")
    bubble(c, t, T_SAD, T_END, 260, 690, ["Merge conflict...", "with my MANAGER."], (-150, 60), emo="crying", size=28)
    wk.series(c, "Tech as People #2", "#F05032")
    wk.end_card(c, t, T_END, "Merge conflict? Edit the file,", "then git add + git commit", "#56D364", "laptop", "Save this for later")
    wk.caption(c, "POV: Merging two branches", "laptop", 30)
    return surf

if __name__ == "__main__":
    wk.run(story, DUR, CO_SRC, "1 MINUTE EARLIER", "mc", "20261222-techppl2-merge-conflict.mp4", "audio_merge_conflict.wav")
