import os; os.environ["SYNTH_DUR"] = "23.4"
import numpy as np
np.random.seed(85)
from synth import *
from wk_sfx import *
import wk_audio

sfx += lowpass(np.random.randn(N), 250) * 0.08                    # street outside
# jingle-bell-ish Christmas groove (sleigh bell = fast noise ticks)
pop_groove(0.0, 3.0, gain=0.8, bpm_beat=0.34)
for i in range(16): add(sfx, lowpass(noise(0.04, 0.01), 2) * 0.6, 0.05 + i * 0.17, 0.05)
steps(0.0, 4, 0.2)
cash(1.8, 0.2)
# no change -> chocolate
scratch(2.95, 0.3); pop(3.8, 0.35); boing(3.85, 0.15)
pad(3.0, 6.0, (57, 60, 64), 0.035)
wah(5.2, 0.07)
# 1 month montage: page flips + a pop per chocolate
whoosh(5.8, 0.4, 0.2)
groove(6.0, 9.0, beat=0.13, gain=0.85, bass=True)
for i in range(18): pop(6.3 + i * 0.14, 0.14)
# hero returns with the jar, pours
pop_groove(9.1, 11.6, gain=0.8, bpm_beat=0.3)
for i in range(14): add(sfx, tone(note(84 + (i % 5)), 0.05, "pluck", 0.001, 0.02), 10.6 + i * 0.05, 0.12)   # chocolate rain
# only cash! face-off
boom(11.6); scratch(11.55, 0.3)
for i in range(4): add(sfx, noise(0.3, 0.1) * 0.5, 11.7 + i * 0.2, 0.12)
boom(13.7); t = tt(1.0); add(sfx, lowpass(np.random.randn(len(t)), 3) * np.abs(np.sin(2 * np.pi * 9 * t)) * env(1.0, 0.01, 0.6), 13.7, 0.3)  # zap
groove(13.7, 14.8, beat=0.11, gain=0.8, bass=True)
# kid: DEAL!
steps(14.8, 4, 0.09, 0.25, 130); sparkle_sfx(15.2, 0.15); whoosh(16.2, 0.4, 0.18); steps(16.2, 4, 0.08, 0.25, 130)
# fine, take the rice
wah(16.85, 0.06); pop_groove(17.0, 18.4, gain=0.7, bpm_beat=0.36)
# change = chocolate
pop(19.3, 0.3); scratch(19.55, 0.35); crowd_laugh(19.7, 1.2, 0.3)
whoosh(19.9); boom(20.4)
pop_groove(20.5, 23.3, gain=0.8)
for i in range(16): add(sfx, lowpass(noise(0.04, 0.01), 2) * 0.6, 20.5 + i * 0.17, 0.05)

mixdown([("kc1", 0.1), ("kc2", 1.3), ("kc3", 3.0), ("kc4", 5.1), ("kc5", 9.2), ("kc6", 11.6), ("kc7", 13.7), ("kc8", 15.2),
         ("kc9", 16.8), ("kc10", 18.4)], "story_kirana_chocolate.wav")
wk_audio.cold_open("story_kirana_chocolate.wav", 13.7, "audio_kirana_chocolate.wav")
