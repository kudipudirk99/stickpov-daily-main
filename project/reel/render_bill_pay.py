"""Friends #3: "Who pays the bill?".  Restaurant party, Rahul: 'Best dinner ever! Order more!' -> waiter drops the bill
(Rs 4,800), music stops -> Kiran: 'Oh! Mom is calling!' (runs) -> Vamsi: 'Washroom! Be right back!' (runs) -> Rahul: 'Bro...
I forgot my wallet.' -> 'AGAIN?! Every single time?!' -> 'Fine... I'll pay.' (his wallet is missing) -> waiter: 'Sir, the bill
is already paid.' -> Rahul: 'I paid, bro! First time ever!' -> 'Rahul... I'm so proud of you.' (hug) -> 'With YOUR card. You
left it at my place!'   Voices: tts/lines_bill_pay_ipa.txt (bp1-bp10).  Audio: audio_bill_pay.py."""
import cairo, math
from render import (W, H, FLOOR, SIT_Y, STAND_Y, clamp, lerp, seg, ease, ease_out, back_out, hexc, mixc,
                    draw_emoji, rrect, fill_stroke, text, text_width, limb)
from render2 import bubble, banner
import wk

DUR = 22.8
CO_SRC = 8.4
T_WAITER0, T_BILL = 1.8, 2.3
T_MOM, T_MOMRUN = 3.1, 4.2
T_WASH, T_WASHRUN = 4.8, 6.1
T_WALLET = 6.7
T_AGAIN = 8.4
T_FINE, T_NOWALLET = 9.9, 11.0
T_PAID = 11.6
T_RAHUL = 13.8
T_BACK = 14.0
T_PROUD = 15.8
T_CARD = 17.8
T_END = 19.8
KX, HX, RX, VX = 110, 300, 480, 640
TT = 985   # table top

def restaurant(c, t):
    c.set_source_rgba(*hexc("#7A4A2E")); c.rectangle(0, 0, W, FLOOR); c.fill()
    c.set_source_rgba(*hexc("#8A5636"))
    for x in range(0, W, 80): c.rectangle(x, 0, 36, FLOOR); c.fill()
    # hanging lamps
    for x in (140, 360, 580):
        limb(c, [(x, 0), (x, 300)], 3)
        c.move_to(x - 50, 340); c.line_to(x - 20, 300); c.line_to(x + 20, 300); c.line_to(x + 50, 340); c.close_path(); fill_stroke(c, hexc("#F2C14E"), 4)
        g = cairo.RadialGradient(x, 360, 10, x, 360, 220); g.add_color_stop_rgba(0, 1, 0.9, 0.5, 0.35); g.add_color_stop_rgba(1, 1, 0.9, 0.5, 0)
        c.set_source(g); c.arc(x, 360, 220, 0, 2 * math.pi); c.fill()
    # menu board
    rrect(c, 230, 420, 260, 150, 10); fill_stroke(c, hexc("#1F2A20"), 6, hexc("#8A5A3B"))
    text(c, "TODAY'S SPECIAL", 360, 460, 22, hexc("#FFD23F"))
    text(c, "Biryani • Kebab • Naan", 360, 500, 18, (1, 1, 1, 0.9), weight=cairo.FONT_WEIGHT_NORMAL)
    text(c, "Dessert • Mojito", 360, 530, 18, (1, 1, 1, 0.9), weight=cairo.FONT_WEIGHT_NORMAL)
    c.set_source_rgba(*hexc("#3A2A20")); c.rectangle(0, FLOOR, W, H - FLOOR); c.fill()

def table(c, t):
    rrect(c, 20, TT, 680, 40, 10); fill_stroke(c, hexc("#FFFFFF"), 5)
    c.set_source_rgba(*hexc("#D93A3A")); c.rectangle(20, TT + 30, 680, 170); c.fill()
    c.set_source_rgba(0, 0, 0, 1); c.set_line_width(5); c.rectangle(20, TT + 30, 680, 170); c.stroke()
    for x in (KX, HX, RX, VX):   # plates (empty after the party)
        c.save(); c.translate(x, TT + 6); c.scale(1, 0.3); c.arc(0, 0, 46, 0, 2 * math.pi); c.restore(); fill_stroke(c, hexc("#F2F2F2"), 4)
        if t < T_BILL:
            c.save(); c.translate(x, TT); c.scale(1, 0.5); c.arc(0, 0, 26, math.pi, 2 * math.pi); c.restore(); c.set_source_rgba(*hexc("#F2B544")); c.fill()
    if t >= T_BILL:   # the bill folder
        k = back_out(seg(t, T_BILL, T_BILL + 0.2))
        c.save(); c.translate(390, TT + 2); c.scale(k, k); c.rotate(-0.05)
        rrect(c, -50, -14, 100, 24, 4); fill_stroke(c, hexc("#1B1B1F"), 3); c.restore()

def friend(who, x, **kw):
    return wk.person(who, x, SIT_Y, expr="joy", look=(0, 0), **kw)

def seated_party(s, t):
    s["hy"] = SIT_Y - 14 * abs(math.sin(t * 9 + s["x"])); s["expr"] = "joy"; wk.arms(s, "up", t + s["x"])

def run_off(s, x1, t0, t):
    k = seg(t, t0, t0 + 0.5)
    s["hy"] = lerp(SIT_Y, STAND_Y, ease(seg(t, t0, t0 + 0.15))); s["legs"] = "walk"; s["phase"] = t * 20
    s["x"] = lerp(s["x"], x1, ease(k)); wk.arms(s, "swing")

def kiran_state(t):
    s = friend("hero", KX, body="#2FB463", tie=None)
    if t < T_BILL: seated_party(s, t); return s
    if t < T_MOM: s["expr"] = "frozen"; return s
    if t < T_MOMRUN: s["expr"] = "innocent"; s["phone"] = True; s["hr"] = (KX + 70, SIT_Y + 15); s["look"] = (-14, 0); return s
    if t < T_BACK:
        if t < T_MOMRUN + 0.6: run_off(s, -200, T_MOMRUN, t); s["expr"] = "grin"; s["look"] = (-14, 0); return s
        return None
    s["x"] = lerp(-200, KX, ease(seg(t, T_BACK, T_BACK + 0.4))); s["hy"] = STAND_Y
    s["expr"] = "shock"; wk.arms(s, "face")
    if t >= T_CARD + 0.5: s["expr"] = "joy"; wk.arms(s, "clap", t)
    return s

def vamsi_state(t):
    s = friend("hero", VX, body="#7B2CBF", tie=None, glasses=True)
    if t < T_BILL: seated_party(s, t); return s
    if t < T_WASH: s["expr"] = "frozen"; s["look"] = (-10, 0); return s
    if t < T_WASHRUN: s["expr"] = "worried"; s["sweat"] = 1; s["look"] = (14, 0); wk.arms(s, "point_r"); return s
    if t < T_BACK:
        if t < T_WASHRUN + 0.6: run_off(s, 900, T_WASHRUN, t); s["expr"] = "grin"; s["look"] = (14, 0); return s
        return None
    s["x"] = lerp(900, VX, ease(seg(t, T_BACK, T_BACK + 0.4))); s["hy"] = STAND_Y
    s["expr"] = "shock"; wk.arms(s, "face")
    if t >= T_CARD + 0.5: s["expr"] = "joy"; wk.arms(s, "clap", t)
    return s

def rahul_state(t):
    s = friend("rahul", RX)
    x, hy = RX, SIT_Y
    if t < T_BILL: seated_party(s, t); return s
    if t < T_WALLET: s["expr"] = "frozen" if t < 3.0 else "innocent"; s["look"] = (-10, 6); return s
    if t < T_AGAIN: s["expr"] = "sweat_smile" if False else "innocent"; s["sweat"] = 1; s["look"] = (-14, 0); wk.arms(s, "shrug"); return s
    if t < T_PAID: s["expr"] = "innocent"; s["look"] = (-14, -6); s["hy"] = hy + 4 * math.sin(t * 6); return s
    if t < T_RAHUL: s["expr"] = "smirk" if int(t * 2.5) % 2 else "angry_smirk"; s["look"] = (-14, 0); s["hy"] = hy + 5 * math.sin(t * 9); wk.arms(s, "cross"); return s
    if t < T_PROUD: s["expr"] = "joy"; wk.arms(s, "up", t); s["hy"] = STAND_Y; s["legs"] = "stand"; return s
    if t < T_CARD: s["expr"] = "content"; s["hy"] = STAND_Y; s["legs"] = "stand"; s["x"] = x - 50; s["look"] = (-14, 0); wk.arms(s, "hold"); return s
    s["expr"] = "grin"; s["hy"] = STAND_Y; s["legs"] = "stand"; s["x"] = x; s["look"] = (-14, 0)
    s["hr"] = (x + 30, STAND_Y - 60); s["card"] = True; wk.arms(s, "point_l"); s["hr"] = (x + 90, STAND_Y + 40)
    return s

def hero_state(t):
    s = friend("hero", HX)
    x, hy = HX, SIT_Y
    if t < T_BILL: seated_party(s, t); return s
    if t < T_MOM: s["expr"] = "frozen"; return s
    if t < T_WALLET: s["expr"] = "shock" if t < T_MOMRUN + 0.6 else "worried"; s["look"] = (-14 if t < T_WASH else 14, 0); s["sweat"] = 1; return s
    if t < T_AGAIN: s["expr"] = "angry_closed"; s["look"] = (14, 0); return s
    if t < T_FINE: s["expr"] = "angry"; s["steam"] = 1; s["look"] = (14, 0); wk.arms(s, "shake", t); return s
    if t < T_NOWALLET:
        s["expr"] = "sad"; s["tears"] = 0.5; s["look"] = (0, 8); s["slump"] = 1
        s["hl"], s["hr"] = (x - 70, hy + 230), (x + 70, hy + 230); return s           # pats his pockets
    if t < T_PAID: s["expr"] = "shock"; s["twitch"] = 1; wk.arms(s, "shrug"); return s
    if t < T_RAHUL: s["expr"] = "shock"; s["look"] = (14 if int(t * 3) % 2 else -14, -6); s["twitch"] = 1; s["hy"] = hy - 10 * abs(math.sin(t * 7)); return s
    if t < T_PROUD: s["expr"] = "shock"; s["look"] = (14, 0); s["twitch"] = 1; return s
    if t < T_CARD:
        s["hy"] = STAND_Y; s["legs"] = "stand"; s["x"] = x + 60; s["expr"] = "cry"; s["tears"] = 0.8; s["look"] = (14, 0); wk.arms(s, "hold"); return s
    k = ease(seg(t, T_CARD + 0.9, T_CARD + 1.2))
    s["hy"] = lerp(STAND_Y, SIT_Y + 60, k); s["legs"] = "stand" if k < 0.5 else "hidden"; s["x"] = x
    s["expr"] = "shock" if k < 0.5 else "dizzy"; wk.arms(s, "head", t)
    return s

def waiter_state(t):
    if t < T_WAITER0 or (T_MOM <= t < T_PAID - 0.4) or t >= T_RAHUL + 0.5: return None
    s = wk.person("clerk", 900, STAND_Y, expr="content", look=(-14, 0), body="#FFFFFF", tie="#111111", glasses=False, scale=0.9)
    if t < T_MOM: wk.walk(s, 900, 560, T_WAITER0, T_BILL - 0.1, t)
    else: wk.walk(s, 900, 560, T_PAID - 0.4, T_PAID, t)
    if t >= T_BILL - 0.1 and t < T_MOM: s["x"] = 560; s["expr"] = "smirk"; s["hl"] = (480, TT - 20)
    if t >= T_PAID: s["x"] = 560; s["expr"] = "content"; wk.arms(s, "point_l")
    if t >= T_RAHUL: s["x"] = lerp(560, 900, ease(seg(t, T_RAHUL, T_RAHUL + 0.5)))
    return s

def bill_card(c, t):
    if not (T_BILL + 0.1 <= t < T_MOM + 0.3): return
    k = back_out(seg(t, T_BILL + 0.1, T_BILL + 0.4)) * (1 - seg(t, T_MOM + 0.15, T_MOM + 0.3))
    c.save(); c.translate(W / 2, 470); c.scale(k, k); c.rotate(-0.04)
    rrect(c, -170, -150, 340, 300, 10); fill_stroke(c, hexc("#FFFFFF"), 5)
    text(c, "BILL", 0, -100, 34, hexc("#222222"))
    for i, (a, b) in enumerate((("Biryani x4", "1,600"), ("Kebab x3", "1,200"), ("Mojito x6", "1,200"), ("Dessert x4", "800"))):
        text(c, a, -140, -50 + i * 38, 22, hexc("#444444"), anchor="l", weight=cairo.FONT_WEIGHT_NORMAL)
        text(c, b, 140, -50 + i * 38, 22, hexc("#444444"), anchor="r", weight=cairo.FONT_WEIGHT_NORMAL)
    text(c, "TOTAL: Rs 4,800", 0, 125, 34, hexc("#D93A3A"))
    c.restore()

def confetti(c, t, t0, t1):
    if not (t0 <= t < t1): return
    cols = ["#FF4F8B", "#FFD23F", "#2FB463", "#3B6FD8", "#FF9F1C"]
    for i in range(36):
        ph = ((t - t0) * 0.7 + (i * 0.37) % 1) % 1
        x = (i * 97) % W + 30 * math.sin(t * 3 + i); y = -40 + ph * (H + 80)
        c.save(); c.translate(x, y); c.rotate(t * 5 + i); c.set_source_rgba(*hexc(cols[i % 5])); c.rectangle(-8, -4, 16, 8); c.fill(); c.restore()

def story(t):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(surf); c.set_antialias(cairo.ANTIALIAS_BEST)
    k_, h_, r_, v_, w_ = kiran_state(t), hero_state(t), rahul_state(t), vamsi_state(t), waiter_state(t)
    sh = 0
    for t0, d, a in ((T_BILL, 0.4, 8), (T_AGAIN, 0.5, 9), (T_NOWALLET, 0.3, 6), (T_RAHUL + 0.4, 0.4, 7), (T_CARD + 0.9, 0.4, 9)):
        if t0 <= t < t0 + d: sh = a * (1 - seg(t, t0, t0 + d))
    z = 1.0
    if T_FINE <= t < T_PAID: z += 0.14 * ease(seg(t, T_FINE, T_NOWALLET))
    if T_PROUD <= t < T_CARD: z += 0.1 * ease(seg(t, T_PROUD, T_CARD))
    if T_PAID <= t < T_RAHUL: z += 0.12 * ease(seg(t, T_PAID, T_RAHUL))
    c.save(); c.translate(HX + 60 + sh * math.sin(t * 97), 820 + sh * math.cos(t * 83)); c.scale(z, z); c.translate(-HX - 60, -820)
    restaurant(c, t)
    seated = [s for s in (k_, v_) if s and s["legs"] == "hidden"] + [s for s in (h_, r_) if s]   # hero + Rahul stay behind the table
    for s in seated: wk.put(c, s, t)
    if w_: wk.put(c, w_, t)
    table(c, t)
    for s in (k_, h_, r_, v_):
        if s and s not in seated: wk.put(c, s, t)
    if r_ and r_.get("card"):
        x, y = r_["hr"]; c.save(); c.translate(x + 10, y - 30); c.rotate(-0.2)
        rrect(c, -40, -26, 80, 52, 8); fill_stroke(c, hexc("#2F6FDB"), 4); c.set_source_rgba(*hexc("#FFD23F")); c.rectangle(-30, -12, 18, 14); c.fill()
        text(c, "HERO", 10, 18, 14, (1, 1, 1, 1)); c.restore()
    c.restore()
    if T_BILL <= t < T_BILL + 0.2: wk.flash(c, t, T_BILL, (1, 1, 1), 0.2, 0.6)
    if t < T_BILL:   # party lights
        c.set_source_rgba(1, 0.4, 0.8, 0.08 + 0.06 * math.sin(t * 10)); c.paint()
    bubble(c, t, 0.1, T_BILL, RX, 560, ["Best dinner ever!", "Order more!"], (0, 120), emo="party", size=28)
    bill_card(c, t)
    bubble(c, t, T_MOM, T_MOMRUN + 0.4, 220, 560, ["Oh! Mom is", "calling!"], (-90, 120), emo="phone", size=28)
    bubble(c, t, T_WASH, T_WASHRUN + 0.4, 520, 560, ["Washroom!", "Be right back!"], (110, 120), emo="run", size=28)
    bubble(c, t, T_WALLET, T_AGAIN, RX - 20, 560, ["Bro... I forgot", "my wallet."], (20, 120), emo="sweat_smile", size=28)
    bubble(c, t, T_AGAIN, T_FINE, HX, 560, ["AGAIN?! Every", "single time?!"], (0, 120), emo="angry", size=28, color=hexc("#FFE1E1"))
    bubble(c, t, T_FINE, T_NOWALLET, HX, 560, ["Fine...", "I'll pay."], (0, 120), emo="crying", size=30)
    wk.stamp(c, t, T_NOWALLET, T_PAID, "WALLET?!", "#D93A3A", 450, 60, -0.06, emo="scream")
    bubble(c, t, T_PAID, T_RAHUL, 470, 480, ["Sir, the bill is", "already paid."], (80, 120), emo="check", size=28)
    bubble(c, t, T_RAHUL, T_PROUD, 470, 470, ["I paid, bro!", "First time EVER!"], (0, 120), emo="muscle", size=28)
    wk.stamp(c, t, T_RAHUL + 0.4, T_PROUD, "RAHUL PAID?!", "#2FB463", 320, 56, 0.05, emo="exploding")
    confetti(c, t, T_RAHUL + 0.4, T_CARD)
    bubble(c, t, T_PROUD, T_CARD, 300, 480, ["Rahul... I'm so", "proud of you."], (60, 120), emo="holding_tears", size=28)
    wk.hearts_rain(c, t, T_PROUD + 0.3, T_CARD, "heart", 6)
    bubble(c, t, T_CARD, T_END, 470, 470, ["With YOUR card.", "You left it at my place!"], (0, 120), emo="sweat_smile", size=26)
    wk.stamp(c, t, T_CARD + 0.9, T_END, "WITH YOUR CARD", "#111111", 320, 52, -0.05, hexc("#FFD23F"), emo="skull")
    wk.emo_pop(c, t, T_PAID + 0.6, T_RAHUL, "think", 120, 640, 70)
    wk.emo_pop(c, t, T_PAID + 1.2, T_RAHUL, "exploding", 650, 640, 70)
    wk.series(c, "Friends #3", "#F28C28")
    wk.end_card(c, t, T_END, "Every friend group:", "“Who's paying?”", "#FFD23F", "money_fly", "Tag your Rahul")
    wk.caption(c, "POV: The bill arrives", "money_fly", 30)
    return surf

if __name__ == "__main__":
    wk.run(story, DUR, CO_SRC, "5 MINUTES EARLIER", "bp", "20261223-fr3-who-pays-the-bill.mp4", "audio_bill_pay.wav")
