import os; os.environ["SYNTH_DUR"] = "22.7"
import numpy as np
np.random.seed(83)
from synth import *
from wk_sfx import *
import wk_audio

# confident start: typing + techy groove
typing(0.3, 1.4, 0.07, 0.14); ding(1.5, 0.12)
pop_groove(0.0, 2.0, gain=0.8, bpm_beat=0.34)
# branches run in like wrestlers: drum hits + crowd
steps(2.0, 3, 0.12, 0.25, 110); boom(2.4); crowd_laugh(2.5, 0.8, 0.15)
steps(3.5, 3, 0.12, 0.25, 110); boom(3.9)
groove(2.0, 5.3, beat=0.16, gain=0.8, bass=True)
# Git referee whistle + CONFLICT
slide_down(5.25, 0.3, 0.14, 1800, 600)
t = tt(0.6); add(sfx, np.sin(2 * np.pi * 2600 * t + 6 * np.sin(2 * np.pi * 45 * t)) * env(0.6, 0.01, 0.4), 5.55, 0.18)   # whistle
boom(5.6); scratch(5.55, 0.35)
# fight: fast dhol + hiss
groove(6.5, 8.0, beat=0.11, gain=0.9, bass=True)
for i in range(5): add(sfx, noise(0.3, 0.1) * 0.5, 6.6 + i * 0.25, 0.12)
dun_dun(8.0, 0.16)
# git explains: calm + a pop per step
pop_groove(9.5, 12.4, gain=0.6, bpm_beat=0.4)
for t0 in (10.0, 10.9, 11.6): pop(t0, 0.3)
# delete markers + GREEN
typing(12.5, 13.1, 0.05, 0.16); sparkle_sfx(13.3, 0.15)
scratch(14.35, 0.35)
# manager
steps(15.3, 4, 0.15); boom(15.9); dun_dun(16.0, 0.2)
# sad ending violin + laugh
sob(16.85, 0.18); violin(17.0, 2.4, 62, 0.06); crowd_laugh(18.2, 1.2, 0.25)
whoosh(19.2); boom(19.7)
pop_groove(19.8, 22.6, gain=0.8)

mixdown([("mc1", 0.1), ("mc2", 2.4), ("mc3", 3.9), ("mc4", 5.6), ("mc5", 8.0), ("mc6", 9.5), ("mc7", 12.6), ("mc8", 14.4),
         ("mc9", 15.9), ("mc10", 17.0)], "story_merge_conflict.wav")
wk_audio.cold_open("story_merge_conflict.wav", 5.6, "audio_merge_conflict.wav")
