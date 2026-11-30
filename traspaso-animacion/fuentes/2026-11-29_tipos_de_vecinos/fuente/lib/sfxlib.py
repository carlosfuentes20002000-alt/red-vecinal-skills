"""Efectos de sonido y música chiptune para el Reel "Camino al trabajo".
Todo se sintetiza aquí (sin muestras externas). Tiempos en cuadros a 30 fps, iguales a los de reel_camino.html.
Salida: sfx.wav y music.wav (48 kHz, estéreo, float32)."""
import numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile

SR = 48000
FPS = 30
DUR = 870 / FPS
N = int(DUR * SR)

def set_duration(frames):
    global DUR, N
    DUR = frames / FPS
    N = int(DUR * SR)
rng = np.random.default_rng(5)


def sec(f):
    return f / FPS


def t_(d):
    return np.arange(int(d * SR)) / SR


def env(n, a=0.002, d=0.2, shape=4.0):
    t = np.arange(n) / SR
    e = np.exp(-t / max(d, 1e-4) * (shape / 4.0) * 4)
    att = np.clip(t / max(a, 1e-5), 0, 1)
    return e * att


def bp(x, lo, hi, order=2):
    return sosfilt(butter(order, [lo, hi], btype='band', fs=SR, output='sos'), x)


def lp(x, hi, order=2):
    return sosfilt(butter(order, hi, btype='low', fs=SR, output='sos'), x)


def hp(x, lo, order=2):
    return sosfilt(butter(order, lo, btype='high', fs=SR, output='sos'), x)


def sweep(f0, f1, d, wave='sine', duty=0.5):
    t = t_(d)
    f = np.geomspace(f0, f1, len(t)) if f0 > 0 and f1 > 0 else np.linspace(f0, f1, len(t))
    ph = 2 * np.pi * np.cumsum(f) / SR
    if wave == 'sine':
        return np.sin(ph)
    if wave == 'square':
        return np.where((ph / (2 * np.pi)) % 1 < duty, 1.0, -1.0)
    if wave == 'tri':
        return 2 * np.abs(2 * ((ph / (2 * np.pi)) % 1) - 1) - 1
    if wave == 'saw':
        return 2 * ((ph / (2 * np.pi)) % 1) - 1


def db(g):
    return 10 ** (g / 20)


class Bus:
    def __init__(self):
        self.L = np.zeros(N + SR)
        self.R = np.zeros(N + SR)

    def add(self, x, t, gain=0.0, pan=0.0):
        i = int(t * SR)
        if i < 0:
            x = x[-i:]
            i = 0
        n = min(len(x), len(self.L) - i)
        if n <= 0:
            return
        g = db(gain)
        l = np.cos((pan + 1) * np.pi / 4) * np.sqrt(2)
        r = np.sin((pan + 1) * np.pi / 4) * np.sqrt(2)
        self.L[i:i + n] += x[:n] * g * l
        self.R[i:i + n] += x[:n] * g * r

    def add_st(self, l, r, t, gain=0.0):
        i = int(t * SR)
        n = min(len(l), len(self.L) - i)
        self.L[i:i + n] += l[:n] * db(gain)
        self.R[i:i + n] += r[:n] * db(gain)

    def out(self):
        return np.stack([self.L[:N], self.R[:N]], axis=1)


def norm(x, peak=1.0):
    m = np.max(np.abs(x)) or 1
    return x / m * peak


# ---------------- efectos base ----------------
def thump(f0=110, f1=45, d=0.22):
    x = sweep(f0, f1, d) * env(int(d * SR), 0.001, d * 0.35)
    return norm(x)


def tap(pitch=1.0):
    d = 0.06
    n = rng.standard_normal(int(d * SR))
    x = bp(n, 300 * pitch, 2400 * pitch) * env(len(n), 0.0005, 0.018)
    x += 0.6 * sweep(160 * pitch, 70 * pitch, d) * env(int(d * SR), 0.0005, 0.025)
    return norm(x)


def door_bang():
    x = thump(140, 40, 0.5)
    n = rng.standard_normal(int(0.25 * SR))
    knock = bp(n, 200, 1800) * env(len(n), 0.0005, 0.05)
    out = np.zeros(int(0.5 * SR))
    out += 0.9 * x
    out[:len(knock)] += 0.7 * norm(knock)
    # crujido corto de bisagra
    sq = sweep(900, 1500, 0.18, 'saw') * env(int(0.18 * SR), 0.01, 0.1) * 0.15
    out[int(0.02 * SR):int(0.02 * SR) + len(sq)] += lp(sq, 3000)
    return norm(out)


def whoosh(d=0.35, lo=300, hi=3000, up=True):
    n = rng.standard_normal(int(d * SR))
    t = np.linspace(0, 1, len(n))
    e = np.sin(np.pi * t) ** 2
    # barrido de filtro por bloques
    out = np.zeros_like(n)
    blocks = 24
    for b in range(blocks):
        s, e2 = b * len(n) // blocks, (b + 1) * len(n) // blocks
        k = b / (blocks - 1)
        c = lo * (hi / lo) ** (k if up else 1 - k)
        out[s:e2] = bp(n[s:e2], c * 0.6, min(c * 1.6, SR / 2 - 100))
    return norm(out * e)


def jump_bloop():  # salto de videojuego
    d = 0.17
    x = sweep(260, 920, d, 'square', 0.25) * env(int(d * SR), 0.002, 0.16)
    return norm(lp(x, 6000))


def coin():
    a = sweep(988, 988, 0.075, 'square', 0.5)
    b = sweep(1319, 1319, 0.32, 'square', 0.5) * env(int(0.32 * SR), 0.001, 0.12)
    return norm(lp(np.concatenate([a * 0.8, b]), 7000))


def blip(f=660, d=0.07):
    return norm(lp(sweep(f, f * 1.5, d, 'square', 0.5) * env(int(d * SR), 0.001, d * 0.6), 6000))


def pop():
    d = 0.08
    x = sweep(700, 180, d) * env(int(d * SR), 0.0005, 0.03)
    return norm(x)


def horn():
    d = 0.13
    t = t_(d)
    x = (np.sign(np.sin(2 * np.pi * 415 * t)) + 0.8 * np.sign(np.sin(2 * np.pi * 523 * t))) * env(len(t), 0.004, 0.2)
    return norm(lp(x, 2500))


def engine(d, f_mid=62):
    t = t_(d)
    k = np.linspace(-1, 1, len(t))
    f = f_mid * (1 - 0.12 * np.tanh(k * 3))  # efecto Doppler: más agudo al acercarse
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = 0.6 * (2 * ((ph / (2 * np.pi)) % 1) - 1) + 0.4 * np.sin(2 * ph)
    x = lp(x, 900)
    n = lp(rng.standard_normal(len(t)), 700) * 0.6
    amp = np.exp(-(k * 2.2) ** 2)  # más fuerte al pasar
    return norm((x + n) * amp)


def splash():
    d = 0.9
    n = rng.standard_normal(int(d * SR))
    x = bp(n, 350, 5500) * env(len(n), 0.003, 0.28)
    low = sweep(120, 40, 0.4) * env(int(0.4 * SR), 0.002, 0.12)
    x[:len(low)] += 1.2 * low
    x2 = hp(rng.standard_normal(int(0.5 * SR)), 2500) * env(int(0.5 * SR), 0.02, 0.2) * 0.5
    x[:len(x2)] += x2
    return norm(x)


def plip():
    f = rng.uniform(1400, 3200)
    d = 0.05
    return norm(sweep(f, f * 1.6, d) * env(int(d * SR), 0.0005, 0.015))


def skid():
    d = 0.62
    t = t_(d)
    f = np.linspace(1500, 900, len(t)) * (1 + 0.04 * np.sin(2 * np.pi * 38 * t))
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = (2 * ((ph / (2 * np.pi)) % 1) - 1) * 0.5 + np.sin(ph)
    x = bp(x, 600, 4000) * (np.clip(t / 0.03, 0, 1) * np.clip((d - t) / 0.2, 0, 1))
    n = bp(rng.standard_normal(len(t)), 500, 3000) * 0.35 * np.clip((d - t) / d, 0, 1)
    return norm(x + n)


def ding(f=1568):
    d = 0.9
    t = t_(d)
    x = np.sin(2 * np.pi * f * t) * np.exp(-t * 5) + 0.5 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 9) + \
        0.3 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t * 14)
    return norm(x * np.clip(t / 0.002, 0, 1))


def boom():
    d = 1.6
    x = sweep(70, 34, d) * env(int(d * SR), 0.004, 0.55)
    n = lp(rng.standard_normal(int(d * SR)), 220) * env(int(d * SR), 0.002, 0.25) * 0.6
    return norm(x + n)


def ratchet(d=0.62):
    out = np.zeros(int(d * SR) + SR // 10)
    t = 0.0
    k = 0
    while t < d:
        n = hp(rng.standard_normal(int(0.012 * SR)), 2000) * env(int(0.012 * SR), 0.0002, 0.003)
        i = int(t * SR)
        out[i:i + len(n)] += n
        gap = 0.018 + 0.03 * (k / 40) ** 2  # rápido al principio, frena al final
        t += gap
        k += 1
    clack = bp(rng.standard_normal(int(0.06 * SR)), 800, 5000) * env(int(0.06 * SR), 0.0005, 0.02)
    i = int(d * SR)
    out[i:i + len(clack)] += 1.6 * clack
    return norm(out)


def chime(base=1046.5):
    d = 0.8
    t = t_(d)
    x = np.zeros_like(t)
    for k, f in enumerate([base, base * 1.26, base * 1.5]):
        s = int(k * 0.05 * SR)
        tt = t[:len(t) - s]
        x[s:] += np.sin(2 * np.pi * f * tt) * np.exp(-tt * 6) * (1 - 0.15 * k)
    ch = hp(rng.standard_normal(int(0.12 * SR)), 3000) * env(int(0.12 * SR), 0.001, 0.04) * 0.5
    x[:len(ch)] += ch
    return norm(x)


# ---------------- música chiptune (120 BPM, 15 cuadros por tiempo) ----------------
BEAT = 0.5
NOTE = {n: 440 * 2 ** ((i - 9) / 12) for i, n in enumerate(['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B'])}


def hz(name):
    n, o = name[:-1], int(name[-1])
    return NOTE[n] * 2 ** (o - 4)


def tone(f, d, wave='square', duty=0.25, dec=None):
    x = sweep(f, f, d, wave, duty)
    e = np.clip(t_(d) / 0.004, 0, 1) * np.clip((d - t_(d)) / 0.02, 0, 1)
    if dec:
        e *= np.exp(-t_(d) / dec)
    return x * e


def kick():
    return sweep(150, 45, 0.14) * env(int(0.14 * SR), 0.001, 0.06)


def snare():
    n = rng.standard_normal(int(0.12 * SR))
    return bp(n, 900, 6000) * env(len(n), 0.001, 0.04)


def hat():
    n = rng.standard_normal(int(0.03 * SR))
    return hp(n, 7000) * env(len(n), 0.0005, 0.008)


PROG = [('A2', ['A4', 'C5', 'E5']), ('F2', ['F4', 'A4', 'C5']), ('C3', ['C5', 'E5', 'G5']), ('G2', ['G4', 'B4', 'D5'])]
MEL = [['E5', 'E5', None, 'C5', 'E5', None, 'G5', None],
       ['F5', None, 'E5', 'C5', 'A4', None, 'C5', None],
       ['E5', 'G5', 'A5', None, 'G5', 'E5', 'C5', None],
       ['D5', None, 'B4', None, 'D5', 'E5', 'D5', None]]


def section(t0, t1, mode, Mb):
    """mode: 'run' (bajo+bat+melodía), 'level' (más arpegio), 'soft' (bajo y acordes suaves)"""
    t = t0
    bar = 0
    while t < t1 - 0.01:
        root, chord = PROG[bar % 4]
        for e in range(8):  # corcheas
            te = t + e * BEAT / 2
            if te >= t1:
                break
            if mode != 'soft' or e % 2 == 0:
                f = hz(root) * (2 if e % 2 else 1)
                Mb.add(tone(f, BEAT / 2 * 0.9, 'tri', dec=0.25), te, -9)
            if mode in ('run', 'level'):
                if e % 4 == 0:
                    Mb.add(kick(), te, -8)
                if e % 4 == 2:
                    Mb.add(snare(), te, -17)
                Mb.add(hat(), te, -24, pan=0.3)
                n = MEL[bar % 4][e]
                if n and mode == 'run':
                    Mb.add(tone(hz(n), BEAT / 2 * 0.85, 'square', 0.25, dec=0.18), te, -22, pan=-0.2)
            if mode == 'level':
                n = chord[e % 3]
                Mb.add(tone(hz(n) * 2, BEAT / 4 * 0.8, 'square', 0.125, dec=0.06), te, -25, pan=-0.3)
                Mb.add(tone(hz(chord[(e + 1) % 3]) * 2, BEAT / 4 * 0.8, 'square', 0.125, dec=0.06), te + BEAT / 4, -25, pan=-0.3)
            if mode == 'soft' and e % 4 == 0:
                for k, n in enumerate(chord):
                    Mb.add(lp(tone(hz(n), BEAT * 2 * 0.95, 'square', 0.5, dec=0.9), 2200), te, -27, pan=(k - 1) * 0.4)
        t += BEAT * 4
        bar += 1




# ---------------- sonidos nuevos ----------------
def shutter():
    a = hp(rng.standard_normal(int(0.02 * SR)), 1500) * env(int(0.02 * SR), 0.0003, 0.006)
    b = bp(rng.standard_normal(int(0.05 * SR)), 800, 6000) * env(int(0.05 * SR), 0.0005, 0.015)
    out = np.zeros(int(0.16 * SR)); out[:len(a)] += a; i = int(0.07 * SR); out[i:i + len(b)] += 0.8 * b
    return norm(out)


def quack():
    d = 0.22
    t = t_(d)
    f = 520 * np.exp(-t * 3)
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sign(np.sin(ph)) * 0.6 + np.sin(2 * ph) * 0.4
    x = bp(x, 700, 2600) * np.clip(t / 0.01, 0, 1) * np.clip((d - t) / 0.06, 0, 1)
    return norm(x)


def bloop(f0=500, f1=1100, d=0.12):
    return norm(sweep(f0, f1, d) * env(int(d * SR), 0.002, d * 0.5))


def sink():
    out = np.zeros(int(0.7 * SR))
    for k, f in enumerate([380, 320, 260]):
        x = bloop(f, f * 1.8, 0.1)
        i = int(k * 0.11 * SR)
        out[i:i + len(x)] += x * (1 - 0.2 * k)
    return norm(out)


def flip():
    return norm(whoosh(0.14, 900, 3500) * 0.6 + np.pad(tap(1.4), (0, max(0, int(0.14 * SR) - len(tap(1.4)))))[:int(0.14 * SR)])


def click():
    x = hp(rng.standard_normal(int(0.012 * SR)), 2500) * env(int(0.012 * SR), 0.0002, 0.003)
    return norm(x)


def success():
    out = np.zeros(int(0.7 * SR))
    for k, f in enumerate([784, 988, 1175, 1568]):
        x = tone(f, 0.16, 'square', 0.25, dec=0.12)
        i = int(k * 0.07 * SR)
        out[i:i + len(x)] += x
    return norm(lp(out, 7000))


def bounce_thud():
    return norm(thump(90, 40, 0.25) + 0.4 * np.pad(bp(rng.standard_normal(int(0.08 * SR)), 200, 1500) * env(int(0.08 * SR), 0.0005, 0.02), (0, int(0.17 * SR))))


def rattle(d=0.3):
    out = np.zeros(int(d * SR) + SR // 20)
    t = 0.0
    while t < d:
        n = bp(rng.standard_normal(int(0.01 * SR)), 1500, 6000) * env(int(0.01 * SR), 0.0002, 0.003)
        i = int(t * SR); out[i:i + len(n)] += n * rng.uniform(.4, 1)
        t += rng.uniform(0.012, 0.03)
    return norm(out)


def engine_idle(d, f0=48):
    t = t_(d)
    ph = 2 * np.pi * f0 * t + 0.6 * np.sin(2 * np.pi * 7 * t)
    x = 0.6 * (2 * ((ph / (2 * np.pi)) % 1) - 1) + 0.4 * np.sin(2 * ph)
    x = lp(x, 500) + lp(rng.standard_normal(len(t)), 300) * 0.4
    return norm(x * (0.85 + 0.15 * np.sin(2 * np.pi * 1.3 * t)))


def music_bed(sections, final_chord_at=None):
    """sections: lista de (f0, f1, modo). Devuelve un arreglo estéreo de N muestras."""
    Mb = Bus()
    for f0, f1, mode in sections:
        section(sec(f0), sec(f1), mode, Mb)
    if final_chord_at is not None:
        for k, n in enumerate(['C4', 'E4', 'G4', 'C5']):
            Mb.add(tone(hz(n), 1.0, 'square', 0.25, dec=0.5), sec(final_chord_at) + k * 0.04, -20, pan=(k - 1.5) * 0.3)
    return Mb.out()


def write(sfx, mus, prefix=''):
    wavfile.write(prefix + 'sfx.wav', SR, (norm(sfx, 0.89)).astype(np.float32))
    wavfile.write(prefix + 'music.wav', SR, (norm(mus, 0.7)).astype(np.float32))
