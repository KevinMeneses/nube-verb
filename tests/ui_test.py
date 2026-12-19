"""Pruebas de la interfaz con el mouse. Correr con tests/ui_run.sh (REAPER propio; mueve el mouse de verdad)."""
import sys, time, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from ui import *
fails = 0
def check(name, got, want):
    global fails
    ok = (want(got) if callable(want) else got == want); fails += not ok
    print(f"{'OK ' if ok else 'MAL'} {name:46s} {got!r}")
import re
def num(s):
    """primer número del valor formateado; los textos de 'apagado' (Apagado, solo lados...) cuentan como 0"""
    m = re.search(r"-?\d+(\.\d+)?", s or ""); return float(m.group()) if m else (0.0 if s else float("nan"))

front(); cc(f"c:{pt(500, 5)}")                            # foco en la ventana del FX
check("arranca con Voz hook - sala amplia (Sala)", param(1), "Sala")
cc(f"c:{pt(*MODE(0))}"); check("clic en Placa", param(1), "Placa")
cc(f"c:{pt(*MODE(5))}"); check("clic en Nube", param(1), "Nube")
d0 = num(param(5)); x, y = KNOB(2); drag(x, y, x, y - 60)
check("arrastrar Decay hacia arriba sube", num(param(5)), lambda v: v > d0 * 1.3)
cc(f"dc:{pt(x, y)}"); check("doble clic en Decay = 2 s", num(param(5)), 2.0)
x, y = KNOB(0); cc(f"m:{pt(x, y)}"); m0 = num(param(2)); wheel(5)
check("rueda sobre Mezcla sube", num(param(2)), lambda v: v > m0 + 1)
# TONO: Centro (después de Cruce agudo y Corte agudo hay 10 + 10 de separación)
cc(f"c:{pt(*TAB(0))}"); x, y = SMALL(7); x += 20; drag(x, y, x, y + 70)
check("pestaña Tono: Centro baja", num(param(33)), lambda v: v < 80)
cc(f"dc:{pt(x, y)}"); check("doble clic en Centro = 100 %", num(param(33)), 100.0)
cc(f"c:{pt(*TAB(1))}"); x, y = SMALL(0); drag(x, y, x, y - 70)
check("pestaña Dinámica: arrastrar Ducking", num(param(19)), lambda v: v > 3)
# MOVIMIENTO: Modulación, Velocidad, (+20) Crecimiento, (+20) Shimmer
cc(f"c:{pt(*TAB(2))}"); x, y = SMALL(2); x += 20; drag(x, y, x, y - 60)
check("pestaña Movimiento: Crecimiento sube", num(param(32)), lambda v: v > 50)
x, y = SMALL(3); x += 40; drag(x, y, x, y - 60)
check("pestaña Movimiento: Shimmer sube", num(param(24)), lambda v: v > 10)
# COLOR: EQ frecuencia, EQ ganancia, EQ Q, (+20) Chorus, Pegamento
cc(f"c:{pt(*TAB(3))}"); x, y = SMALL(1); drag(x, y, x, y + 50)
check("pestaña Color: EQ ganancia baja", num(param(35)), lambda v: v < -2)
x, y = SMALL(0); drag(x, y, x, y - 40)
check("pestaña Color: EQ frecuencia sube", num(param(34)), lambda v: v > 1500)
x, y = SMALL(3); x += 20; drag(x, y, x, y - 60)
check("pestaña Color: Chorus sube", num(param(37)), lambda v: v > 10)
x, y = SMALL(4); x += 20; drag(x, y, x, y - 60)
check("pestaña Color: Pegamento sube", num(param(38)), lambda v: v > 10)
cc(f"dc:{pt(x, y)}"); check("doble clic en Pegamento = apagado", num(param(38)), 0.0)
shot(OUT / "ui_color.png"); time.sleep(0.5); front(); cc(f"c:{pt(500, 5)}")
cc(f"c:{pt(*FREEZE)}"); check("Freeze encendido", param(27), "Encendido")
cc(f"c:{pt(*FREEZE)}"); check("Freeze apagado", param(27), "Apagado")
cc(f"c:{pt(*SYNC)}"); check("Pre-delay a tempo = 1/16", param(4), "1/16")
cc(f"c:{pt(*SYNC)}"); check("Pre-delay a tempo apagado", param(4), "Apagado")
# Uso: menú → Paralelo (tercera opción)
cc(f"c:{pt(*USO)}"); time.sleep(0.6); cc("kp:arrow-down", "kp:arrow-down", "kp:arrow-down", "kp:return")
check("menú Uso → Paralelo", param(28), lambda v: v.startswith("Paralelo"))
cc(f"c:{pt(*USO)}"); time.sleep(0.6); cc("kp:arrow-down", "kp:return")
check("menú Uso → Inserto", param(28), lambda v: v.startswith("Inserto"))
# curva de decay: punto de medios (en x = sqrt(cruce grave * cruce agudo)) hacia arriba
cc(f"dc:{pt(*KNOB(2))}")                                 # decay = 2 s
dx0, dw = 1000 - 14 - 96 - 16 - 341.88, 341.88   # dw = min(dh*1.25, (1000-96-90)*0.42) con dh = 314
f2x = lambda f: dx0 + dw * math.log(f / 20) / math.log(1000)
r2y = lambda r: 54 + 20 + (314 - 38) * (1 - math.log(r / 0.1) / math.log(300))
fl, fh = num(param(13)), float(param(15).split()[0]) * (1000 if "k" in param(15) else 1)
xm, ym = f2x(math.sqrt(fl * fh)), r2y(2.0)
drag(xm, ym, xm, ym - 40); check("punto medios arriba = más decay", num(param(5)), lambda v: v > 3)
xh, yh = f2x(fh), r2y(num(param(5)) * num(param(14).replace("x", "")))
drag(xh, yh, xh - 40, yh + 30); check("punto agudos: cruce agudo baja", param(15), lambda v: num(v) < fh * 0.9)
check("punto agudos: agudos x baja", num(param(14)), lambda v: v < 0.6)
# vista en vivo
cc(f"c:{pt(40 + (1000 - 14 - 96 - 16 - 341.88 - 16 - 40) - 8 - 128 + 31 + 66, 54 + 11)}"); time.sleep(1.5)
shot(OUT / "ui_envivo.png")
# presets: menú por categoría y flechas
cc(f"c:{pt(*PRESETS)}"); time.sleep(0.6); cc("kp:arrow-down", "kp:arrow-right", "kp:return")
check("menú Presets → Voz → Voz rap - placa corta", (param(1), param(2)), ("Placa", "15.0"))
cc(f"c:{pt(*NEXT)}"); check("flecha > → Voz trap - placa oscura", param(19), lambda v: num(v) > 0)
cc(f"c:{pt(*PREV)}"); cc(f"c:{pt(*PREV)}")
check("flecha < dos veces → Por defecto (Sala 25 %)", (param(1), param(2)), ("Sala", "25.0"))
print("FALLAS:", fails)
sys.exit(1 if fails else 0)
