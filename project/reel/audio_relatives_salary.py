import os; os.environ["SYNTH_DUR"] = "23.3"
import numpy as np
np.random.seed(81)
from synth import *
from wk_sfx import *
import wk_audio

sfx += lowpass(np.random.randn(N), 200) * 0.12                    # wedding crowd murmur
# shehnai-ish wedding groove
pop_groove(0.0, 2.3, gain=0.9, bpm_beat=0.3)
for i in range(6): add(sfx, lowpass(noise(0.05, 0.01), 4), 0.2 + i * 0.3, 0.1)   # munching
steps(2.3, 3, 0.15)
scratch(2.75, 0.4)                                                # salary?!
pad(2.8, 5.2, (57, 60, 63), 0.04); tick_fast(2.9, 5.2, 0.04)
for i in range(3): add(sfx, tone(note(84), 0.05, "sine"), 5.3 + i * 0.5, 0.06)     # awkward pause pings
steps(7.0, 3, 0.13)
sparkle_sfx(7.6, 0.18); cash(7.8)
groove(7.4, 9.3, beat=0.2, gain=0.6, mel=False)
# ONE CRORE
boom(9.3); scratch(9.25, 0.3)
for i in range(5): add(sfx, noise(0.3, 0.1) * 0.5, 9.4 + i * 0.2, 0.13)
add(sfx, tone(note(72), 0.25, "sine") + tone(note(76), 0.25, "sine"), 10.75, 0.12)   # gasp chord
# relatives rush in: chaotic dhol
groove(11.0, 15.1, beat=0.13, gain=0.9, bass=True)
for t0 in (11.6, 13.8, 14.5, 14.7): pop(t0, 0.3)
steps(13.8, 6, 0.1, 0.25, 110)
# intern!
scratch(15.05, 0.4); dun_dun(15.1, 0.2)
# vanish + crickets
for i in range(4): whoosh(17.35 + i * 0.05, 0.4, 0.12)
for i in range(6):
    add(sfx, tone(4200, 0.05, "sine", 0.002, 0.02) * 0.6, 17.9 + i * 0.12 + (0.3 if i > 2 else 0), 0.06)
# peace + biryani
sparkle_sfx(18.1, 0.15); pad(18.1, 20.3, (60, 64, 67), 0.05)
pop_groove(18.2, 20.3, gain=0.6, bpm_beat=0.42)
whoosh(19.8); boom(20.3)
pop_groove(20.4, 23.2, gain=0.8)

mixdown([("rs1", 0.1), ("rs2", 2.8), ("rs3", 5.3), ("rs4", 7.4), ("rs5", 9.3), ("rs6", 11.0), ("rs7", 13.6), ("rs8", 15.1), ("rs9", 18.15)],
        "story_relatives_salary.wav")
wk_audio.cold_open("story_relatives_salary.wav", 14.2, "audio_relatives_salary.wav")
