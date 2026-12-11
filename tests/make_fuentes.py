"""Fuentes para escuchar las tandas de presets (tests/signals/f_*.wav), con las muestras secas de Nube Sampler.
Beat trap a 140 BPM: 4 compases + un golpe final + 3 s de silencio para oír la cola. Partes separadas (snare, hats,
kick, 808) y los "fondos" (el resto del beat, que en el demo suena seco en otra pista). Todas con la misma escala.
Uso: python tests/make_fuentes.py   (numpy, scipy, soundfile)"""
import pathlib
import numpy as np, soundfile as sf, scipy.signal as sg

SR = 48000
LIB = pathlib.Path.home() / "Music/NubeSampler/samples/Nube"
OUT = pathlib.Path(__file__).parent / "signals"
STEP = 60 / 140 / 4                       # semicorchea
N = int((4 * 16 * STEP + 16 * STEP + 3) * SR)


def smp(name):
    x, sr = sf.read(LIB / f"{name}.wav", always_2d=True); assert sr == SR
    return x


def pitch(x, st):
    return sg.resample(x, int(len(x) / 2 ** (st / 12)), axis=0) if st else x


def put(buf, x, step, g=1.0, length=None):
    i = int(round(step * STEP * SR))
    if length is not None:                                   # corta (808 monofónico) con 5 ms de salida
        n = min(len(x), int(length * STEP * SR)); x = x[:n].copy(); f = min(n, int(0.005 * SR))
        x[n - f:] *= np.linspace(1, 0, f)[:, None]
    n = min(len(x), len(buf) - i); buf[i:i + n] += g * x[:n]


kick, snare, clap, hat, rim, b808 = (smp(n) for n in ("Bateria - Kick", "Bateria - Snare", "Bateria - Clap",
                                                     "Bateria - Hat cerrado", "Bateria - Rim", "Bajo - 808 C2"))
P = {k: np.zeros((N, 2)) for k in ("kick", "snare", "hats", "b808")}
KICK = [0, 3, 10]
NOTES = [0, 0, 3, -2]                                         # Do, Do, Mib, Sib (semitonos sobre C2)
for bar in range(4):
    o = bar * 16
    for k in KICK + ([14] if bar % 2 else []):
        put(P["kick"], kick, o + k)
    put(P["snare"], snare, o + 8); put(P["snare"], clap, o + 8, 0.8)
    for s in range(0, 16, 2):
        put(P["hats"], hat, o + s, 0.55 if s % 4 else 0.7)
    if bar % 2:                                               # redoble de hats al final de los compases pares
        for s in (13, 15): put(P["hats"], hat, o + s, 0.45)
        put(P["snare"], rim, o + 15, 0.5)
    ks = KICK + ([14] if bar % 2 else [])
    for j, k in enumerate(ks):
        nxt = ks[j + 1] if j + 1 < len(ks) else 16
        put(P["b808"], pitch(b808, NOTES[bar]), o + k, 0.9, length=nxt - k)
# golpe final: todo junto una vez
put(P["kick"], kick, 64); put(P["snare"], snare, 64); put(P["snare"], clap, 64, 0.8); put(P["hats"], hat, 64, 0.7)
put(P["b808"], b808, 64, 0.9)

# balance de mezcla trap por pico de cada parte (las muestras vienen a niveles muy distintos: sin esto el 808 tapa la
# cola de la snare: el 808 sostenido la enmascara)
for name, pk in (("kick", -3), ("snare", -2), ("hats", -14), ("b808", -9)):
    P[name] *= 10 ** (pk / 20) / np.abs(P[name]).max()
mix = sum(P.values()); k = 10 ** (-3 / 20) / np.abs(mix).max()
def save(name, x): sf.write(OUT / f"{name}.wav", (x * k).astype(np.float32), SR, subtype="FLOAT")
save("f_beat", mix)
for name, x in P.items():
    save(f"f_{name}", x)
    save(f"f_sin_{name}", mix - x)                            # fondo: el beat sin esa parte
print("ok", sorted(p.name for p in OUT.glob("f_*.wav")))
