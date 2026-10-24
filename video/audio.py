"""Generate a quiet electronic bed for the demo video.

Pure standard library: no samples, no licensing. Writes audio.wav, 48 kHz,
16-bit stereo, 60 seconds.
"""

import math
import random
import struct
import wave

SR = 48_000
DUR = 60.0
N = int(SR * DUR)
random.seed(7)

left = [0.0] * N
right = [0.0] * N


def add_note(start, dur, freq, gain, attack=0.4, release=0.8, pan=0.0, detune=0.0012):
    """Add a soft pad note with two detuned voices."""
    s0 = int(start * SR)
    n = int(dur * SR)
    for i in range(n):
        idx = s0 + i
        if idx >= N:
            break
        t = i / SR
        env = min(t / attack, 1.0) if attack > 0 else 1.0
        rel = min((dur - t) / release, 1.0) if release > 0 else 1.0
        env *= max(0.0, min(1.0, rel))
        if env <= 0:
            continue
        w = 2 * math.pi * freq * t
        w2 = 2 * math.pi * freq * (1 + detune) * t
        w3 = 2 * math.pi * freq * (1 - detune) * t
        sig = (
            math.sin(w) * 0.62
            + math.sin(w2) * 0.20
            + math.sin(w3) * 0.20
            + math.sin(2 * w) * 0.10
        ) * env * gain
        left[idx] += sig * (1.0 - pan * 0.5)
        right[idx] += sig * (1.0 + pan * 0.5)


def add_bass(start, dur, freq, gain):
    s0 = int(start * SR)
    n = int(dur * SR)
    for i in range(n):
        idx = s0 + i
        if idx >= N:
            break
        t = i / SR
        env = math.exp(-t * 3.2) * min(t / 0.012, 1.0)
        sig = math.sin(2 * math.pi * freq * t) * env * gain
        left[idx] += sig
        right[idx] += sig


def add_kick(start, gain):
    s0 = int(start * SR)
    dur = 0.32
    n = int(dur * SR)
    phase = 0.0
    for i in range(n):
        idx = s0 + i
        if idx >= N:
            break
        t = i / SR
        freq = 88 * math.exp(-t * 10) + 42
        phase += 2 * math.pi * freq / SR
        env = math.exp(-t * 9) * min(t / 0.004, 1.0)
        sig = math.sin(phase) * env * gain
        left[idx] += sig
        right[idx] += sig


def add_tick(start, gain):
    s0 = int(start * SR)
    dur = 0.035
    n = int(dur * SR)
    prev = 0.0
    for i in range(n):
        idx = s0 + i
        if idx >= N:
            break
        t = i / SR
        noise = random.uniform(-1, 1)
        hp = noise - prev * 0.92
        prev = noise
        env = math.exp(-t * 95)
        sig = hp * env * gain
        left[idx] += sig * 0.8
        right[idx] += sig * 1.0


def add_boom(start, gain):
    s0 = int(start * SR)
    dur = 1.4
    n = int(dur * SR)
    phase = 0.0
    for i in range(n):
        idx = s0 + i
        if idx >= N:
            break
        t = i / SR
        freq = 52 * math.exp(-t * 2.2) + 28
        phase += 2 * math.pi * freq / SR
        env = math.exp(-t * 2.4) * min(t / 0.01, 1.0)
        sig = math.sin(phase) * env * gain
        left[idx] += sig
        right[idx] += sig


# Harmony: Am, F, C, G, one bar each, 100 BPM.
CHORDS = [
    (110.00, 130.81, 164.81),
    (87.31, 110.00, 130.81),
    (130.81, 164.81, 196.00),
    (98.00, 123.47, 146.83),
]
ROOTS = [55.00, 43.65, 65.41, 49.00]
BAR = 2.4

for bar in range(int(DUR / BAR) + 1):
    start = bar * BAR
    chord = CHORDS[bar % 4]
    root = ROOTS[bar % 4]

    # Pad, slightly quieter than the pulse.
    for k, freq in enumerate(chord):
        add_note(start, BAR * 1.02, freq, gain=0.050, attack=0.55, release=0.9,
                 pan=(-0.25, 0.0, 0.25)[k])

    # Bass on the first and third beat.
    add_bass(start, 1.1, root, 0.11)
    add_bass(start + BAR / 2, 1.1, root, 0.09)

    # Soft kick on the first beat, ticks on the off-beats.
    add_kick(start, 0.13)
    for beat in (0.3, 0.9, 1.5, 2.1):
        add_tick(start + beat, 0.020)

# Low impacts on the main section changes.
for t in (0.0, 13.0, 31.0, 47.0, 54.0):
    add_boom(t, 0.11)

# Fade in and out.
for i in range(N):
    t = i / SR
    fade = 1.0
    if t < 1.6:
        fade = t / 1.6
    if t > DUR - 3.0:
        fade = max(0.0, (DUR - t) / 3.0)
    left[i] *= fade
    right[i] *= fade

peak = max(max(abs(x) for x in left), max(abs(x) for x in right))
scale = 0.72 / peak if peak else 1.0

with wave.open("audio.wav", "wb") as wav:
    wav.setnchannels(2)
    wav.setsampwidth(2)
    wav.setframerate(SR)
    frames = bytearray()
    for i in range(N):
        l = int(max(-1.0, min(1.0, left[i] * scale)) * 32767)
        r = int(max(-1.0, min(1.0, right[i] * scale)) * 32767)
        frames += struct.pack("<hh", l, r)
    wav.writeframes(frames)

print("audio.wav written", N / SR, "seconds")
