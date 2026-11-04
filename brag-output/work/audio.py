"""Make the 21.6 s soundtrack for the launch video. Writes audio.wav next to this file.

Music: 100 BPM, D minor (Dm - Bb - F - C), one bar = 2.4 s. Sound effects use notes of the
same key and go through the same reverb, so they sit inside the music. Needs numpy.
"""
import wave
from pathlib import Path

import numpy as np

SR = 44100
DUR = 21.6
BEAT = 0.6
BAR = 4 * BEAT
N = int(SR * DUR)
dry = np.zeros((N, 2))
send = np.zeros((N, 2))   # Reverb send.
rng = np.random.default_rng(11)


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def env(n, a, r):
    e = np.ones(n)
    ai, ri = max(1, int(a * SR)), max(1, int(r * SR))
    e[:ai] = np.linspace(0, 1, ai)
    e[-ri:] *= np.linspace(1, 0, ri)
    return e


def lowpass(x, k):
    y = np.zeros_like(x)
    acc = 0.0
    for i in range(len(x)):
        acc += k * (x[i] - acc)
        y[i] = acc
    return y


def add(start, sig, gain=1.0, pan=0.0, rev=0.25):
    i = int(start * SR)
    if i >= N or i < 0:
        return
    sig = sig[: N - i] * gain
    l, r = sig * (1 - pan) / 2 ** .5, sig * (1 + pan) / 2 ** .5
    dry[i:i + len(sig), 0] += l
    dry[i:i + len(sig), 1] += r
    send[i:i + len(sig), 0] += l * rev
    send[i:i + len(sig), 1] += r * rev


def pad(f, d):
    t = np.arange(int(d * SR)) / SR
    s = sum(np.sin(2 * np.pi * f * k * (1 + det) * t) / k for k in (1, 2, 3) for det in (-.002, .002))
    return s * env(len(t), .9, 1.0) * (1 + .15 * np.sin(2 * np.pi * .3 * t))


def pluck(f, d=.5):
    t = np.arange(int(d * SR)) / SR
    s = np.sin(2 * np.pi * f * t) + .3 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t * 18)
    return s * np.exp(-t * 7) * env(len(t), .003, .05)


def bell(f, d=1.2):
    t = np.arange(int(d * SR)) / SR
    s = np.sin(2 * np.pi * f * t) + .35 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 6)
    return s * np.exp(-t * 3.2) * env(len(t), .002, .1)


def bass(f, d):
    t = np.arange(int(d * SR)) / SR
    s = np.sin(2 * np.pi * f * t) + .25 * np.sin(2 * np.pi * 2 * f * t)
    return s * env(len(t), .01, .2)


CHORDS = [[50, 57, 62, 65, 69], [46, 53, 58, 62, 65], [41, 48, 53, 57, 60], [48, 55, 60, 64, 67]]
bars = int(np.ceil(DUR / BAR))
for b in range(bars):
    start = b * BAR
    chord = CHORDS[b % 4] if b < 8 else [41, 48, 53, 57, 60, 64]   # End on F (add 9 feel).
    for j, note in enumerate(chord[1:]):
        add(start, pad(hz(note), BAR + 1.0), gain=.018, pan=(-.5 + j * .3), rev=.5)
    # Arpeggio: eighths in the hook, sixteenths from the first click to the outro.
    busy = 3.0 <= start < 18.0
    steps = 16 if busy else 8
    for s in range(steps):
        when = start + s * BAR / steps
        note = chord[2:][(s * 2 + s // 4) % len(chord[2:])] + 12
        add(when, pluck(hz(note), .4), gain=.045 if busy else .04, pan=(.35 if s % 2 else -.35), rev=.35)
    # Bass: root on beats 1 and 3, from the click on.
    if start >= 3.0:
        for k in (0, 2):
            add(start + k * BEAT, bass(hz(chord[0] - 12), BEAT * 1.8), gain=.09, rev=.05)

# Soft kick on every beat and a quiet hat on the off-beats, 3.0 s to 18.0 s.
kt = np.arange(int(.3 * SR)) / SR
kick = np.sin(2 * np.pi * (48 + 80 * np.exp(-kt * 28)) * kt) * np.exp(-kt * 11)
ht = int(.05 * SR)
for i in range(int(3.0 / BEAT), int(18.0 / BEAT)):
    add(i * BEAT, kick, gain=.24, rev=.03)
    hat = np.diff(rng.standard_normal(ht + 1)) * np.exp(-np.arange(ht) / SR * 70)
    add(i * BEAT + BEAT / 2, hat, gain=.012, pan=.25, rev=.1)


def swell(d, lo=.01, hi=.12):
    n = int(d * SR)
    noise = rng.standard_normal(n)
    out, acc = np.zeros(n), 0.0
    for i in range(n):
        k = lo + (hi - lo) * (i / n) ** 2
        acc += k * (noise[i] - acc)
        out[i] = acc
    return out * np.linspace(0, 1, n) ** 2


def tick():
    t = np.arange(int(.04 * SR)) / SR
    return np.sin(2 * np.pi * 1175 * t) * np.exp(-t * 140)   # D6, in key.


# Riser into the first click, and a short one into the second.
add(1.6, swell(1.4), gain=.22, rev=.4)
add(10.7, swell(.7), gain=.1, rev=.4)
# Clicks on the settings button.
for c in (3.0, 11.4):
    add(c, tick(), gain=.12, rev=.2)
# Sight wave: a fast rising chime in D minor pentatonic.
for w in (3.05, 11.45):
    for k, m in enumerate((74, 77, 79, 81, 84, 86)):
        add(w + k * .05, bell(hz(m), 1.4), gain=.05, pan=-.4 + k * .16, rev=.6)
# Glow pings, one for each highlight.
for when, m in ((4.3, 81), (4.6, 84), (4.9, 86), (8.3, 81), (12.4, 84), (12.8, 86),
                (15.0, 81), (15.4, 84), (15.8, 86)):
    add(when, bell(hz(m), 1.0), gain=.035, pan=.2, rev=.55)
# Soft air on the scene dips.
for when in (10.5, 14.15, 17.9):
    add(when, swell(.5, .02, .06)[::-1], gain=.1, rev=.5)
# Outro: the title bell.
add(18.4, bell(hz(74), 2.5), gain=.06, rev=.7)
add(18.4, bell(hz(81), 2.5), gain=.04, rev=.7)

# A small reverb: a few feedback delays on the send, mixed under the dry signal.
wet = np.zeros_like(send)
for d_ms, g in ((29.7, .78), (37.1, .76), (41.1, .74), (43.7, .72)):
    d = int(d_ms * SR / 1000)
    for ch in range(2):
        buf = send[:, ch].copy()
        y = np.zeros(N)
        y[:d] = buf[:d]
        for i in range(d, N, d):
            n = min(d, N - i)
            y[i:i + n] = buf[i:i + n] + g * y[i - d:i - d + n]
        wet[:, ch] += lowpass(y, .35) * .12
mix = dry + wet

fade = np.ones(N)
fade[-int(2.0 * SR):] = np.linspace(1, 0, int(2.0 * SR)) ** 1.5
fade[:int(.03 * SR)] = np.linspace(0, 1, int(.03 * SR))
mix *= fade[:, None]
mix = np.tanh(mix * 1.2) / np.tanh(1.2)       # Gentle soft clip.
mix *= .8 / np.abs(mix).max()

with wave.open(str(Path(__file__).resolve().parent / "audio.wav"), "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes((mix * 32767).astype("<i2").tobytes())
print("audio.wav written")
