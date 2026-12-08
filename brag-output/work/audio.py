import numpy as np, wave
SR = 44100; DUR = 22.0; N = int(SR * DUR)
BEAT = 0.5; BAR = 2.0
rng = np.random.default_rng(7)
mix = {k: np.zeros(N) for k in ['pad', 'pluck', 'bass', 'kick', 'hat', 'sfx']}
def hz(m): return 440.0 * 2 ** ((m - 69) / 12)
def add(buf, t0, sig):
    i = int(round(t0 * SR));
    if i >= N: return
    sig = sig[: N - i]; buf[i:i + len(sig)] += sig
def env(n, a, d_tau):
    t = np.arange(n) / SR
    e = np.exp(-t / d_tau); ai = int(a * SR)
    if ai > 0: e[:ai] *= np.linspace(0, 1, ai)
    return e
def onepole(x, fc):
    a = np.exp(-2 * np.pi * fc / SR); y = np.zeros_like(x); s = 0.0
    # vectorised-ish via lfilter replacement
    from itertools import accumulate
    y = np.array(list(accumulate(x * (1 - a), lambda p, v: p * a + v)))
    return y
# C major: Cmaj7, Am7, Fmaj7, G6 (MIDI)
CH = [[60, 64, 67, 71], [57, 60, 64, 67], [53, 57, 60, 64], [55, 59, 62, 64]]
ROOT = [36, 33, 29, 31]
BARS = int(DUR / BAR) + 1
# ---- pad (whole track, swells)
for b in range(BARS):
    t0 = b * BAR; ch = CH[b % 4]
    if t0 >= 19.5: break
    n = int(BAR * SR * 1.15); t = np.arange(n) / SR
    sig = np.zeros(n)
    for m in ch:
        f = hz(m)
        for k, amp in [(1, 1), (2, .35), (3, .15)]:
            sig += amp * np.sin(2 * np.pi * f * k * t + rng.random() * 6) * (1 + .002 * np.sin(2*np.pi*0.3*t))
    e = np.minimum(1, t / 0.5) * np.minimum(1, np.maximum(0, (n / SR - t) / 0.4))
    add(mix['pad'], t0, sig * e * 0.05)
# final chord Cmaj9 at 19.5
n = int(2.5 * SR); t = np.arange(n) / SR; sig = np.zeros(n)
for m in [48, 60, 64, 67, 71, 74]:
    for k, amp in [(1, 1), (2, .3), (3, .12)]:
        sig += amp * np.sin(2 * np.pi * hz(m) * k * t)
add(mix['pad'], 19.5, sig * np.exp(-t / 1.1) * np.minimum(1, t / 0.02) * 0.06)
# ---- pluck arpeggio on 8ths from 4.0 to 19.5 (sparser in hook)
def pluck(m, amp, tau=0.28):
    n = int(0.9 * SR); t = np.arange(n) / SR; f = hz(m)
    s = np.sin(2*np.pi*f*t) + .4*np.sin(2*np.pi*2*f*t)*np.exp(-t/0.08) + .15*np.sin(2*np.pi*3*f*t)*np.exp(-t/0.05)
    return s * env(n, 0.003, tau) * amp
PAT = [0, 2, 1, 3, 2, 1, 3, 2]
for b in range(BARS):
    ch = CH[b % 4]
    for s in range(8):
        tt = b * BAR + s * BEAT / 2
        if tt < 2.0 or tt >= 19.5: continue
        amp = 0.11 if tt >= 4.0 else 0.06
        if tt < 4.0 and s % 2: continue
        add(mix['pluck'], tt, pluck(ch[PAT[s]] + 12, amp * (1.0 if s % 2 == 0 else 0.75)))
# ---- bass (from 4.0)
for b in range(BARS):
    for off, ln in [(0, 0.7), (0.75, 0.25), (1.0, 0.7), (1.75, 0.25)]:
        tt = b * BAR + off
        if tt < 4.0 or tt >= 19.5: continue
        n = int(ln * SR); t = np.arange(n) / SR; f = hz(ROOT[b % 4])
        s = np.tanh(1.6 * (np.sin(2*np.pi*f*t) + .3*np.sin(2*np.pi*2*f*t)))
        e = np.minimum(1, t / 0.008) * np.minimum(1, (ln - t) / 0.05)
        add(mix['bass'], tt, s * e * 0.15)
# ---- kick, four on the floor 4.0..19.5
for i in range(int(DUR / BEAT)):
    tt = i * BEAT
    if tt < 4.0 or tt >= 19.5: continue
    n = int(0.35 * SR); t = np.arange(n) / SR
    f = 45 + 75 * np.exp(-t / 0.03); ph = 2*np.pi*np.cumsum(f) / SR
    add(mix['kick'], tt, np.sin(ph) * np.exp(-t / 0.12) * 0.45)
# ---- shaker on 8th offbeats + 16th ghost (from 7.0)
for i in range(int(DUR / (BEAT / 4))):
    tt = i * BEAT / 4
    if tt < 7.0 or tt >= 19.5: continue
    pos = i % 4
    amp = {0: 0.0, 1: 0.012, 2: 0.04, 3: 0.015}[pos]
    if amp == 0: continue
    n = int(0.08 * SR); x = rng.standard_normal(n)
    x = x - onepole(x, 6000)  # high-pass
    add(mix['hat'], tt, x * env(n, 0.002, 0.025) * amp * 3)
# ---- SFX (same key, on grid)
def tick(m, amp):
    n = int(0.12 * SR); t = np.arange(n) / SR
    return (np.sin(2*np.pi*hz(m)*t) + .3*np.sin(2*np.pi*hz(m)*2*t)) * env(n, 0.001, 0.03) * amp
# counter ticks: 16ths 0.25..1.375 rising C-major scale
scale = [72, 74, 76, 77, 79, 81, 83, 84, 86, 88]
for k in range(10):
    add(mix['sfx'], 0.25 + k * 0.125, tick(scale[k], 0.05 + 0.004 * k))
# settle chime at 1.5
add(mix['sfx'], 1.5, pluck(84, 0.10, 0.6) + pluck(91, 0.05, 0.5))
# whooshes into cuts
def whoosh(dur, amp):
    n = int(dur * SR); t = np.arange(n) / SR; x = rng.standard_normal(n)
    x = onepole(x, 2500) - onepole(x, 300)
    e = (t / dur) ** 2.2 * np.minimum(1, (dur - t) / 0.03)
    return x * e * amp
for cut in [4.0, 7.0, 11.0, 15.0, 19.5]:
    add(mix['sfx'], cut - 0.5, whoosh(0.5, 0.10))
# cursor click at 9.0, sheet swoosh at 9.0
add(mix['sfx'], 9.0, tick(91, 0.07) + tick(79, 0.05))
w = whoosh(0.45, 0.06)[::-1]; add(mix['sfx'], 9.0, w)
# callout bell at 12.25, keystrokes 15.75..16.5, final bell 19.5
add(mix['sfx'], 12.25, pluck(84, 0.06, 0.5) + pluck(88, 0.04, 0.5))
for k, tt in enumerate([15.75, 16.0, 16.25, 16.5]):
    add(mix['sfx'], tt, tick([76, 79, 83, 84][k], 0.06))
add(mix['sfx'], 19.5, pluck(96, 0.05, 0.9))
# ---- mix + simple reverb on pad/pluck/sfx
def reverb(x, tail=1.6, wet=0.22):
    n = int(tail * SR); t = np.arange(n) / SR
    ir = rng.standard_normal(n) * np.exp(-t / (tail / 5)); ir = onepole(ir, 5000); ir /= np.sqrt(np.sum(ir**2))
    L = len(x) + n; F = 1 << int(np.ceil(np.log2(L)))
    y = np.fft.irfft(np.fft.rfft(x, F) * np.fft.rfft(ir, F), F)[:len(x)]
    return x + wet * y
bus = reverb(mix['pad'] + mix['pluck'] * 0.9 + mix['sfx'], wet=0.28)
# sidechain-ish duck from kick
duck = np.ones(N)
for i in range(int(DUR / BEAT)):
    tt = i * BEAT
    if 4.0 <= tt < 19.5:
        a = int(tt * SR); n = int(0.25 * SR); t = np.arange(n) / SR
        duck[a:a+n] = np.minimum(duck[a:a+n], 1 - 0.35 * np.exp(-t / 0.08))
out = bus * duck + mix['bass'] * duck + mix['kick'] + mix['hat']
out = onepole(out, 14000)
# master: fade out tail, soft clip, normalise -1 dBFS
t = np.arange(N) / SR
out *= np.minimum(1, np.maximum(0, (DUR - t) / 1.2))
out = np.tanh(out * 1.4)
out *= 10 ** (-1 / 20) / np.max(np.abs(out))
st = np.stack([out, out], axis=1)
with wave.open('music.wav', 'wb') as wf:
    wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(SR)
    wf.writeframes((st * 32767).astype('<i2').tobytes())
print('ok', len(out) / SR)
