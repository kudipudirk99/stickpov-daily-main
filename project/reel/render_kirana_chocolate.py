"""Everyday life: Kirana #1 "No change, take a chocolate" (Christmas Eve).  'One milk packet, please!' -> '48 rupees.' (hero pays
50) -> 'No change. Take a chocolate.' -> 'Again chocolate?' -> every day for 1 month (jar fills, x30) -> hero comes back with
the jar: '200 rupees of rice, please. Here!' (pours chocolates) -> 'Chocolates?! Only cash, sir!' -> 'But YOU gave them to
me!' -> shopkeeper's kid: 'Chocolates! Deal!' (grabs the jar, runs) -> 'Fine... take the rice.' -> 'And your change... one
chocolate.'   Voices: tts/lines_kirana_chocolate_ipa.txt (kc1-kc10).  Audio: audio_kirana_chocolate.py."""
import cairo, math
from render import (W, H, FLOOR, SIT_Y, STAND_Y, clamp, lerp, seg, ease, ease_out, back_out, hexc, mixc,
                    draw_emoji, rrect, fill_stroke, text, text_width, limb)
from render2 import bubble, banner
import wk

DUR = 23.4
CO_SRC = 13.7
T_PRICE = 1.3
T_NOCHANGE, T_CHOC1 = 3.0, 3.8
T_AGAIN = 5.1
T_MONTH0, T_MONTH1 = 6.0, 9.0
T_RICE, T_POUR = 9.2, 10.6
T_CASH = 11.6
T_YOU = 13.7
T_KID0, T_DEAL, T_KIDRUN = 14.8, 15.2, 16.2
T_FINE = 16.8
T_CHANGE = 18.4
T_END = 20.4
HX, SX = 200, 520
CT = 960

def choc(c, x, y, s=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    for side in (-1, 1):
        c.move_to(side * 18, 0); c.line_to(side * 32, -10); c.line_to(side * 32, 10); c.close_path(); fill_stroke(c, hexc("#F2C14E"), 2.5)
    c.save(); c.scale(1, 0.62); c.arc(0, 0, 20, 0, 2 * math.pi); c.restore(); fill_stroke(c, hexc("#E8A23A"), 3)
    c.set_source_rgba(1, 1, 1, 0.6); c.set_line_width(3); c.move_to(-8, -6); c.line_to(6, -6); c.stroke()
    c.restore()

def shop(c, t):
    c.set_source_rgba(*hexc("#F5E1B8")); c.rectangle(0, 0, W, FLOOR); c.fill()
    # sign board + Christmas garland
    rrect(c, 120, 220, 480, 80, 10); fill_stroke(c, hexc("#2F6FDB"), 5)
    text(c, "KIRANA STORE", 360, 275, 40, (1, 1, 1, 1))
    for i in range(16):
        x = 40 + i * 42; y = 330 + 14 * math.sin(i * 0.8)
        c.set_source_rgba(*hexc(["#D93A3A", "#2FB463", "#FFD23F"][i % 3])); c.arc(x, y, 9, 0, 2 * math.pi); c.fill()
        if int(t * 3 + i) % 3 == 0: c.set_source_rgba(1, 1, 0.7, 0.6); c.arc(x, y, 15, 0, 2 * math.pi); c.fill()
    draw_emoji(c, "sparkle", 610, 200, 50)
    # shelves with packets
    for r, y in enumerate((420, 560, 700, 840)):
        c.set_source_rgba(*hexc("#8A5A3B")); c.rectangle(260, y + 90, 460, 14); c.fill()
        for i in range(7):
            x = 280 + i * 62; col = ["#E04A3F", "#2FB463", "#FFD23F", "#3B6FD8", "#FF9F1C", "#7B2CBF", "#FF8FB1"][(i + r * 2) % 7]
            rrect(c, x, y + 20 + (i % 2) * 10, 50, 70 - (i % 2) * 10, 4); fill_stroke(c, hexc(col), 3)
    # hanging chips strip (left)
    for i in range(5):
        y = 420 + i * 70; sway = 4 * math.sin(t * 2 + i)
        rrect(c, 60 + sway, y, 60, 60, 6); fill_stroke(c, hexc(["#FFD23F", "#E04A3F", "#2FB463"][i % 3]), 3)
    limb(c, [(90, 400), (90, 420)], 3)
    c.set_source_rgba(*hexc("#C9B48F")); c.rectangle(0, FLOOR, W, H - FLOOR); c.fill()

def counter(c, t, pile):
    c.set_source_rgba(*hexc("#A0673F")); c.rectangle(300, CT, W - 300, FLOOR - CT); c.fill()
    c.set_source_rgba(0, 0, 0, 1); c.set_line_width(5); c.rectangle(300, CT, W, FLOOR - CT); c.stroke()
    rrect(c, 290, CT - 14, W - 280, 28, 6); fill_stroke(c, hexc("#C48552"), 5)
    for i, x in enumerate((640, 690)):   # candy jars
        rrect(c, x - 22, CT - 80, 44, 68, 10); fill_stroke(c, (0.85, 0.95, 1, 0.5), 3)
        for j in range(4): choc(c, x - 8 + (j % 2) * 16, CT - 30 - j * 12, 0.35, j)
    if pile > 0:   # chocolates poured on the counter
        for i in range(int(30 * pile)):
            choc(c, 330 + (i * 37) % 250, CT - 14 - (i // 7) * 12 - 6 * math.sin(i), 0.55, i * 0.7)

def santa_hat(c, s):
    x, hy = s["x"], s["hy"]
    c.save(); c.translate(x, hy - 70); c.rotate(-0.15)
    c.move_to(-70, 10); c.curve_to(-30, -90, 40, -110, 90, -40); c.line_to(70, 10); c.close_path(); fill_stroke(c, hexc("#D93A3A"), 5)
    rrect(c, -80, -4, 160, 30, 15); fill_stroke(c, (1, 1, 1, 1), 4)
    c.arc(92, -42, 16, 0, 2 * math.pi); fill_stroke(c, (1, 1, 1, 1), 4)
    c.restore()

def hero_state(t):
    s = wk.person("hero", HX, STAND_Y, expr="joy", look=(14, 0))
    x, hy = HX, STAND_Y
    if t < 0.8: wk.walk(s, -150, HX, 0.0, 0.8, t); return s
    if t < T_NOCHANGE: s["expr"] = "joy"; s["hr"] = (x + 120, hy + 120); s["note"] = T_PRICE + 0.5 <= t
    elif t < T_AGAIN: s["expr"] = "frozen" if t < T_CHOC1 else "innocent"; s["hr"] = (x + 110, hy + 140); s["choc"] = t >= T_CHOC1
    elif t < T_MONTH0: s["expr"] = "worried"; s["sweat"] = 1; s["hr"] = (x + 90, hy + 150); s["choc"] = True
    elif t < T_MONTH1:
        s["expr"] = ["innocent", "worried", "tired", "angry_closed"][min(3, int(4 * seg(t, T_MONTH0, T_MONTH1)))]
        s["hr"] = (x + 110, hy + 130 + 10 * math.sin(t * 9))
    elif t < T_CASH:
        s["expr"] = "angry_smirk"; s["jar"] = t < T_POUR + 0.6; s["hl"], s["hr"] = (x + 40, hy + 120), (x + 130, hy + 110)
        if t >= T_POUR: s["hr"] = (x + 150, hy + 40); s["hl"] = (x + 120, hy + 60)
    elif t < T_YOU: s["expr"] = "shock"; s["twitch"] = 1; wk.arms(s, "shrug")
    elif t < T_KID0: s["expr"] = "angry"; s["steam"] = 1; wk.arms(s, "point_r"); s["x"] = x + 30
    elif t < T_FINE: s["expr"] = "shock"; s["look"] = (14, 0); wk.arms(s, "face")
    elif t < T_CHANGE: s["expr"] = "joy"; s["rice"] = True; wk.arms(s, "hold"); s["hy"] = hy - 12 * abs(math.sin(t * 8))
    else:
        s["expr"] = "frozen" if t < T_CHANGE + 1.2 else "joy"; s["rice"] = True; wk.arms(s, "hold")
        if t >= T_CHANGE + 1.2: wk.arms(s, "face" if t < T_CHANGE + 1.6 else "up", t); s["rice"] = False
    return s

def keeper_state(t):
    s = wk.person("uncle", SX, SIT_Y - 70, expr="content", look=(-14, 0))
    x, hy = SX, SIT_Y - 70
    s["hl"], s["hr"] = (x - 60, CT - 10), (x + 60, CT - 10)
    if t < T_PRICE: s["expr"] = "content"
    elif t < T_NOCHANGE: s["expr"] = "smirk"; s["hl"] = (x - 120, CT - 60)
    elif t < T_AGAIN: s["expr"] = "innocent"; s["hl"] = (x - 140, CT - 80 + 10 * math.sin(t * 4))
    elif t < T_MONTH1: s["expr"] = "innocent"; s["hl"] = (x - 130, CT - 70 + 10 * math.sin(t * 9))
    elif t < T_CASH: s["expr"] = "shock" if t >= T_POUR else "content"; s["twitch"] = 1 if t >= T_POUR else 0
    elif t < T_KID0: s["expr"] = "angry"; s["steam"] = 1; wk.arms(s, "shake" if t < T_YOU else "point_l", t)
    elif t < T_FINE: s["expr"] = "shock"; wk.arms(s, "face")
    elif t < T_CHANGE: s["expr"] = "tired"; s["slump"] = 1; s["hl"] = (x - 140, CT - 60)
    else: s["expr"] = "smirk" if t < T_CHANGE + 1.2 else "joy"; s["hl"] = (x - 140, CT - 80); s["give"] = True
    return s

def kid_state(t):
    if not (T_KID0 <= t < T_KIDRUN + 0.6): return None
    s = wk.person("kid", 900, STAND_Y, expr="joy", look=(-14, 0), scale=0.8, body="#FF9F1C")
    if t < T_DEAL: wk.walk(s, 900, 430, T_KID0, T_DEAL, t, speed=20, bounce=14)
    elif t < T_KIDRUN: s["x"] = 430; s["expr"] = "joy"; wk.arms(s, "up", t)
    else: wk.walk(s, 430, 900, T_KIDRUN, T_KIDRUN + 0.5, t, speed=22, bounce=14); s["jar"] = True; s["look"] = (14, 0)
    return s

def props(c, s, t):
    if s is None: return
    if s.get("note"):
        x, y = s["hr"]; c.save(); c.translate(x + 10, y - 20); c.rotate(-0.1)
        rrect(c, -36, -18, 72, 36, 4); fill_stroke(c, hexc("#8FD18A"), 3); text(c, "50", 0, 9, 22, hexc("#1E5E2A")); c.restore()
    if s.get("choc"): choc(c, s["hr"][0] + 10, s["hr"][1] - 20, 0.9, -0.3)
    if s.get("jar"):
        x, y = s["hr"] if s.get("who") != "kid" else (s["x"] + 60, s["hy"] + 120)
        c.save(); c.translate(x - 40, y - 40)
        rrect(c, -50, -60, 100, 120, 16); fill_stroke(c, (0.85, 0.95, 1, 0.55), 4)
        for j in range(12): choc(c, -28 + (j % 3) * 28, 40 - (j // 3) * 24, 0.5, j)
        c.restore()
    if s.get("rice"):
        x, y = (s["hl"][0] + s["hr"][0]) / 2, s["hl"][1]
        rrect(c, x - 55, y - 80, 110, 110, 14); fill_stroke(c, hexc("#FFF6D6"), 4); text(c, "RICE", x, y - 15, 26, hexc("#8A5A3B"))
    if s.get("give"): choc(c, s["hl"][0] - 10, s["hl"][1] - 20, 0.9, 0.3)

def month_card(c, t):
    if not (T_MONTH0 <= t < T_MONTH1): return
    k = back_out(seg(t, T_MONTH0, T_MONTH0 + 0.3)) * (1 - seg(t, T_MONTH1 - 0.15, T_MONTH1))
    day = 1 + int(29 * seg(t, T_MONTH0 + 0.3, T_MONTH1 - 0.4))
    c.save(); c.translate(W / 2, 520); c.scale(k, k)
    # calendar
    rrect(c, -280, -150, 220, 260, 14); fill_stroke(c, (1, 1, 1, 1), 5)
    c.save(); rrect(c, -280, -150, 220, 260, 14); c.clip(); c.set_source_rgba(*hexc("#D93A3A")); c.rectangle(-290, -160, 240, 70); c.fill(); c.restore()
    rrect(c, -280, -150, 220, 260, 14); c.set_source_rgba(0, 0, 0, 1); c.set_line_width(5); c.stroke()
    text(c, "DAY", -170, -105, 28, (1, 1, 1, 1)); text(c, str(day), -170, 50, 100, hexc("#222222"))
    # jar filling up
    rrect(c, 40, -150, 220, 260, 30); fill_stroke(c, (0.85, 0.95, 1, 0.7), 5)
    for j in range(day):
        choc(c, 80 + (j % 4) * 46, 80 - (j // 4) * 30, 0.6, j)
    text(c, f"x{day}", 150, 160, 40, hexc("#E8A23A"))
    c.restore()

def story(t):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(surf); c.set_antialias(cairo.ANTIALIAS_BEST)
    h, k_, kid = hero_state(t), keeper_state(t), kid_state(t)
    sh = 0
    for t0, d, a in ((T_NOCHANGE, 0.3, 5), (T_POUR, 0.4, 6), (T_CASH, 0.4, 8), (T_YOU, 0.5, 10), (T_KIDRUN, 0.3, 6), (T_CHANGE + 1.2, 0.3, 6)):
        if t0 <= t < t0 + d: sh = a * (1 - seg(t, t0, t0 + d))
    z = 1.0
    if T_NOCHANGE <= t < T_MONTH0: z += 0.12 * ease(seg(t, T_NOCHANGE, T_MONTH0))
    if T_YOU <= t < T_KID0: z += 0.12 * ease(seg(t, T_YOU, T_YOU + 0.3))
    pile = ease(seg(t, T_POUR, T_POUR + 0.8)) if t < T_KIDRUN else 0
    c.save(); c.translate(360 + sh * math.sin(t * 97), 820 + sh * math.cos(t * 83)); c.scale(z, z); c.translate(-360, -820)
    shop(c, t)
    c.save(); c.rectangle(300, 0, W, CT); c.clip(); wk.put(c, k_, t); santa_hat(c, k_); c.restore()
    counter(c, t, pile)
    props(c, k_, t)
    wk.put(c, h, t); props(c, h, t)
    if kid: wk.put(c, kid, t); props(c, kid, t)
    if T_POUR <= t < T_POUR + 0.8:   # chocolates flying out of the jar
        for i in range(10):
            ph = seg(t, T_POUR + i * 0.04, T_POUR + 0.5 + i * 0.04)
            if 0 < ph < 1: choc(c, lerp(HX + 110, 340 + i * 22, ph), lerp(STAND_Y + 40, CT - 20, ph) - 80 * math.sin(math.pi * ph), 0.6, ph * 8)
    if T_YOU <= t < T_KID0:   # lightning between them
        c.set_source_rgba(*hexc("#FFD23F")); c.set_line_width(7)
        x0, x1 = HX + 120, SX - 90
        c.move_to(x0, 640)
        for i in range(1, 7): c.line_to(lerp(x0, x1, i / 6), 640 + (24 if i % 2 else -24) * math.sin(t * 40 + i))
        c.stroke()
    c.restore()
    bubble(c, t, 0.1, T_PRICE, 260, 520, ["One milk packet,", "please!"], (-60, 120), emo="smile", size=28)
    bubble(c, t, T_PRICE, T_NOCHANGE, 500, 470, ["48 rupees."], (20, 110), size=30)
    bubble(c, t, T_NOCHANGE, T_AGAIN, 470, 470, ["No change.", "Take a chocolate."], (40, 120), emo="slight_smile", size=28)
    bubble(c, t, T_AGAIN, T_MONTH0, 260, 520, ["AGAIN", "chocolate?"], (-60, 120), emo="think", size=30)
    month_card(c, t)
    banner(c, t, "EVERY DAY FOR 1 MONTH", "calendar", hexc("#3B6FD8"), T_MONTH0, T_MONTH1)
    bubble(c, t, T_RICE, T_CASH, 270, 500, ["200 rupees of rice,", "please. HERE!"], (-70, 120), emo="muscle", size=28)
    bubble(c, t, T_CASH, T_YOU, 470, 470, ["Chocolates?!", "Only CASH, sir!"], (40, 120), emo="angry", size=28, color=hexc("#FFE1E1"))
    bubble(c, t, T_YOU, T_KID0, 270, 500, ["But YOU gave", "them to me!"], (-40, 120), emo="angry", size=28, color=hexc("#FFE1E1"))
    bubble(c, t, T_DEAL, T_KIDRUN + 0.4, 430, 640, ["Chocolates!", "DEAL!"], (0, 110), emo="heart_eyes", size=30)
    bubble(c, t, T_FINE, T_CHANGE, 480, 470, ["Fine...", "take the rice."], (30, 120), emo="tired", size=28)
    bubble(c, t, T_CHANGE, T_END, 470, 470, ["And your change...", "one chocolate."], (40, 120), emo="slight_smile", size=28)
    wk.stamp(c, t, T_CHANGE + 1.2, T_END, "CHANGE = CHOCOLATE", "#E8A23A", 330, 46, -0.05, emo="skull")
    wk.series(c, "Everyday life: Kirana #1", "#2F6FDB")
    wk.end_card(c, t, T_END, "No change? Every kirana uncle:", "“Take a chocolate.”", "#F2C14E", "skull", "Tag your kirana uncle")
    wk.caption(c, "POV: “No change, take a chocolate”", "money", 26)
    return surf

if __name__ == "__main__":
    wk.run(story, DUR, CO_SRC, "1 MONTH EARLIER", "kc", "20261224-life2-kirana-chocolate-change.mp4", "audio_kirana_chocolate.wav")
