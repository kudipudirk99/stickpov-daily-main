"""Love & breakup #3: "What do you want to eat?" "Anything!".  Mall food court date: hero asks, Priya: 'Anything! I don't
mind!' -> 'Pizza?' 'Too cheesy.' -> 'Biryani?' 'Too heavy.' -> 'Dosa? Burger? Noodles?' 'No. No. No.' (hunger meter
fills) -> 45 minutes later -> 'Then WHAT do you want?!' -> she tears up 'You're shouting at me...' -> sincere 'Sorry. You
choose. Anything you like.' -> she orders 'One large PIZZA, please!' -> 'PIZZA?! Seriously?!' -> 'What? I said anything!'
Voices: tts/lines_anything_eat_ipa.txt (ae1-ae14).  Audio: audio_anything_eat.py."""
import cairo, math
from render import (W, H, FLOOR, SIT_Y, STAND_Y, clamp, lerp, seg, ease, ease_out, back_out, hexc, mixc,
                    draw_emoji, rrect, fill_stroke, text, text_width, limb)
from render2 import bubble, banner
import wk

DUR = 22.7
CO_SRC = 16.8
T_ANY = 1.5
T_PIZZA, T_CHEESY = 2.9, 4.0
T_BIRY, T_HEAVY = 4.9, 5.8
T_LIST, T_NONO = 6.7, 8.2
T_LATER0, T_LATER1 = 9.4, 10.3
T_WHAT = 10.3
T_SHOUT = 11.3
T_SORRY = 12.6
T_WALK0, T_WALK1 = 15.0, 15.5
T_ORDER = 15.6
T_PIZZA2 = 16.8
T_ANYTHING = 17.9
T_END = 19.7
HX, GX = 250, 450
STALLS = [("PIZZA", "pizza", "#E04A3F", 120), ("BIRYANI", "curry", "#2FB463", 360), ("DOSA", "plate", "#F2A93B", 600)]
REJECT = {"PIZZA": T_CHEESY, "BIRYANI": T_HEAVY, "DOSA": T_NONO}

def hunger(t):
    return clamp(0.2 + 0.8 * seg(t, T_ANY, T_LATER1))

def court(c, t):
    sad = ease(seg(t, T_SHOUT, T_SHOUT + 0.3)) * (1 - ease(seg(t, T_SORRY + 0.6, T_SORRY + 1.4)))
    g = cairo.LinearGradient(0, 0, 0, FLOOR)
    g.add_color_stop_rgba(0, *mixc(hexc("#FFE3EC"), hexc("#7E8AA6"), sad)); g.add_color_stop_rgba(1, *mixc(hexc("#FFF4D6"), hexc("#A5AEC2"), sad))
    c.rectangle(0, 0, W, FLOOR); c.set_source(g); c.fill()
    # ceiling lights
    for i in range(5):
        x = 70 + i * 145
        c.set_source_rgba(1, 1, 0.85, 0.5 + 0.2 * math.sin(t * 3 + i)); c.arc(x, 250, 16, 0, 2 * math.pi); c.fill()
    for name, emo, col, x in STALLS:
        rrect(c, x - 110, 380, 220, 300, 10); fill_stroke(c, mixc(hexc(col), (1, 1, 1, 1), 0.65), 5)
        rrect(c, x - 120, 330, 240, 72, 12); fill_stroke(c, hexc(col), 5)
        text(c, name, x, 378, 34, (1, 1, 1, 1))
        draw_emoji(c, emo, x - 40, 440, 80)
        rrect(c, x - 110, 600, 220, 80, 6); fill_stroke(c, hexc("#8A5A3B"), 5)
        rj = REJECT.get(name)
        if rj and t >= rj and not (name == "PIZZA" and t >= T_ORDER):
            k = back_out(seg(t, rj, rj + 0.25))
            c.save(); c.translate(x, 500); c.scale(k, k); c.set_source_rgba(*hexc("#D93A3A")); c.set_line_width(16); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.move_to(-70, -70); c.line_to(70, 70); c.move_to(70, -70); c.line_to(-70, 70); c.stroke(); c.restore()
        if name == "PIZZA" and t >= T_ORDER:
            k = back_out(seg(t, T_ORDER, T_ORDER + 0.3))
            c.save(); c.translate(x, 500); c.scale(k, k); draw_emoji(c, "check", -50, -50, 100); c.restore()
    c.set_source_rgba(*mixc(hexc("#D9CFC2"), hexc("#8C8F99"), sad)); c.rectangle(0, FLOOR, W, H - FLOOR); c.fill()
    c.set_source_rgba(1, 1, 1, 0.35); c.set_line_width(3)
    for x in range(-60, W + 120, 100): c.move_to(x, FLOOR); c.line_to(x - 50, H); c.stroke()
    # food court tables in front
    for x in (40, 680):
        c.save(); c.translate(x, 1080); c.scale(1, 0.35); c.arc(0, 0, 70, 0, 2 * math.pi); c.restore(); fill_stroke(c, hexc("#FFFFFF"), 4)
        limb(c, [(x, 1100), (x, FLOOR - 2)], 8)

def hero_state(t):
    s = wk.person("hero", HX, STAND_Y, expr="joy", look=(14, 0))
    x, hy = HX, STAND_Y
    hu = hunger(t)
    if t < T_ANY:
        wk.walk(s, -150, HX, 0.0, 1.3, t); s["expr"] = "joy"
        s["hr"] = (s["x"] + 95, s["hy"] + 160)         # holding her hand
        return s
    s["hr"] = (x + 95, hy + 160)
    if t < T_PIZZA: s["expr"] = "joy"; s["look"] = (14, 0)
    elif t < T_LIST:
        s["expr"] = "grin" if (T_PIZZA <= t < T_CHEESY or T_BIRY <= t < T_HEAVY) else "worried"
        s["look"] = (-14, -6) if t < T_BIRY else (14, -8)
        if T_PIZZA <= t < T_CHEESY: s["hl"] = (x - 120, hy - 60)
        if T_BIRY <= t < T_HEAVY: s["hr"] = (x + 120, hy - 70)
    elif t < T_LATER0:
        s["expr"] = "worried"; s["sweat"] = 1; s["look"] = (14, 0); wk.arms(s, "point_r" if int(t * 3) % 2 else "point_l")
    elif t < T_WHAT:
        s["expr"] = "tired"; s["slump"] = 1; s["look"] = (0, 8); s["hy"] = hy + 20; wk.arms(s, "down")
    elif t < T_SHOUT:
        s["expr"] = "angry"; s["steam"] = 1; wk.arms(s, "shake", t); s["look"] = (14, 0)
    elif t < T_SORRY:
        s["expr"] = "worried"; s["look"] = (14, 0); wk.arms(s, "down")
    elif t < T_WALK0:
        s["expr"] = "content"; s["look"] = (14, 0); s["hy"] = hy + 30 * ease(seg(t, T_SORRY, T_SORRY + 0.3))
        s["hr"] = (x + 120, hy + 120); s["menu"] = True
    elif t < T_PIZZA2:
        wk.walk(s, HX, 470, T_WALK0, T_WALK1, t); s["expr"] = "content"; s["look"] = (-14, 0)
        if t >= T_WALK1: s["x"] = 470; wk.arms(s, "down")
    elif t < T_ANYTHING:
        s["x"] = x = 470
        s["expr"] = "shock"; s["twitch"] = 1; wk.arms(s, "head", t)
        k = ease(seg(t, T_PIZZA2 + 0.5, T_PIZZA2 + 0.8)); s["hy"] = lerp(hy, SIT_Y + 80, k); s["legs"] = "stand" if k < 0.5 else "hidden"
    else:
        s["x"] = x = 470
        s["expr"] = "frozen" if t < 18.9 else "joy"; s["hy"] = SIT_Y + 80; s["legs"] = "hidden"
        s["hr"] = (x + 70, s["hy"] + 40); s["slice"] = t >= 18.9
    if t < T_LATER1 and t >= T_ANY: s["hy"] += 6 * hu * math.sin(t * 20) * (1 if hu > 0.8 else 0)
    return s

def gf_state(t):
    s = wk.person("gf", GX, STAND_Y, expr="joy", look=(-14, 0), blush=0.0)
    x, hy = GX, STAND_Y
    if t < T_ANY:
        wk.walk(s, -150 + 200, GX, 0.0, 1.3, t); s["expr"] = "joy"; s["blush"] = 1
        s["hl"] = (s["x"] - 105, s["hy"] + 160); return s
    s["hl"] = (x - 105, hy + 160)
    if t < T_PIZZA: s["expr"] = "joy"; s["blush"] = 1; s["look"] = (-14, -4)
    elif t < T_LATER0:
        s["expr"] = "angry_closed" if (t >= T_CHEESY and int(t * 2) % 2) else "smirk"; s["look"] = (14 if t > T_CHEESY else -14, -4)
        if t >= T_NONO: wk.arms(s, "cross")
    elif t < T_WHAT: s["expr"] = "content"; s["look"] = (14, -6); wk.arms(s, "cross")
    elif t < T_SHOUT: s["expr"] = "shock"; s["look"] = (-14, 0)
    elif t < T_SORRY: s["expr"] = "cry"; s["tears"] = seg(t, T_SHOUT, T_SHOUT + 0.4); s["look"] = (-10, 8); wk.arms(s, "face")
    elif t < T_WALK0: s["expr"] = "sad" if t < 14.0 else "joy"; s["tears"] = 0.6 if t < 14.0 else 0; s["blush"] = 1 if t >= 14.0 else 0; s["look"] = (-14, 4)
    elif t < T_PIZZA2:
        wk.walk(s, GX, 140, T_WALK0, T_WALK1, t); s["expr"] = "joy"; s["look"] = (-14, -6)
        if t >= T_WALK1: s["x"] = 140; wk.arms(s, "wave_r", t)
    else:
        s["x"] = 140 if t < T_ANYTHING else lerp(140, 290, ease(seg(t, T_ANYTHING, T_ANYTHING + 0.4)))
        s["expr"] = "innocent" if t < T_ANYTHING else "joy"; s["blush"] = 1; s["look"] = (14, 0)
        wk.arms(s, "hold"); s["pizza"] = True
    return s

def hunger_meter(c, t):
    if not (T_ANY <= t < T_LATER1 + 0.6): return
    hu = hunger(t)
    a = seg(t, T_ANY, T_ANY + 0.3) * (1 - seg(t, T_LATER1 + 0.3, T_LATER1 + 0.6))
    x, y0, h = 662, 760, 300
    c.save(); c.push_group()
    rrect(c, x - 26, y0 - h - 10, 52, h + 20, 14); fill_stroke(c, hexc("#FFFFFF"), 4)
    col = mixc(hexc("#2FB463"), hexc("#D93A3A"), hu)
    if hu > 0.95 and int(t * 6) % 2: col = hexc("#FFD23F")
    rrect(c, x - 16, y0 - h * hu, 32, h * hu, 10); c.set_source_rgba(*col); c.fill()
    text(c, "HUNGER", x, y0 + 40, 18, hexc("#222222"))
    text(c, f"{int(hu * 100)}%", x, y0 - h - 22, 22, hexc("#D93A3A") if hu > 0.7 else hexc("#222222"))
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def props(c, s, t):
    if s.get("menu"):
        x, y = s["hr"]; c.save(); c.translate(x, y - 30); c.rotate(0.1)
        rrect(c, -40, -55, 80, 110, 6); fill_stroke(c, hexc("#FFF6D6"), 4); text(c, "MENU", 0, -20, 18, hexc("#E04A3F"))
        for j in range(3): c.set_source_rgba(0.6, 0.6, 0.6, 1); c.rectangle(-26, 0 + j * 16, 52, 5); c.fill()
        c.restore()
    if s.get("pizza"):
        x, y = s["hl"][0] / 2 + s["hr"][0] / 2, s["hl"][1]
        c.save(); c.translate(x, y - 20); c.scale(1, 0.4); c.arc(0, 0, 80, 0, 2 * math.pi); c.restore(); fill_stroke(c, hexc("#F2B544"), 5, hexc("#B5651D"))
        for i in range(6):
            a = i * math.pi / 3; c.set_source_rgba(*hexc("#D93A3A")); c.arc(x + 45 * math.cos(a), y - 20 + 16 * math.sin(a), 9, 0, 2 * math.pi); c.fill()
    if s.get("slice"):
        x, y = s["hr"]; c.save(); c.translate(x, y - 30); c.rotate(-0.4)
        c.move_to(0, 0); c.line_to(-30, -70); c.line_to(30, -70); c.close_path(); fill_stroke(c, hexc("#F2B544"), 4, hexc("#B5651D"))
        c.set_source_rgba(*hexc("#D93A3A")); c.arc(0, -45, 8, 0, 2 * math.pi); c.fill(); c.restore()

def story(t):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(surf); c.set_antialias(cairo.ANTIALIAS_BEST)
    h, g = hero_state(t), gf_state(t)
    sh = 0
    for t0, d, a in ((T_CHEESY, 0.2, 4), (T_HEAVY, 0.2, 4), (T_NONO, 0.4, 5), (T_WHAT, 0.4, 9), (T_PIZZA2, 0.5, 10)):
        if t0 <= t < t0 + d: sh = a * (1 - seg(t, t0, t0 + d))
    z = 1.0
    if T_SHOUT <= t < T_WALK0: z += 0.16 * ease(seg(t, T_SHOUT, T_SORRY + 1.5))
    c.save(); c.translate(W / 2 + sh * math.sin(t * 97), 820 + sh * math.cos(t * 83)); c.scale(z, z); c.translate(-W / 2, -820)
    court(c, t)
    for s in (g, h): wk.put(c, s, t); props(c, s, t)
    c.restore()
    if T_SHOUT <= t < T_SORRY:   # sad rain-cloud over her
        k = seg(t, T_SHOUT, T_SHOUT + 0.3)
        c.save(); c.translate(GX + 20, 470)
        for dx, r in ((-50, 45), (0, 60), (50, 45)): c.set_source_rgba(0.45, 0.5, 0.6, 0.9 * k); c.arc(dx, 0, r, 0, 2 * math.pi); c.fill()
        c.set_source_rgba(0.5, 0.7, 1, 0.8 * k); c.set_line_width(4)
        for i in range(7):
            ph = (t * 2.5 + i / 7) % 1; xx = -60 + i * 20
            c.move_to(xx, 40 + 120 * ph); c.line_to(xx - 4, 56 + 120 * ph); c.stroke()
        c.restore()
    if T_WHAT <= t < T_WHAT + 0.25: wk.flash(c, t, T_WHAT, (1, 0.15, 0.1), 0.25, 0.45)
    hunger_meter(c, t)
    wk.hearts_rain(c, t, 0.0, T_PIZZA, "heart", 6)
    bubble(c, t, 0.1, T_ANY, 300, 520, ["Babe, what do you", "want to eat?"], (-50, 120), emo="heart_eyes", size=28)
    bubble(c, t, T_ANY, T_PIZZA, 440, 520, ["Anything!", "I don't mind!"], (10, 120), emo="heart", size=30)
    bubble(c, t, T_PIZZA, T_CHEESY, 300, 800, ["How about pizza?"], (-50, 0.1), size=26)
    bubble(c, t, T_CHEESY, T_BIRY, 450, 800, ["Too cheesy."], (0, 0.1), emo="slight_smile", size=28)
    bubble(c, t, T_BIRY, T_HEAVY, 300, 800, ["Or biryani?"], (-50, 0.1), size=28)
    bubble(c, t, T_HEAVY, T_LIST, 450, 800, ["Too heavy."], (0, 0.1), emo="slight_smile", size=28)
    bubble(c, t, T_LIST, T_NONO, 300, 800, ["Dosa? Burger?", "Noodles?"], (-50, 0.1), emo="pray", size=28)
    bubble(c, t, T_NONO, T_LATER0, 450, 800, ["No. No. No."], (0, 0.1), emo="cross", size=30)
    for i, (t0, emo) in enumerate(((6.8, "plate"), (7.2, "yum"), (7.6, "curry"))):
        if t0 <= t < T_LATER0:
            k = back_out(seg(t, t0, t0 + 0.2)); draw_emoji(c, emo, 120 + i * 180 - 35 * k, 760 - 35 * k, 70 * k + 0.1)
            if t >= T_NONO + 0.3 * i:
                c.set_source_rgba(*hexc("#D93A3A")); c.set_line_width(10)
                xx = 120 + i * 180; c.move_to(xx - 40, 720); c.line_to(xx + 40, 800); c.move_to(xx + 40, 720); c.line_to(xx - 40, 800); c.stroke()
    banner(c, t, "45 MINUTES LATER", "hourglass", hexc("#3B6FD8"), T_LATER0, T_WHAT + 0.3)
    bubble(c, t, T_WHAT, T_SHOUT, 300, 520, ["Then WHAT do", "you want?!"], (-50, 120), emo="angry", size=30, color=hexc("#FFE1E1"))
    bubble(c, t, T_SHOUT + 0.1, T_SORRY, 470, 820, ["You're shouting", "at me..."], (0, 0.1), emo="crying", size=28)
    bubble(c, t, T_SORRY, T_WALK0, 300, 500, ["Sorry. You choose.", "Anything you like."], (-50, 130), emo="pray", size=28)
    wk.emo_pop(c, t, 14.0, T_WALK0, "heart", GX + 70, 560, 64)
    bubble(c, t, T_ORDER, T_PIZZA2, 300, 520, ["One large PIZZA,", "please!"], (-150, 120), emo="pizza", size=28)
    wk.stamp(c, t, T_PIZZA2, T_ANYTHING + 0.3, "PIZZA?!", "#E04A3F", 360, 80, -0.06, emo="skull")
    wk.burst(c, t, T_PIZZA2, HX, 760, "#FFD23F", 14, 120, 360, 0.5)
    bubble(c, t, 17.3, T_ANYTHING, 470, 600, ["PIZZA?!", "Seriously?!"], (0, 110), emo="scream", size=30)
    bubble(c, t, T_ANYTHING, T_END, 290, 520, ["What? I said", "ANYTHING!"], (0, 120), emo="heart", size=30)
    wk.hearts_rain(c, t, T_ANYTHING + 0.3, T_END, "pizza", 6)
    wk.series(c, "Love & breakup #3", "#FF4F8B")
    wk.end_card(c, t, T_END, "Every girlfriend:", "“Anything!” (not anything)", "#FF8FB1", "pizza", "Tag your partner")
    wk.caption(c, "POV: “What do you want to eat?”", "pizza", 28)
    return surf

if __name__ == "__main__":
    wk.run(story, DUR, CO_SRC, "45 MINUTES EARLIER", "ae", "20261221-love3-anything-to-eat.mp4", "audio_anything_eat.wav")
