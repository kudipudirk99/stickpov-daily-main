import os; os.environ["SYNTH_DUR"] = "22.8"
import numpy as np
np.random.seed(84)
from synth import *
from wk_sfx import *
import wk_audio

sfx += lowpass(np.random.randn(N), 220) * 0.1                    # restaurant murmur
# party!
pop_groove(0.0, 2.3, gain=1.0, bpm_beat=0.28); crowd_laugh(0.1, 1.8, 0.2)
for i in range(4): add(sfx, tone(note(88), 0.1, "pluck", 0.002, 0.05), 0.3 + i * 0.4, 0.08)   # glasses clink
steps(1.8, 3, 0.15)
# bill drops: music stops dead
scratch(2.25, 0.5); thud(2.3, 0.6); dun_dun(2.45, 0.2)
tick_fast(2.9, 6.6, 0.035)
# escapes
ring(3.1, 0.5); steps(4.2, 5, 0.09, 0.25, 120); whoosh(4.3, 0.4, 0.15)
steps(6.1, 5, 0.09, 0.25, 120); whoosh(6.2, 0.4, 0.15)
wah(7.3, 0.08)
# AGAIN?!
boom(8.4); for_hiss = [add(sfx, noise(0.3, 0.1) * 0.5, 8.5 + i * 0.2, 0.13) for i in range(5)]
# fine I'll pay -> wallet missing
violin(9.9, 1.1, 62, 0.06); sob(9.75, 0.15)
scratch(10.95, 0.35); boing(11.1, 0.15)
# waiter: already paid
steps(11.2, 3, 0.13); ding(11.7, 0.15)
pad(11.6, 13.8, (60, 64, 67), 0.04)
# Rahul paid?! celebration
boom(14.2); sparkle_sfx(14.2, 0.18); crowd_laugh(14.3, 1.4, 0.3)
pop_groove(14.0, 15.8, gain=1.0, bpm_beat=0.28)
# sweet proud hug
pad(15.8, 17.8, (64, 67, 71), 0.06); violin(15.9, 1.8, 71, 0.04)
# with YOUR card
scratch(17.75, 0.45); dun_dun(18.0, 0.2); slide_down(18.7, 0.4, 0.15); thud(19.1, 0.4)
whoosh(19.3); boom(19.8)
pop_groove(19.9, 22.7, gain=0.8)

mixdown([("bp1", 0.1), ("bp2", 3.1), ("bp3", 4.8), ("bp4", 6.7), ("bp5", 8.4), ("bp6", 9.9), ("bp7", 11.6), ("bp8", 13.8),
         ("bp9", 15.8), ("bp10", 17.85)], "story_bill_pay.wav")
wk_audio.cold_open("story_bill_pay.wav", 8.4, "audio_bill_pay.wav")
