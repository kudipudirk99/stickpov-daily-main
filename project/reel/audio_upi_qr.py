import os; os.environ["SYNTH_DUR"] = "32.4"
import numpy as np
np.random.seed(217)
from synth import *
from wk_sfx import *
import wk_audio

# 1. sold! happy groove + cash
pop_groove(0.0, 3.3, gain=0.8, bpm_beat=0.42)
cash(0.4); sparkle_sfx(1.4, 0.12); pop(1.4, 0.4)
# 2. army officer chat: sneaky groove + message pops
groove(3.3, 7.7, beat=0.18, gain=0.7, bass=True)
for t0 in (3.5, 4.7, 5.8): pop(t0, 0.35)
whoosh(6.35, 0.4, 0.2); boing(6.45, 0.15)
# 3. free money -> scanning -> beep
pop_groove(7.7, 9.6, gain=0.8, bpm_beat=0.36); cash(7.8)
t = tt(0.7); add(sfx, np.sin(2 * np.pi * (900 + 400 * np.sin(2 * np.pi * 3 * t)) * t) * 0.06, 8.6)   # scanner hum
ding(9.35, 0.25)
# 4. PAYING?! -> rush -> typing
dun_dun(9.95, 0.3); scratch(9.9, 0.3)
groove(10.0, 15.5, beat=0.15, gain=0.75, bass=True)
tick_fast(11.7, 15.5, 0.08)
for i in range(int((15.5 - 12.6) / 0.5)): thud(12.6 + i * 0.5, 0.35)      # heartbeat
for t0 in (14.3, 14.7, 15.1): pop(t0, 0.5)
# 5. chappal + STOP
whoosh(15.15, 0.45, 0.35)
thud(15.6, 0.9); boom(15.6); scratch(15.55, 0.45)
# 6. Amma's rule (angry groove) -> 7. relief (warm pad + sparkle)
groove(16.4, 20.2, beat=0.2, gain=0.8, bass=True)
dun_dun(18.4, 0.2)
pad(20.3, 22.4, (60, 64, 67), 0.07); sparkle_sfx(20.9, 0.14); ding(21.1, 0.2)
# 8. Rahul twist: ring, fake-sad violin, sob, crowd laugh
ring(22.4, 0.5)
violin(22.95, 2.3, 64, 0.07)
sob(23.4, 0.18)
scratch(25.35, 0.4); boom(25.45); crowd_laugh(25.6, 1.4, 0.18)
# 9. 1930 + tip + end card
pop_groove(27.2, 32.3, gain=0.8, bpm_beat=0.4)
ding(27.55, 0.2); whoosh(29.3, 0.5, 0.2); boom(29.6)

mixdown([("uq1", 0.3), ("uq2", 3.4), ("uq3", 7.75), ("uq4", 9.85), ("uq5", 11.75), ("uq6", 15.6), ("uq7", 16.6),
         ("uq8", 20.35), ("uq9", 22.95), ("uq10", 27.35)], "story_upi_qr.wav")
wk_audio.cold_open("story_upi_qr.wav", 14.5, "audio_upi_qr.wav")
