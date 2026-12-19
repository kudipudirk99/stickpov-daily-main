"""Family: "Relatives ask your salary" (wedding).  Free wedding biryani -> uncle: 'So beta, how much salary?' -> 'it's...
good, uncle' -> aunty: 'Sharma ji's son earns 50 lakhs!' -> 'Fine! I earn ONE CRORE!' -> uncle: 'lend me 50,000!', aunty:
'pay my son's college fees!', more relatives queue with chits -> 'Truth! I'm still an INTERN!' -> everyone vanishes ->
alone with the whole biryani pot: 'Finally... peace. And biryani.'
Voices: tts/lines_relatives_salary_ipa.txt (rs1-rs9).  Audio: audio_relatives_salary.py."""
import cairo, math
from render import (W, H, FLOOR, SIT_Y, STAND_Y, clamp, lerp, seg, ease, ease_out, back_out, hexc, mixc,
                    draw_emoji, rrect, fill_stroke, text, text_width, limb)
from render2 import bubble, banner
import wk

DUR = 23.3
CO_SRC = 14.2
T_UNCLE0, T_SAL = 2.3, 2.8
T_GOOD = 5.3
T_AUNTY0, T_SHARMA = 7.0, 7.4
T_CRORE = 9.3
T_FREEZE = 10.7
T_LEND = 11.0
T_FEES = 13.6
T_QUEUE = 13.8
T_INTERN = 15.1
T_VANISH = 17.4
T_PEACE = 18.1
T_END = 20.3
HX, UX, AX = 360, 130, 600

def hall(c, t):
    g = cairo.LinearGradient(0, 0, 0, FLOOR)
    g.add_color_stop_rgba(0, *hexc("#7A1F3D")); g.add_color_stop_rgba(1, *hexc("#B8325A"))
    c.rectangle(0, 0, W, FLOOR); c.set_source(g); c.fill()
    # drapes
    for i in range(7):
        x = i * 120 - 20
        c.set_source_rgba(*hexc("#F2C14E", 0.35)); c.move_to(x, 0); c.curve_to(x + 30, 300, x + 90, 300, x + 120, 0); c.fill()
    # marigold garlands
    for row, y0 in enumerate((240, 560)):
        for i in range(4):
            x0 = i * 180 + (0 if row == 0 else 90) - 30
            for j in range(13):
                k = j / 12; x = x0 + 180 * k; y = y0 + 70 * math.sin(math.pi * k)
                c.set_source_rgba(*hexc("#FF9F1C" if j % 2 else "#FFD23F")); c.arc(x, y, 11, 0, 2 * math.pi); c.fill()
    # fairy lights twinkle
    for i in range(24):
        x = (i * 31) % W; y = 120 + 18 * math.sin(i * 0.9)
        a = 0.5 + 0.5 * math.sin(t * 5 + i)
        c.set_source_rgba(1, 0.95, 0.6, 0.4 + 0.6 * a); c.arc(x, y, 5, 0, 2 * math.pi); c.fill()
    c.set_source_rgba(*hexc("#E8D3B0")); c.rectangle(0, FLOOR, W, H - FLOOR); c.fill()
    c.set_source_rgba(*hexc("#D4B98F")); c.set_line_width(3)
    for x in range(-60, W + 120, 100): c.move_to(x, FLOOR); c.line_to(x - 50, H); c.stroke()
    # buffet table at the back
    rrect(c, 380, 880, 330, 120, 8); fill_stroke(c, hexc("#FFFFFF"), 5)
    c.set_source_rgba(*hexc("#F2C14E")); c.rectangle(380, 880, 330, 18); c.fill()
    if t < T_PEACE - 0.6: pot(c, 560, 870, 1.0)

def pot(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.save(); c.scale(1, 0.55); c.arc(0, -10, 78, 0, 2 * math.pi); c.restore(); fill_stroke(c, hexc("#B86B2E"), 5)
    c.move_to(-80, -6); c.curve_to(-90, 70, 90, 70, 80, -6); c.close_path(); fill_stroke(c, hexc("#C97A38"), 5)
    c.save(); c.translate(0, -12); c.scale(1, 0.4); c.arc(0, 0, 64, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(*hexc("#F2B544")); c.fill()
    for i in range(9):
        c.set_source_rgba(*hexc("#FFFFFF" if i % 3 else "#E04A3F")); c.arc(-44 + i * 11, -14 + 5 * math.sin(i * 2), 4, 0, 2 * math.pi); c.fill()
    for i in range(3):   # steam
        c.set_source_rgba(1, 1, 1, 0.6); c.set_line_width(5)
        c.move_to(-30 + 30 * i, -40); c.curve_to(-40 + 30 * i, -70, -20 + 30 * i, -90, -30 + 30 * i, -120); c.stroke()
    c.restore()

def plate(c, x, y, heap=1.0):
    c.save(); c.translate(x, y); c.scale(1, 0.35); c.arc(0, 0, 52, 0, 2 * math.pi); c.restore(); fill_stroke(c, hexc("#E6E6E6"), 4)
    c.save(); c.translate(x, y - 10 * heap); c.scale(1, 0.7); c.arc(0, 0, 36 * heap, math.pi, 2 * math.pi); c.restore()
    c.set_source_rgba(*hexc("#F2B544")); c.fill()

def hero_state(t):
    s = wk.person("hero", HX, STAND_Y, expr="joy", look=(0, 0))
    x, hy = HX, STAND_Y
    s["hl"] = (x - 70, hy + 140); s["plate"] = True
    if t < T_UNCLE0:
        s["expr"] = "joy"; s["hy"] = hy - 12 * abs(math.sin(t * 8)); s["hr"] = (x + 30, hy + 60 + 30 * abs(math.sin(t * 8)))   # eating
    elif t < T_GOOD:
        s["expr"] = "frozen" if t > T_SAL + 0.2 else "chew"; s["look"] = (-14, 0); s["hr"] = (x + 30, hy + 60)
    elif t < T_SHARMA:
        s["expr"] = "worried"; s["sweat"] = 1; s["look"] = (-14, 0); s["x"] = x + 3 * math.sin(t * 30)
    elif t < T_CRORE:
        s["expr"] = "angry_closed"; s["steam"] = seg(t, T_SHARMA + 0.8, T_CRORE); s["look"] = (14, 0)
    elif t < T_FREEZE:
        s["expr"] = "angry"; s["steam"] = 1; s["plate"] = False; wk.arms(s, "up", t)
    elif t < T_LEND:
        s["expr"] = "smirk"; s["plate"] = False; wk.arms(s, "hips")
    elif t < T_INTERN:
        s["expr"] = "shock" if t < 12.0 else "worried"; s["sweat"] = 1; s["plate"] = False; s["twitch"] = 1 if t > T_FEES else 0
        wk.arms(s, "head", t)
    elif t < T_VANISH:
        s["expr"] = "angry_closed" if False else "shock"; s["plate"] = False; wk.arms(s, "shake", t); s["sweat"] = 1
    elif t < T_PEACE:
        s["expr"] = "innocent"; s["plate"] = False; s["look"] = (-14 if int(t * 4) % 2 else 14, 0)
    else:
        s["expr"] = "joy"; s["plate"] = False; s["pot"] = True
        s["hl"], s["hr"] = (x - 70, hy + 190), (x + 70, hy + 190)
        s["hy"] = hy + 4 * math.sin(t * 6)
    return s

def vanish_k(t): return ease(seg(t, T_VANISH, T_VANISH + 0.35))

def uncle_state(t):
    if t < T_UNCLE0 or t >= T_VANISH + 0.2: return None
    s = wk.person("uncle", -150, STAND_Y, expr="content", look=(14, 0))
    wk.walk(s, -150, UX, T_UNCLE0, T_SAL, t)
    if t < T_SAL: return s
    s["x"] = UX
    if t < T_SHARMA:
        s["expr"] = "smirk" if int(t * 3) % 2 else "grin"; wk.arms(s, "hips"); s["hy"] = STAND_Y + 6 * math.sin(t * 8)
        if T_SAL + 1.2 <= t < T_GOOD: s["x"] = UX + 40 * ease(seg(t, T_SAL + 1.2, T_SAL + 1.6)); wk.arms(s, "point_r")
    elif t < T_CRORE: s["expr"] = "content"; wk.arms(s, "cross")
    elif t < T_LEND: s["expr"] = "shock"; s["twitch"] = 1; wk.arms(s, "face")
    elif t < T_INTERN: s["expr"] = "grin"; wk.arms(s, "beg"); s["x"] = UX + 60 * ease(seg(t, T_LEND, T_LEND + 0.3))
    else: s["expr"] = "shock"; s["x"] = UX + 60; wk.arms(s, "face")
    return s

def aunty_state(t):
    if t < T_AUNTY0 or t >= T_VANISH + 0.2: return None
    s = wk.person("aunty", 860, STAND_Y, expr="smirk", look=(-14, 0))
    wk.walk(s, 860, AX, T_AUNTY0, T_SHARMA, t, speed=16)
    if t < T_SHARMA: return s
    s["x"] = AX
    if t < T_CRORE: s["expr"] = "angry_smirk"; wk.arms(s, "point_l")
    elif t < T_LEND: s["expr"] = "shock"; wk.arms(s, "face")
    elif t < T_INTERN: s["expr"] = "grin"; wk.arms(s, "beg"); s["x"] = AX - 50 * ease(seg(t, T_FEES, T_FEES + 0.3))
    else: s["expr"] = "shock"; s["x"] = AX - 50; wk.arms(s, "face")
    return s

def extras_state(t):
    if t < T_QUEUE or t >= T_VANISH + 0.2: return []
    a = wk.person("aunty2", 900, STAND_Y, expr="grin", look=(-14, 0), scale=0.85)
    wk.walk(a, 900, 500, T_QUEUE, T_QUEUE + 0.5, t, speed=16)
    d = wk.person("dad", -150, STAND_Y, expr="grin", look=(14, 0), scale=0.85)
    wk.walk(d, -150, 230, T_QUEUE + 0.2, T_QUEUE + 0.7, t, speed=16)
    for s in (a, d):
        if t >= T_QUEUE + 0.7: wk.arms(s, "beg")
        if t >= T_INTERN + 0.6: s["expr"] = "shock"
    return [a, d]

def puffs(c, t, xs):
    if not (T_VANISH <= t < T_VANISH + 0.7): return
    k = seg(t, T_VANISH, T_VANISH + 0.7)
    for x in xs:
        for i in range(6):
            a = i * math.pi / 3
            c.set_source_rgba(0.95, 0.92, 0.85, 0.9 * (1 - k))
            c.arc(x + math.cos(a) * 60 * k, 860 + math.sin(a) * 60 * k, 40 + 50 * k, 0, 2 * math.pi); c.fill()

def sharma_card(c, t):
    if not (T_SHARMA + 0.2 <= t < T_CRORE): return
    k = back_out(seg(t, T_SHARMA + 0.2, T_SHARMA + 0.5)) * (1 - seg(t, T_CRORE - 0.12, T_CRORE))
    c.save(); c.translate(W / 2, 430); c.scale(k, k); c.rotate(-0.03)
    g = cairo.RadialGradient(0, 0, 20, 0, 0, 260)
    g.add_color_stop_rgba(0, 1, 0.95, 0.5, 0.9); g.add_color_stop_rgba(1, 1, 0.9, 0.3, 0)
    c.set_source(g); c.arc(0, 0, 260, 0, 2 * math.pi); c.fill()
    rrect(c, -230, -110, 460, 220, 20); fill_stroke(c, hexc("#FFF6D6"), 6)
    text(c, "SHARMA JI'S SON", 0, -50, 36, hexc("#7A1F3D"))
    text(c, "50 LAKHS", 0, 30, 64, hexc("#2FB463"))
    for i in range(4): draw_emoji(c, "sparkle", -220 + i * 140, -150 + 20 * math.sin(t * 6 + i), 40)
    c.restore()

def chits(c, t):
    items = [(T_LEND + 0.6, UX + 40, 530, "LOAN: 50K", "#FFD23F"), (T_FEES + 0.2, AX - 40, 530, "COLLEGE FEES", "#FF8FB1"),
             (T_QUEUE + 0.7, 590, 600, "NEW CAR?", "#8FE3FF"), (T_QUEUE + 0.9, 120, 600, "GOLD CHAIN?", "#B8F28F")]
    for t0, x, y, label, col in items:
        if not (t0 <= t < T_VANISH): continue
        k = back_out(seg(t, t0, t0 + 0.25))
        wk.label_tag(c, x, y + 6 * math.sin(t * 7 + x), label, col, 24 * k + 0.01, rot=0.06 * math.sin(t * 4 + x))

def story(t):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(surf); c.set_antialias(cairo.ANTIALIAS_BEST)
    h, un, au, ex = hero_state(t), uncle_state(t), aunty_state(t), extras_state(t)
    sh = 0
    for t0, d, a in ((T_SAL, 0.3, 6), (T_CRORE, 0.5, 10), (T_INTERN, 0.5, 9), (T_VANISH, 0.3, 6)):
        if t0 <= t < t0 + d: sh = a * (1 - seg(t, t0, t0 + d))
    z = 1.0
    if T_SAL <= t < T_GOOD: z += 0.08 * ease(seg(t, T_SAL, T_SAL + 0.3)) + 0.06 * seg(t, T_SAL + 0.3, T_GOOD)
    if T_GOOD <= t < T_SHARMA: z += 0.14 + 0.06 * seg(t, T_GOOD, T_SHARMA)
    if T_PEACE <= t: z += 0.12 * ease(seg(t, T_PEACE, T_PEACE + 1.5))
    c.save(); c.translate(HX + sh * math.sin(t * 97), 800 + sh * math.cos(t * 83)); c.scale(z, z); c.translate(-HX, -800)
    hall(c, t)
    for s in ex: wk.put(c, s, t)
    for s in (un, au): wk.put(c, s, t)
    wk.put(c, h, t)
    if h.get("plate"): plate(c, h["hl"][0], h["hl"][1] - 10)
    if h.get("pot"): pot(c, h["x"], h["hy"] + 200, 0.9)
    puffs(c, t, [UX + 60, AX - 50, 500, 230])
    c.restore()
    if T_CRORE <= t < T_FREEZE: wk.flash(c, t, T_CRORE, (1, 0.85, 0.2), 0.3, 0.5)
    bubble(c, t, 0.1, T_UNCLE0, HX + 30, 520, ["Free wedding biryani!", "Best day EVER!"], (-10, 110), emo="yum", size=28)
    bubble(c, t, T_SAL, T_GOOD, 230, 460, ["So beta...", "how much SALARY?"], (-60, 130), emo="money", size=28)
    bubble(c, t, T_GOOD, T_SHARMA, HX + 20, 520, ["Uh... it's...", "good, uncle."], (-10, 110), emo="sweat_smile", size=28)
    sharma_card(c, t)
    wk.emo_pop(c, t, T_SAL + 0.6, T_GOOD, "think", 610, 700, 64)
    wk.emo_pop(c, t, T_SAL + 1.3, T_GOOD, "money_fly", 80, 1000, 64)
    if T_SAL + 0.4 <= t < T_GOOD:
        for i in range(3):   # sweat drops flying off the hero
            ph = (t * 1.8 + i / 3) % 1
            draw_emoji(c, "sweat_smile" if False else "sparkle", HX + 60 + 50 * ph, 560 - 30 * math.sin(math.pi * ph) + i * 10, 26) if False else None
            c.set_source_rgba(0.35, 0.7, 1, 1 - ph); c.arc(HX + 70 + 60 * ph, 600 + 80 * ph * ph - 20 * i, 9, 0, 2 * math.pi); c.fill()
    bubble(c, t, T_SHARMA, T_SHARMA + 0.3, 500, 460, ["..."], (60, 110), size=28)
    wk.stamp(c, t, T_CRORE, T_FREEZE + 0.3, "I EARN 1 CRORE!", "#D4A017", 420, 52, -0.05, (1, 1, 1, 1), emo="money_fly")
    wk.burst(c, t, T_CRORE, HX, 600, "#FFD23F", 14, 120, 360, 0.5)
    bubble(c, t, T_LEND, T_FEES, 250, 430, ["1 CRORE?! Beta,", "lend me 50,000!"], (-40, 130), emo="pray", size=28)
    bubble(c, t, T_FEES, T_INTERN, 470, 430, ["Pay my son's", "college fees!"], (90, 130), emo="pray", size=28)
    chits(c, t)
    wk.stamp(c, t, T_INTERN + 0.9, T_VANISH + 0.4, "I'M AN INTERN", "#D93A3A", 420, 56, 0.05, emo="crying")
    bubble(c, t, T_INTERN, T_INTERN + 0.9, HX, 520, ["Okay okay!", "TRUTH!"], (0, 110), emo="scream", size=32)
    if T_VANISH + 0.4 <= t < T_PEACE:
        for i in range(3):   # crickets
            ph = (t * 2 + i / 3) % 1
            text(c, "cri", 120 + 220 * i, 700 - 40 * ph, 26, (1, 1, 1, 1 - ph))
    bubble(c, t, T_PEACE, T_END, HX, 520, ["Finally... peace.", "And biryani."], (0, 110), emo="heart_eyes", size=30)
    wk.hearts_rain(c, t, T_PEACE + 0.3, T_END, "sparkle", 6)
    banner(c, t, "EMPTY HALL", "zzz", hexc("#3B6FD8"), T_VANISH + 0.3, T_PEACE + 0.3)
    wk.series(c, "Family #3", "#E0407B")
    wk.end_card(c, t, T_END, "Relatives at every wedding:", "“How much salary?”", "#FFD23F", "money_fly", "Tag that uncle")
    wk.caption(c, "POV: Relatives ask your salary", "money", 30)
    return surf

if __name__ == "__main__":
    wk.run(story, DUR, CO_SRC, "10 MINUTES EARLIER", "rs", "20261220-fam3-relatives-salary.mp4", "audio_relatives_salary.wav")
