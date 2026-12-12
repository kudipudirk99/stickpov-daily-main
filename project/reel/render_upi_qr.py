"""Smart-life tech #2: "Scan this QR to get paid".  Hero sold his old cycle online -> 'army officer' buyer: 'Scan my QR code
to receive the money!' -> 'Free money! Scanning!' -> phone says PAYING Rs 5,000, enter UPI PIN -> 'Wait... paying? But I'm
receiving!' -> 'Sir, fast fast! Enter PIN to receive!' (countdown) -> types the PIN... -> Amma's chappal knocks the phone away:
'STOP!' -> 'To receive money, no scan, no PIN! PIN means money goes OUT!' -> 'Amma... you saved five thousand!' (blocked +
reported) -> twist: Rahul calls crying: 'Bro... I sold my bike to an army officer. I scanned his QR!' -> Amma: 'Rahul! Call 1930, now!'
Facts (NPCI UPI Safety Shield): UPI PIN is entered ONLY to deduct money, it is NOT required to receive money; scan a QR ONLY to make a
payment, not to receive. Fraud helpline 1930 / cybercrime.gov.in.
Voices: tts/lines_upi_qr_ipa.txt (uq1-uq10).  Audio: audio_upi_qr.py."""
import cairo, math, random
from render import (W, H, FLOOR, SIT_Y, STAND_Y, clamp, lerp, seg, ease, ease_out, back_out, hexc, mixc,
                    draw_emoji, rrect, fill_stroke, text, text_width, limb)
from render2 import bubble, banner
import wk

DUR = 32.4
CO_SRC = 14.5
T_CHAT = 3.3
MSGS = [(3.5, None, "Sir, I am ARMY OFFICER", "l", "muscle"), (4.7, None, "Will pay Rs 5000 advance", "l", "money"),
        (5.8, None, "Scan my QR to RECEIVE", "l", "point")]
T_QR = 6.4
T_FREE = 7.7
T_SCAN0, T_BEEP, T_PAY = 8.6, 9.35, 9.7
T_RUSH = 11.7
T_TYPE = 14.2
DIGITS = (14.3, 14.7, 15.1)
T_THROW = 15.15
T_STOP = 15.6
T_RULE = 16.6
T_SAVED = 20.3
T_RING = 22.4
T_OOPS = 25.4
T_CALL1930 = 27.3
T_END = 29.6
HX, AMX, DOOR_X = 330, 600, 560

# ---------------- set ----------------
def room(c, t):
    c.set_source_rgba(*hexc("#CDEBF5")); c.rectangle(0, 0, W, FLOOR); c.fill()
    c.set_source_rgba(*hexc("#BFE2EF"))
    for x in range(0, W, 80): c.rectangle(x, 0, 34, FLOOR); c.fill()
    c.set_source_rgba(*hexc("#C98B52")); c.rectangle(0, FLOOR, W, H - FLOOR); c.fill()
    c.set_source_rgba(*hexc("#B37A45")); c.set_line_width(3)
    for x in range(-200, W + 200, 120): c.move_to(x, FLOOR); c.line_to(x - 140, H); c.stroke()
    c.set_source_rgba(0, 0, 0, 1); c.set_line_width(5); c.move_to(0, FLOOR); c.line_to(W, FLOOR); c.stroke()
    # window (left)
    wx, wy, ww, wh = 40, 330, 190, 220
    c.save(); c.rectangle(wx, wy, ww, wh); c.clip()
    g = cairo.LinearGradient(0, wy, 0, wy + wh); g.add_color_stop_rgba(0, *hexc("#7EC8F2")); g.add_color_stop_rgba(1, *hexc("#D9F2FF"))
    c.set_source(g); c.paint()
    c.set_source_rgba(1, 1, 1, 0.9)
    for i, (cx, cy) in enumerate(((80, 390), (170, 430))):
        x = wx + (cx - wx + t * 12 * (i + 1)) % (ww + 80) - 40
        for dx, r in ((-18, 16), (0, 22), (20, 15)): c.arc(x + dx, cy, r, 0, 2 * math.pi); c.fill()
    c.restore()
    c.set_source_rgba(*hexc("#FFFFFF")); c.set_line_width(12); c.rectangle(wx, wy, ww, wh); c.stroke()
    c.set_line_width(7); c.move_to(wx + ww / 2, wy); c.line_to(wx + ww / 2, wy + wh); c.stroke()
    # wall clock
    c.arc(380, 300, 40, 0, 2 * math.pi); fill_stroke(c, hexc("#FFFFFF"), 5)
    for a, L in ((t * 0.6, 26), (t * 0.05, 18)):
        c.set_source_rgba(0, 0, 0, 1); c.set_line_width(4); c.move_to(380, 300); c.line_to(380 + L * math.sin(a), 300 - L * math.cos(a)); c.stroke()
    # door (right): bursts open for Amma
    dx0, dy0, dw, dh = DOOR_X, 560, 150, FLOOR - 560
    c.set_source_rgba(*hexc("#6B4A2E")); c.rectangle(dx0 - 12, dy0 - 12, dw + 24, dh + 12); c.fill()
    c.set_source_rgba(*hexc("#FFF3C4")); c.rectangle(dx0, dy0, dw, dh); c.fill()
    op = ease(seg(t, T_THROW - 0.35, T_THROW - 0.2))
    ww2 = dw * (1 - 0.8 * op)
    rrect(c, dx0 + dw - ww2, dy0, ww2, dh, 4); fill_stroke(c, hexc("#A9743F"), 5)
    c.arc(dx0 + dw - ww2 + 20, dy0 + dh / 2, 8, 0, 2 * math.pi); c.set_source_rgba(*hexc("#F2C14E")); c.fill()

def cycle(c, t):
    x0, y0 = 120, FLOOR - 58
    c.set_source_rgba(0, 0, 0, 1); c.set_line_width(7)
    for wx in (x0 - 70, x0 + 70):
        c.arc(wx, y0, 52, 0, 2 * math.pi); c.stroke()
        c.set_line_width(2)
        for i in range(6):
            a = i * math.pi / 3 + t * 0.3
            c.move_to(wx, y0); c.line_to(wx + 50 * math.cos(a), y0 + 50 * math.sin(a)); c.stroke()
        c.set_line_width(7)
    c.set_source_rgba(*hexc("#D62828")); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(x0 - 70, y0); c.line_to(x0 - 10, y0 - 70); c.line_to(x0 + 50, y0 - 70); c.line_to(x0 + 70, y0); c.stroke()
    c.move_to(x0 - 10, y0 - 70); c.line_to(x0, y0); c.line_to(x0 - 70, y0); c.stroke()
    c.move_to(x0 + 50, y0 - 70); c.line_to(x0 + 40, y0 - 110); c.stroke()
    c.set_source_rgba(0, 0, 0, 1); c.set_line_width(8); c.move_to(x0 + 25, y0 - 115); c.line_to(x0 + 60, y0 - 112); c.stroke()
    rrect(c, x0 - 34, y0 - 92, 46, 14, 6); c.fill()
    # price / SOLD tag
    if t >= 1.4:
        k = back_out(seg(t, 1.4, 1.65))
        c.save(); c.translate(x0 + 50, y0 - 190); c.scale(k, k); c.rotate(-0.12 + 0.04 * math.sin(t * 5))
        wk.label_tag(c, 0, 0, "SOLD! Rs 5000", "#2FB463", 28, (1, 1, 1, 1))
        c.restore()

# ---------------- props ----------------
_rng = random.Random(7)
QR = [[_rng.random() < 0.5 for _ in range(21)] for _ in range(21)]

def qr(c, cx, cy, size):
    m = size / 21
    rrect(c, cx - size / 2 - 12, cy - size / 2 - 12, size + 24, size + 24, 8); fill_stroke(c, (1, 1, 1, 1), 4)
    c.set_source_rgba(0, 0, 0, 1)
    for r in range(21):
        for q in range(21):
            fin = any(r0 <= r < r0 + 7 and q0 <= q < q0 + 7 for r0, q0 in ((0, 0), (0, 14), (14, 0)))
            if fin:
                rr, qq = (r % 7 if r < 7 else r - 14), (q % 7 if q < 7 else q - 14)
                on = rr in (0, 6) or qq in (0, 6) or (2 <= rr <= 4 and 2 <= qq <= 4)
            else:
                on = QR[r][q]
            if on: c.rectangle(cx - size / 2 + q * m, cy - size / 2 + r * m, m + 0.5, m + 0.5)
    c.fill()

def qr_pop(c, t):
    if not (T_QR <= t < T_FREE): return
    k = back_out(seg(t, T_QR, T_QR + 0.3)) * (1 - seg(t, T_FREE - 0.15, T_FREE))
    c.save(); c.translate(545, 760); c.scale(k, k); c.rotate(0.06 * math.sin(t * 4))
    qr(c, 0, 0, 170)
    wk.label_tag(c, 0, 128, "SCAN TO RECEIVE Rs 5000", "#FFD23F", 22)
    c.restore()

def chappal(c, x, y, rot):
    c.save(); c.translate(x, y); c.rotate(rot)
    c.save(); c.scale(1, 0.45); c.arc(0, 0, 46, 0, 2 * math.pi); c.restore()
    fill_stroke(c, hexc("#8B5A2B"), 5)
    c.set_source_rgba(*hexc("#2F6FDB")); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(-14, -14); c.line_to(6, 4); c.line_to(-14, 16); c.stroke()
    c.restore()

def phone_card(c, t, t0, t1, cy=420, w=430, h=420, dark=False, fly=None):
    """phone screen card; returns False when hidden.  fly = t0 of a knocked-away animation"""
    if not (t0 <= t < t1): return False
    k = back_out(seg(t, t0, t0 + 0.25))
    if fly is None: k *= 1 - seg(t, t1 - 0.12, t1)
    c.save(); c.translate(W / 2, cy)
    if fly is not None and t >= fly:
        f = seg(t, fly, fly + 0.6)
        c.translate(-500 * ease_out(f), -260 * ease_out(f) + 600 * f * f); c.rotate(-5 * f)
    c.scale(k, k)
    rrect(c, -w / 2, -h / 2, w, h, 34); fill_stroke(c, hexc("#15161B"), 6)
    rrect(c, -w / 2 + 12, -h / 2 + 12, w - 24, h - 24, 24); c.set_source_rgba(*hexc("#101522" if dark else "#FFFFFF")); c.fill()
    return True

def scanner(c, t):
    if not phone_card(c, t, T_SCAN0, T_PAY, dark=True): return
    text(c, "Scan any QR code", 0, -165, 22, (1, 1, 1, 0.9))
    qr(c, 0, 10, 190)
    for sx, sy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):    # viewfinder corners
        c.set_source_rgba(*hexc("#30C46B")); c.set_line_width(8)
        c.move_to(sx * 130, sy * 130 + 10 - sy * 40); c.line_to(sx * 130, sy * 130 + 10); c.line_to(sx * 130 - sx * 40, sy * 130 + 10); c.stroke()
    if t < T_BEEP:
        y = 10 + 110 * math.sin((t - T_SCAN0) * 7)
        c.set_source_rgba(1, 0.2, 0.2, 0.9); c.rectangle(-120, y - 2, 240, 5); c.fill()
    else:
        c.set_source_rgba(0.2, 0.9, 0.4, 0.35 * (1 - seg(t, T_BEEP, T_PAY))); c.rectangle(-190, -190, 380, 390); c.fill()
        wk.label_tag(c, 0, 10, "BEEP!", "#30C46B", 40, (1, 1, 1, 1), -0.08)
    c.restore()

def pay_screen(c, t):
    if not phone_card(c, t, T_PAY, T_STOP + 0.6, cy=420, w=460, h=440, fly=T_STOP): return
    text(c, "PAYING", 0, -160, 26, hexc("#777777"))
    c.new_path(); c.arc(-150, -105, 26, 0, 2 * math.pi); fill_stroke(c, hexc("#3E9B4F"), 3); draw_emoji(c, "muscle", -168, -123, 36)
    text(c, "Army Officer", -110, -95, 28, hexc("#222222"), anchor="l")
    pulse = 1 + (0.06 * math.sin(t * 12) if t >= T_PAY + 0.4 else 0)
    c.save(); c.translate(0, -30); c.scale(pulse, pulse); text(c, "- Rs 5,000", 0, 0, 56, hexc("#D93A3A")); c.restore()
    text(c, "Enter UPI PIN", 0, 30, 24, hexc("#333333"))
    n = sum(1 for d in DIGITS if t >= d)
    for i in range(4):
        x = -105 + i * 70
        rrect(c, x - 26, 48, 52, 52, 10); fill_stroke(c, hexc("#F3F3F3"), 3, hexc("#999999"))
        if i < n:
            kk = back_out(seg(t, DIGITS[i], DIGITS[i] + 0.15))
            c.new_path(); c.arc(x, 74, 11 * kk, 0, 2 * math.pi); c.set_source_rgba(0, 0, 0, 1); c.fill()
    for r in range(3):          # mini keypad
        for q in range(3):
            kx, ky = -100 + q * 100, 128 + r * 28
            hit = any(d <= t < d + 0.15 for d in DIGITS) and (r * 3 + q) == int(t * 7) % 9
            rrect(c, kx - 40, ky - 11, 80, 22, 6); c.set_source_rgba(*hexc("#2F6FDB" if hit else "#E6E9EF")); c.fill()
            text(c, str(r * 3 + q + 1), kx, ky + 7, 16, (1, 1, 1, 1) if hit else hexc("#333333"))
    if T_RUSH <= t < T_STOP:    # fake countdown
        left = max(0, 10 - int((t - T_RUSH) * 2.4))
        c.save(); c.translate(0, -205); c.scale(1 + 0.05 * math.sin(t * 16), 1)
        wk.label_tag(c, 0, 0, f"OFFER ENDS 00:{left:02d}", "#D93A3A", 24, (1, 1, 1, 1))
        c.restore()
    c.restore()
    return True

def sub(c, t, t0, t1, who, line, col="#20222A"):
    """bottom subtitle pill for lines spoken while a phone card covers the bubble area"""
    if not (t0 <= t < t1): return
    k = back_out(seg(t, t0, t0 + 0.2)) * (1 - seg(t, t1 - 0.12, t1))
    if k < 0.02: return
    size = 28
    tw = text_width(c, line, size)
    s = size if tw < 620 else size * 600 / tw
    c.save(); c.translate(W / 2, 1180); c.scale(k, k)
    w = text_width(c, line, s) + 50
    rrect(c, -w / 2, -40, w, 80, 18); fill_stroke(c, (1, 1, 1, 0.96), 4)
    wk.label_tag(c, -w / 2 + 70, -44, who, col, 18, (1, 1, 1, 1), -0.04)
    text(c, line, 0, 16, s, hexc("#111111"))
    c.restore()

def tip_card(c, t):
    if not (T_CALL1930 + 0.2 <= t < T_END): return
    k = back_out(seg(t, T_CALL1930 + 0.2, T_CALL1930 + 0.5))
    c.save(); c.translate(W / 2, 410); c.scale(k, k); c.rotate(-0.015)
    rrect(c, -330, -150, 660, 300, 20); fill_stroke(c, hexc("#FFFFFF"), 6)
    c.save(); rrect(c, -330, -150, 660, 300, 20); c.clip()
    c.set_source_rgba(*hexc("#2FB463")); c.rectangle(-340, -160, 680, 70); c.fill(); c.restore()
    rrect(c, -330, -150, 660, 300, 20); c.set_source_rgba(0, 0, 0, 1); c.set_line_width(6); c.stroke()
    text(c, "SAVE THIS TIP", -20, -107, 32, (1, 1, 1, 1)); draw_emoji(c, "lock", 130, -142, 44)
    text(c, "To RECEIVE money:", 0, -40, 32, hexc("#222222"))
    text(c, "NO QR scan. NO UPI PIN.", 0, 4, 34, hexc("#D93A3A"))
    text(c, "PIN = money goes OUT", 0, 48, 26, hexc("#333333"))
    text(c, "Fraud? Call 1930 / cybercrime.gov.in", 0, 106, 24, hexc("#2F6FDB"))
    c.restore()

# ---------------- characters ----------------
def hero_state(t):
    s = wk.person("hero", HX, STAND_Y, expr="joy", look=(0, 0))
    x, hy = HX, STAND_Y
    if t < T_CHAT:
        s["expr"] = "joy"; wk.arms(s, "up", t); s["hy"] = hy - 14 * abs(math.sin(t * 7))
    elif t < T_FREE:
        s["expr"] = "grin" if t < 5.8 else "joy"; s["phone"] = True; wk.arms(s, "phone"); s["look"] = (8, -4)
    elif t < T_PAY:
        s["expr"] = "joy"; s["phone"] = True; wk.arms(s, "phone"); s["hy"] = hy - 30 * abs(math.sin((t - T_FREE) * 6)) * (t < T_SCAN0)
    elif t < T_RUSH:
        s["expr"] = "shock" if t < 10.6 else "worried"; s["phone"] = True; wk.arms(s, "phone"); s["sweat"] = 1 if t > 10.6 else 0
    elif t < T_TYPE:
        s["expr"] = "worried"; s["sweat"] = 1; s["phone"] = True; wk.arms(s, "phone"); s["twitch"] = 1 if t > 13 else 0
    elif t < T_STOP:
        s["expr"] = "worried"; s["sweat"] = 1; s["phone"] = True; s["look"] = (0, 8)
        tap = max(0, math.sin(t * 22))
        s["hr"] = (x + 60, hy + 110); s["hl"] = (x + 20, hy + 120 - 14 * tap)
    elif t < T_RULE:
        s["expr"] = "shock"; s["twitch"] = 1; wk.arms(s, "shrug"); s["look"] = (14, 0)
        s["x"] = x - 20 * ease(seg(t, T_STOP, T_STOP + 0.2))
    elif t < T_SAVED:
        s["x"] = x - 20; s["expr"] = "shock" if t < 18.4 else "worried"; s["look"] = (14, 0); s["sweat"] = 1 if t >= 18.4 else 0
        wk.arms(s, "face" if t >= 18.4 else "down", t)
    elif t < T_RING:
        wk.walk(s, x - 20, 440, T_SAVED, T_SAVED + 0.5, t, speed=14)
        if t >= T_SAVED + 0.5:
            s["expr"] = "joy"; s["tears"] = 0.7; s["look"] = (14, 0)
            s["hl"], s["hr"] = (s["x"] + 40, s["hy"] + 130), (s["x"] + 120, s["hy"] + 110)
    else:
        s["x"] = 440; s["look"] = (0, -4)
        if t < T_OOPS: s["expr"] = "innocent" if t < 23.0 else "worried"; s["phone"] = True; wk.arms(s, "phone")
        else: s["expr"] = "tired"; wk.arms(s, "face", t)
    return s

def amma_state(t):
    if t < T_THROW - 0.2: return None
    s = wk.person("amma", 800, STAND_Y, expr="angry", look=(-14, 0))
    wk.walk(s, 800, AMX, T_THROW - 0.2, T_THROW + 0.25, t, speed=20, bounce=12)
    x, hy = s["x"], s["hy"]
    if t < T_STOP + 0.2:
        s["expr"] = "angry"; s["steam"] = 1; wk.arms(s, "point_l")
    elif t < T_SAVED:
        s["expr"] = "angry" if t < 18.4 else "angry_smirk"; s["steam"] = 1 if t < 18.4 else 0
        wk.arms(s, "shake" if t < 18.4 else "hips", t)
    elif t < T_RING:
        s["expr"] = "joy"; s["hl"], s["hr"] = (x - 120, hy + 110), (x - 40, hy + 130)
    elif t < T_OOPS:
        s["expr"] = "content" if t < 23.0 else "worried"
    elif t < T_CALL1930:
        s["expr"] = "tired"; wk.arms(s, "face", t)
    else:
        s["expr"] = "angry"; s["phone"] = True; s["hr"] = (x + 78, hy + 15); s["look"] = (-14, 0)
    return s

def rahul_fx(c, t):
    """during Rahul's call: his money flies away out of the phone + balance drops"""
    if not (23.0 <= t < T_CALL1930): return
    for i in range(7):
        ph = ((t - 23.0) * 0.9 + i / 7) % 1
        x = W / 2 + (1 if i % 2 else -1) * (150 + (60 + 30 * (i % 3)) * ph) + 20 * math.sin(t * 5 + i)
        y = 380 - 300 * ph
        draw_emoji(c, "money_fly", x - 28, y - 28, 56)
    for i in range(3):     # tear streams from the avatar
        ph = (t * 1.6 + i / 3) % 1
        c.set_source_rgba(0.3, 0.6, 1, 1 - ph); c.new_path(); c.arc(W / 2 + (i - 1) * 40, 330 + 120 * ph, 7, 0, 2 * math.pi); c.fill()
    if t >= 23.3:
        k = back_out(seg(t, 23.3, 23.55))
        c.save(); c.translate(150, 300); c.scale(k, k); wk.label_tag(c, 0, 0, "MEANWHILE...", "#20222A", 24, (1, 1, 1, 1), -0.08); c.restore()
    if t >= 24.3:
        bal = max(0, 5000 - int((t - 24.3) * 9000))
        k = back_out(seg(t, 24.3, 24.55))
        c.save(); c.translate(560, 620); c.scale(k, k)
        wk.label_tag(c, 0, 0, f"Balance: Rs {bal}", "#D93A3A", 26, (1, 1, 1, 1), 0.06 * math.sin(t * 8)); c.restore()

def dial_1930(c, t):
    if not (T_CALL1930 + 0.5 <= t < T_END): return
    for i, d in enumerate("1930"):
        t0 = T_CALL1930 + 0.6 + i * 0.4
        if t < t0: continue
        k = back_out(seg(t, t0, t0 + 0.2))
        c.save(); c.translate(W / 2 - 150 + i * 100, 1030 + 8 * math.sin(t * 6 + i)); c.scale(k, k)
        c.new_path(); c.arc(0, 0, 40, 0, 2 * math.pi); fill_stroke(c, hexc("#2FB463"), 5)
        text(c, d, 0, 16, 44, (1, 1, 1, 1)); c.restore()
    if t >= T_CALL1930 + 2.2: wk.emo_pop(c, t, T_CALL1930 + 2.2, T_END, "sos", W / 2 + 270, 1030, 70)

def story(t):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(surf); c.set_antialias(cairo.ANTIALIAS_BEST)
    h, am = hero_state(t), amma_state(t)
    sh = 0
    for t0, d, a in ((T_STOP, 0.5, 14), (T_PAY + 0.3, 0.3, 6), (T_OOPS, 0.4, 8)):
        if t0 <= t < t0 + d: sh = a * (1 - seg(t, t0, t0 + d))
    z = 1.0
    if T_TYPE - 2.5 <= t < T_STOP:          # tension push-in + heartbeat pulse
        z += 0.14 * ease(seg(t, T_TYPE - 2.5, T_STOP)) + 0.015 * max(0, math.sin(t * 9))
    if T_STOP <= t < T_STOP + 0.5: z += 0.14 * (1 - seg(t, T_STOP, T_STOP + 0.5))
    c.save(); c.translate(W / 2 + sh * math.sin(t * 97), 820 + sh * math.cos(t * 83)); c.scale(z, z); c.translate(-W / 2, -820)
    room(c, t); cycle(c, t)
    wk.put(c, h, t)
    if am: wk.put(c, am, t)
    if T_THROW <= t < T_STOP:   # chappal flies in from Amma
        k = seg(t, T_THROW, T_STOP)
        chappal(c, lerp(AMX - 40, HX + 70, k), lerp(760, 700, k) - 120 * math.sin(math.pi * k), k * 14)
    elif T_STOP <= t < T_STOP + 0.9:
        k = seg(t, T_STOP, T_STOP + 0.9)
        chappal(c, HX + 70 - 160 * k, 700 + 480 * k * k - 200 * k, 14 + k * 8)
    if T_SAVED + 0.6 <= t < T_RING:
        wk.emo_pop(c, t, T_SAVED + 0.6, T_RING, "heart", (h["x"] + AMX) / 2, 560, 70)
    c.restore()
    wk.flash(c, t, T_STOP, (1, 1, 1), 0.2, 0.9)
    wk.flash(c, t, T_BEEP, (0.6, 1, 0.7), 0.15, 0.4)
    # 1. sold!
    bubble(c, t, 0.3, T_CHAT, HX, 450, ["Sold my old cycle", "online! Rs 5000!"], (0, 130), emo="money_fly", size=30)
    wk.emo_pop(c, t, 1.0, T_CHAT, "party", 600, 700, 80)
    # 2. army officer chat + QR
    wk.chat(c, t, T_CHAT, T_FREE, "Army Officer", MSGS, sub="online", cy=400, h=380, w=560)
    if 4.1 <= t < T_FREE:
        wk.label_tag(c, W / 2 - 150, 640 + 6 * math.sin(t * 6), "100% GENUINE ARMY", "#FFD23F", 22, rot=-0.05 * math.sin(t * 4))
    qr_pop(c, t)
    # 3. free money -> scanning
    bubble(c, t, T_FREE, T_SCAN0 + 0.2, HX, 450, ["Free money!", "Scanning!"], (0, 130), emo="money", size=32)
    scanner(c, t)
    # 4. PAYING?!
    pay_screen(c, t)
    wk.stamp(c, t, T_PAY + 0.3, T_PAY + 1.6, "PAYING?!", "#D93A3A", 720, 60, 0.07, emo="scream")
    sub(c, t, T_PAY + 0.1, T_RUSH, "YOU", "Wait... PAYING? But I'm RECEIVING!", "#3B6FD8")
    sub(c, t, T_RUSH, T_TYPE + 0.2, "ARMY OFFICER", "Sir, fast fast! Enter PIN to receive!", "#D93A3A")
    if T_TYPE <= t < T_STOP:
        wk.label_tag(c, W / 2, 1060, "typing PIN...", "#20222A", 26, (1, 1, 1, 1), 0.03 * math.sin(t * 20))
    # 5. STOP!
    wk.stamp(c, t, T_STOP, T_RULE + 0.2, "STOP!!", "#D93A3A", 380, 80, -0.07, emo="angry")
    wk.burst(c, t, T_STOP, HX + 70, 700, "#FF5A3D", 14, 80, 320, 0.5)
    # 6. Amma's rule
    bubble(c, t, T_RULE, 18.4, 470, 430, ["To RECEIVE money:", "NO scan, NO PIN!"], (90, 140), emo="warning", size=30)
    bubble(c, t, 18.4, T_SAVED, 470, 430, ["PIN means money", "goes OUT!"], (90, 140), emo="money_fly", size=32)
    wk.stamp(c, t, 18.6, T_SAVED, "UPI PIN = MONEY OUT", "#3B6FD8", 1150, 40, 0.04)
    # 7. saved + blocked
    bubble(c, t, T_SAVED + 0.1, T_RING, 330, 430, ["Amma... you saved", "Rs 5000!"], (80, 140), emo="holding_tears", size=30)
    wk.stamp(c, t, 21.1, T_RING, "BLOCKED + REPORTED", "#2FB463", 1150, 38, -0.04, emo="check")
    # 8. twist: Rahul
    wk.call_card(c, t, T_RING, T_CALL1930, "RAHUL", "calling..." if t < 22.9 else "on call", "crying", cx=W / 2, cy=400,
                 color=("#F28C28", "#B5531A"), shake=t < 22.9)
    sub(c, t, 22.9, 25.3, "RAHUL", "Bro... I sold my BIKE to an army officer...", "#F28C28")
    sub(c, t, 25.3, T_CALL1930, "RAHUL", "...I SCANNED HIS QR!", "#F28C28")
    rahul_fx(c, t)
    wk.stamp(c, t, T_OOPS + 0.2, T_CALL1930, "RAHUL NOOO!", "#D93A3A", 720, 60, -0.06, emo="skull")
    # 9. 1930 + tip
    sub(c, t, T_CALL1930, T_END, "AMMA", "Rahul! Call 1930, NOW!", "#7B2CBF")
    tip_card(c, t)
    dial_1930(c, t)
    wk.series(c, "Smart life #2", "#2FB463")
    wk.end_card(c, t, T_END, "To RECEIVE money:", "No scan. No PIN.", "#5BC0F8", "lock", "Send this to your family")
    wk.caption(c, "POV: “Scan my QR to get paid”", "money_fly", 28)
    return surf

if __name__ == "__main__":
    wk.run(story, DUR, CO_SRC, "2 MINUTES EARLIER", "uq", "20261217-smart2-upi-qr-receive.mp4", "audio_upi_qr.wav")
