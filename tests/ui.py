"""Ayudante para probar la interfaz con cliclick (ventana del FX en su tamaño por defecto, 1000 x 640 de área gráfica).
Lo usa tests/ui_test.py, lanzado por tests/ui_run.sh: el REAPER es propio (-newinst) y responde los parámetros por
archivo (tests/ui_server.lua), así que nunca se habla con el REAPER del usuario."""
import subprocess, time, pathlib, re, os
_x, _y = (int(v) for v in os.environ.get("NUBE_WINPOS", "26,66").split(","))
WX, WY = _x, _y + 53            # esquina del área gráfica del FX (puntos), bajo la cabecera de REAPER
PID = os.environ.get("NUBE_PID", "")
WINID = os.environ.get("NUBE_WINID", "")
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "tests/out"
def pt(x, y): return f"{round(WX + x)},{round(WY + y)}"
def cc(*args): subprocess.run(["cliclick", "-w", "60", *args], check=True); time.sleep(0.4)
def wheel(n): subprocess.run(["swift", str(ROOT / "tests/scroll.swift"), str(n)], check=True); time.sleep(0.4)
def front():
    subprocess.run(["osascript", "-e", f'tell application "System Events" to set frontmost of (first process whose unix id is {PID}) to true'])
    time.sleep(0.6)
def shot(path):
    subprocess.run(["screencapture", "-x", "-o", f"-l{WINID}", str(path)], check=True); return path
def dump():
    p = OUT / "dump.txt"; p.unlink(missing_ok=True); (OUT / "dump_req").write_text("1")
    for _ in range(60):
        if p.exists() and "done" in p.read_text(): return p.read_text().replace("done\n", "")
        time.sleep(0.1)
    return "(sin respuesta)"
def param(n):
    """valor formateado del slider n (1..38)"""
    m = re.search(rf"^{n} .*? = (.*)$", dump(), re.M); return m.group(1) if m else None
def drag(x0, y0, x1, y1, steps=8):
    cc(f"dd:{pt(x0, y0)}")
    for k in range(1, steps + 1): cc(f"m:{pt(x0 + (x1 - x0) * k / steps, y0 + (y1 - y0) * k / steps)}")
    cc(f"du:{pt(x1, y1)}")
# layout (ventana 1000x640): py = 378, área de gráficas y = 54..368
PY = 378
MODE = lambda k: (14 + 58 + k * 84 + 40, PY + 20)
KNOB = lambda i: (56 + i * 86, PY + 92)
SMALL = lambda i: (176 + i * 72, PY + 190)      # perillas de las pestañas (sumar los saltos de cada pestaña)
TAB = lambda k: (70, PY + 155 + k * 21)
FREEZE = (1000 - 14 - 55, PY + 20)
SYNC = (1000 - 14 - 110 - 140 + 66, PY + 20)
PRESETS, PREV, NEXT, USO = (237, 22), (360, 22), (387, 22), (630, 22)
