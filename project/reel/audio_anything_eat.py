import os; os.environ["SYNTH_DUR"] = "22.7"
import numpy as np
np.random.seed(82)
from synth import *
from wk_sfx import *
import wk_audio

sfx += lowpass(np.random.randn(N), 220) * 0.1                     # mall murmur
# cute date: sweet pluck groove + sparkles
pop_groove(0.0, 2.9, gain=0.85, bpm_beat=0.36)
steps(0.0, 5, 0.25, 0.15); sparkle_sfx(1.6, 0.15)
# rejections: each NO = buzzer + pop; groove gets faster
groove(2.9, 9.4, beat=0.19, gain=0.75, bass=True)
def no_buzz(t0, g=0.1):
    t = tt(0.25); add(sfx, np.sign(np.sin(2 * np.pi * 130 * t)) * env(0.25, 0.003, 0.15), t0, g)
for t0 in (4.0, 5.8): no_buzz(t0); pop(t0 + 0.05, 0.25)
for t0 in (6.8, 7.2, 7.6): pop(t0, 0.25)
for i in range(3): no_buzz(8.2 + i * 0.33, 0.09)
# stomach growls as hunger rises
for t0 in (5.2, 7.0, 8.9):
    g = lowpass(np.random.randn(int(SR * 0.5)), 40) * np.sin(2 * np.pi * 3 * tt(0.5)) * 2.5
    add(sfx, g * env(0.5, 0.05), t0, 0.2)
# 45 minutes later
whoosh(9.1, 0.4, 0.2); tick_fast(9.4, 10.3, 0.06)
# shout -> she cries (sad violin, rain-cloud)
boom(10.3); scratch(10.25, 0.3)
sob(11.15, 0.2); violin(11.3, 1.3, 64, 0.07); rain(11.3, 12.6, 0.08)
# sincere sorry -> warm swell
pad(12.6, 15.0, (60, 64, 67), 0.06); violin(12.8, 2.0, 67, 0.04); sparkle_sfx(14.0, 0.12)
# she walks to the pizza counter, orders
steps(15.0, 3, 0.17); ding(15.6, 0.15)
pop_groove(15.5, 16.8, gain=0.6, bpm_beat=0.4)
# PIZZA?!
scratch(16.75, 0.45); boom(16.8); dun_dun(16.9, 0.2)
slide_down(17.3, 0.4, 0.14); thud(17.7, 0.4)
crowd_laugh(17.9, 1.4, 0.3)
pop_groove(17.9, 19.7, gain=0.85, bpm_beat=0.3); sparkle_sfx(18.9, 0.1)
whoosh(19.2); boom(19.7)
pop_groove(19.8, 22.6, gain=0.8)

mixdown([("ae1", 0.1), ("ae2", 1.5), ("ae3", 2.9), ("ae4", 4.0), ("ae5", 4.9), ("ae6", 5.8), ("ae7", 6.7), ("ae8", 8.2),
         ("ae9", 10.3), ("ae10", 11.35), ("ae11", 12.65), ("ae12", 15.6), ("ae13", 17.3), ("ae14", 17.95)], "story_anything_eat.wav")
wk_audio.cold_open("story_anything_eat.wav", 16.8, "audio_anything_eat.wav")
