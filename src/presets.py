"""Biblioteca de presets de Nube Verb: la única fuente. tools/build.py genera con esto preset_name(), load_preset(),
el menú por categorías y la lista del slider "Cargar preset".
Cada preset: P(nombre, parámetro=valor...) en las unidades de la interfaz (ms, s, Hz, %, dB). Lo que no aparece queda
en DEF. Uso (envio) y Calidad no están en DEF: un preset no los cambia salvo que lo diga (envio=1).
El orden de la lista es el del menú; el número de un preset no se guarda en ningún lado (el slider vuelve a 0).
Los nombres no llevan tildes ni comas (van en la lista del slider)."""

PLACA, CUARTO, CAMARA, SALA, CATEDRAL, NUBE = range(6)
MODERNA, E80, E70 = 0, 1, 2

ALIAS = dict(
    esp=1, mix=2, pre=3, presync=4, decay=5, size=6, diff=7, er=8, width=9, mod=10, modhz=11,
    lowx=12, lowf=13, highx=14, highf=15, lc=16, hc=17, deess=18, duck=19, duckrel=20, duckthr=21,
    gate=22, hold=23, shim=24, shimint=25, era=26, freeze=27, envio=28, uso=28, out=29,
    grow=32, center=33, eqf=34, eqg=35, eqq=36, chorus=37, glue=38,   # 1.2: crecimiento (ms), centro de la reverb (%)
)
# lo que load_preset pone antes de cada preset
DEF = {1: 3, 2: 25, 3: 20, 4: 0, 5: 2, 6: 50, 7: 80, 8: 50, 9: 100, 10: 30, 11: 0.6, 12: 1, 13: 250, 14: 0.5, 15: 4000, 16: 20, 17: 20000, 18: 0, 19: 0, 20: 300, 21: -30, 22: -80, 23: 200, 24: 0, 25: 0, 26: 0, 27: 0, 29: 0, 32: 0, 33: 100, 34: 1000, 35: 0, 36: 1, 37: 0, 38: 0}


def P(name, **kw):
    return (name, {ALIAS[k]: v for k, v in kw.items()})


LIB = [
    ('Voz', [
        P('Voz rap - placa corta', esp=PLACA, mix=15, pre=25, decay=0.9, size=40, diff=85, er=20, lowx=0.7, lowf=300, highf=5000, lc=250, hc=9000, deess=6, duck=6, duckrel=250),
        P('Voz trap - placa oscura con ducking', esp=PLACA, mix=18, pre=30, decay=1.4, size=45, diff=85, er=20, width=110, lowx=0.6, lowf=300, highx=0.4, highf=3500, lc=250, hc=7000, deess=6, duck=8),
        P('Voz drill - cuarto seco', esp=CUARTO, mix=12, pre=10, decay=0.5, size=35, diff=70, er=70, lowx=0.7, lowf=300, highx=0.6, highf=5000, lc=250, hc=9000, deess=4),
        P('Voz hook - sala amplia', mix=20, pre=60, decay=2.2, size=55, er=40, width=120, lowx=0.6, lowf=350, highx=0.55, highf=5000, lc=200, hc=10000, deess=6, duck=8, duckrel=400, duckthr=-28),
        P('Voz R&B - sala sedosa', mix=22, pre=45, decay=2.6, size=60, diff=85, er=30, width=130, lowx=0.7, lowf=300, highf=4500, lc=200, hc=9000, deess=6, duck=5),
        P('Voz chill - Nube oscura', esp=NUBE, mix=22, pre=80, decay=3.5, size=60, diff=85, er=20, width=130, mod=50, lowx=0.7, highx=0.35, highf=3000, lc=250, hc=6000, deess=8, duck=6),
        P('Voz - ambiente corto', esp=CUARTO, mix=18, pre=0, decay=0.45, size=35, diff=70, er=80, width=110, highx=0.6, highf=5000, lc=200, hc=10000, deess=4),
        P('Voz Tonor - Reverb (Nube baja)', mix=100, pre=62, decay=0.42, size=35, diff=70, er=35, lowf=500, highx=0.75, lc=500, hc=6500, deess=6, envio=1, out=7),
        P('Voz - envio placa (100% humeda)', esp=PLACA, mix=100, pre=40, decay=1.6, diff=85, er=20, width=110, lowx=0.7, lowf=300, highf=5000, lc=300, hc=8000, deess=6, envio=1),
        P('Voz - envio sala (pre-delay 1/16)', mix=100, pre=0, presync=4, decay=2.2, size=55, er=35, width=120, lowx=0.6, lowf=350, highf=4500, lc=250, hc=8000, deess=6, envio=1),
        P('Coros - sala ancha atras', mix=35, pre=30, decay=3, size=65, diff=85, er=30, width=180, lowx=0.7, lowf=300, highx=0.45, lc=250, hc=8000, deess=6),
        # 1.2, tanda 1 (voz): grandes de una, con crecimiento, epocas y ducking
        P('Voz trap - placa moderna (1/16)', esp=PLACA, mix=16, pre=0, presync=4, decay=1.2, size=45, diff=88, er=15, width=120, mod=40, modhz=0.8, lowx=0.6, lowf=300, highx=0.55, highf=6000, lc=300, hc=8500, deess=8, duck=9, duckrel=300),
        P('Voz trap - Nube que florece', esp=NUBE, mix=18, pre=40, decay=2.8, size=60, diff=90, er=10, width=140, mod=55, modhz=0.5, lowx=0.6, lowf=300, highx=0.45, highf=4500, lc=280, hc=7000, deess=8, duck=10, duckrel=450, grow=250),
        P('Voz drill - placa oscura corta', esp=PLACA, mix=13, pre=15, decay=0.8, size=38, diff=85, er=20, width=110, mod=30, lowx=0.5, lowf=300, highx=0.35, highf=3500, lc=300, hc=5500, deess=6, duck=6, duckrel=200),
        P('Voz drill - cuarto 80s', esp=CUARTO, mix=14, pre=8, decay=0.6, size=40, diff=75, er=75, width=130, mod=35, lowx=0.6, highx=0.6, highf=5000, lc=250, hc=9000, deess=5, era=E80),
        P('Voz R&B - sala vintage 80s', esp=SALA, mix=20, pre=0, presync=7, decay=2.4, size=60, diff=85, er=25, width=150, mod=50, modhz=0.6, lowx=0.7, lowf=300, highx=0.5, highf=5000, lc=220, hc=9000, deess=7, duck=6, duckrel=500, era=E80),
        P('Voz R&B - placa 70s calida', esp=PLACA, mix=18, pre=35, decay=1.8, size=50, diff=80, er=15, width=125, mod=45, lowx=0.8, lowf=250, highx=0.45, highf=4000, lc=200, hc=8000, deess=6, duck=5, era=E70),
        P('Voz melodica - sala que crece', esp=SALA, mix=20, pre=45, decay=3.2, size=65, diff=88, er=20, width=150, mod=45, lowx=0.6, lowf=300, highx=0.5, highf=4500, lc=250, hc=8000, deess=7, duck=8, duckrel=500, grow=400),
        P('Voz hook - doble ancho', esp=CAMARA, mix=18, pre=12, decay=0.9, size=45, diff=70, er=65, width=190, mod=40, modhz=1.2, lowx=0.6, highx=0.6, highf=5000, lc=300, hc=10000, deess=6),
        P('Voz - aire brillante', esp=PLACA, mix=14, pre=20, decay=1.5, size=45, diff=92, er=0, width=150, mod=30, lowx=0.4, highx=1.2, highf=6000, lc=1000, hc=20000, deess=10, duck=6),
        P('Voz - final de frase (cola gigante)', esp=CATEDRAL, mix=26, pre=60, decay=6, size=75, diff=90, er=15, width=160, mod=50, lowx=0.6, lowf=300, highx=0.4, highf=4000, lc=300, hc=7000, deess=8, duck=16, duckthr=-35, duckrel=700, grow=300),
        P('Voz susurro - cuarto intimo', esp=CUARTO, mix=14, pre=0, decay=0.35, size=30, diff=70, er=85, width=110, mod=20, lowx=0.6, highx=0.7, highf=6000, lc=250, hc=11000, deess=5),
        P('Voz lo-fi - cuarto 70s', esp=CUARTO, mix=22, pre=10, decay=1.1, size=45, diff=60, er=55, width=90, mod=50, modhz=0.4, lowx=0.8, highx=0.35, highf=3000, lc=250, hc=4500, deess=4, era=E70),
        P('Voz shimmer - hook celestial', esp=NUBE, mix=18, pre=50, decay=4, size=70, diff=90, er=10, width=160, mod=55, lowx=0.6, lowf=300, highx=0.55, lc=300, hc=9000, deess=9, duck=10, duckrel=500, shim=22, grow=200),
        P('Voz - catedral con ducking (intro)', esp=CATEDRAL, mix=28, pre=80, decay=5, size=70, diff=85, er=25, width=150, mod=40, lowx=0.8, highx=0.4, highf=4000, lc=250, hc=7500, deess=8, duck=12, duckrel=600),
        P('Voz - envio hall (bus)', esp=SALA, mix=100, pre=0, presync=4, decay=2.5, size=60, diff=88, er=25, width=140, mod=45, lowx=0.6, lowf=300, highx=0.5, highf=4500, lc=300, hc=7500, deess=8, duck=10, duckrel=450, envio=1),
    ]),
    ('Bateria y bajos', [
        P('Snare / clap - placa brillante', esp=PLACA, mix=22, pre=10, decay=1.3, size=45, diff=90, er=10, highx=0.8, highf=6000, lc=300),
        P('Snare 80s con gate', mix=30, pre=5, decay=3, size=60, diff=90, er=40, width=140, highx=0.6, highf=5000, lc=200, gate=-30, hold=280, era=1),
        P('Bateria - cuarto', esp=CUARTO, mix=20, pre=0, decay=0.6, size=45, diff=75, er=70, lowx=0.6, highx=0.6, highf=5000, lc=150, hc=12000),
        P('Kick - cuarto chico', esp=CUARTO, mix=10, pre=0, decay=0.3, size=25, diff=70, er=80, width=80, lowx=0.5, highx=0.6, highf=5000, lc=200, hc=10000),
        P('Hi-hats - aire', esp=PLACA, mix=12, pre=15, decay=0.8, size=40, diff=90, er=10, width=140, highx=0.7, highf=6000, lc=1500),
        P('808 / bajo - solo un toque arriba', esp=CUARTO, mix=8, pre=0, decay=0.4, size=30, diff=70, er=60, width=60, lowx=0.5, lc=300, hc=5000),
        # 1.2, tanda 2 (bateria y bajos)
        P('Snare trap - placa corta brillante', esp=PLACA, mix=20, pre=0, decay=0.9, size=42, diff=92, er=10, width=140, mod=25, lowx=0.6, highx=0.9, highf=7000, lc=400, hc=13000),
        P('Clap trap - sala ancha (1/16)', esp=SALA, mix=18, pre=0, presync=4, decay=1.6, size=55, diff=88, er=25, width=170, mod=35, lowx=0.5, lowf=300, highx=0.6, highf=6000, lc=350, hc=10000),
        P('Snare drill - cuarto oscuro 80s', esp=CUARTO, mix=22, pre=5, decay=0.7, size=45, diff=75, er=70, width=130, lowx=0.6, highx=0.4, highf=3500, lc=250, hc=7000, era=E80),
        P('Snare 80s - placa con gate corto', esp=PLACA, mix=30, pre=0, decay=2.5, size=55, diff=92, er=20, width=150, highx=0.7, highf=6000, lc=250, hc=12000, gate=-30, hold=160, era=E80),
        P('Snare - efecto reversa (crecimiento)', esp=SALA, mix=32, pre=0, decay=1.8, size=60, diff=92, er=0, width=160, mod=30, lowx=0.5, lowf=300, highx=0.6, highf=5000, lc=300, hc=10000, gate=-30, hold=330, grow=300),
        P('Clap - Nube que florece', esp=NUBE, mix=22, pre=10, decay=2.6, size=65, diff=92, er=10, width=170, mod=55, lowx=0.5, lowf=300, highx=0.5, highf=5000, lc=350, hc=9000, grow=180),
        P('Snare / rim - camara 60s', esp=CAMARA, mix=24, pre=8, decay=1.1, size=50, diff=80, er=45, width=120, mod=25, lowx=0.6, highx=0.55, highf=5000, lc=250, hc=9000, era=E70),
        P('Hi-hats - brillo corto', esp=PLACA, mix=14, pre=0, decay=0.5, size=35, diff=92, er=10, width=180, highx=1, highf=8000, lc=1000, hc=20000),
        P('Hi-hats - Nube lejana', esp=NUBE, mix=18, pre=30, decay=3, size=70, diff=92, er=0, width=190, mod=60, modhz=0.4, highx=0.7, highf=6000, lc=1000, hc=12000),
        P('Bateria - cuarto de estudio (bus)', esp=CUARTO, mix=15, pre=0, decay=0.5, size=45, diff=75, er=80, width=130, lowx=0.6, highx=0.65, highf=6000, lc=200, hc=12000),
        P('Bateria - camara 70s (bus)', esp=CAMARA, mix=18, pre=5, decay=1.1, size=50, diff=78, er=50, width=120, mod=30, lowx=0.6, highx=0.5, highf=5000, lc=220, hc=9000, era=E70),
        P('Bateria - lo-fi boom bap (bus)', esp=CUARTO, mix=22, pre=0, decay=0.8, size=40, diff=60, er=65, width=90, mod=40, modhz=0.5, lowx=0.7, highx=0.35, highf=3000, lc=200, hc=5000, era=E70),
        P('Kick - cola corta oscura (gate)', esp=PLACA, mix=12, pre=0, decay=0.7, size=40, diff=85, er=20, width=80, lowx=0.6, highx=0.3, highf=2500, lc=120, hc=3500, gate=-30, hold=120),
        P('808 - aire arriba (sin barro)', esp=PLACA, mix=12, pre=10, decay=0.8, size=40, diff=90, er=10, width=150, mod=30, lowx=0.3, highx=0.8, highf=5000, lc=500, hc=7000),
        P('808 - cola de transicion (ducking)', esp=SALA, mix=18, pre=20, decay=3, size=60, diff=88, er=15, width=150, mod=40, lowx=0.4, lowf=300, highx=0.5, highf=4000, lc=400, hc=6000, duck=14, duckthr=-35, duckrel=500),
    ]),
    ('Instrumentos', [
        P('Rhodes / keys - camara', esp=CAMARA, decay=1.6, er=45, width=120, lc=180),
        P('Plucks / campanas - camara brillante', esp=CAMARA, pre=25, decay=1.8, diff=85, er=30, width=130, highx=0.6, highf=5000, lc=250),
        P('Guitarra / arpegios 70s', esp=PLACA, pre=30, decay=2.2, er=20, width=120, mod=45, lc=200, era=2),
        P('Lo-fi - cuarto viejo (70s)', esp=CUARTO, pre=10, decay=1, size=40, diff=60, er=60, width=90, highx=0.4, highf=3000, lc=200, hc=6000, era=2),
        # 1.2, tanda 3 (instrumentos)
        P('Rhodes - placa 70s (soul)', esp=PLACA, mix=22, pre=20, decay=1.8, size=50, diff=80, er=15, width=140, mod=45, modhz=0.5, lowx=0.8, highx=0.45, highf=4000, lc=180, hc=8000, era=E70),
        P('Keys - sala R&B lujosa', esp=SALA, mix=22, pre=30, decay=2.4, size=60, diff=88, er=25, width=160, mod=50, modhz=0.6, lowx=0.7, lowf=300, highx=0.5, highf=5000, lc=200, hc=10000),
        P('Keys - camara vintage 80s', esp=CAMARA, mix=20, pre=15, decay=1.4, size=50, diff=82, er=45, width=130, mod=35, lowx=0.7, highx=0.55, highf=5000, lc=200, hc=10000, era=E80),
        P('Keys - Nube que florece (chill)', esp=NUBE, mix=25, pre=20, decay=4, size=70, diff=92, er=10, width=170, mod=60, modhz=0.4, lowx=0.6, lowf=300, highx=0.45, highf=4500, lc=250, hc=8000, grow=300),
        P('Piano lo-fi - cuarto oscuro', esp=CUARTO, mix=24, pre=5, decay=0.9, size=42, diff=65, er=60, width=100, mod=45, modhz=0.5, lowx=0.8, highx=0.35, highf=3000, lc=180, hc=4500, era=E70),
        P('Keys - shimmer suave (intro)', esp=NUBE, mix=25, pre=40, decay=5, size=75, diff=92, er=10, width=170, mod=55, lowx=0.6, lowf=300, highx=0.55, lc=300, hc=10000, shim=15, grow=150),
        P('Guitarra - placa 70s (resorte)', esp=PLACA, mix=25, pre=10, decay=2, size=40, diff=55, er=10, width=110, mod=50, modhz=0.8, lowx=0.6, lowf=300, highx=0.5, highf=4000, lc=250, hc=7000, era=E70),
        P('Guitarra - sala ancha', esp=SALA, mix=22, pre=35, decay=2.2, size=60, diff=85, er=30, width=170, mod=40, lowx=0.7, lowf=300, highx=0.5, highf=5000, lc=200, hc=10000),
        P('Guitarra - cuarto intimo (acustica)', esp=CUARTO, mix=18, pre=5, decay=0.6, size=40, diff=72, er=70, width=130, mod=20, lowx=0.7, highx=0.65, highf=6000, lc=150, hc=12000),
        P('Guitarra - ambiente que crece', esp=NUBE, mix=30, pre=30, decay=5, size=75, diff=92, er=10, width=180, mod=60, modhz=0.35, lowx=0.6, lowf=300, highx=0.5, highf=4500, lc=250, hc=9000, grow=450),
        P('Kalimba - camara brillante', esp=CAMARA, mix=24, pre=15, decay=1.6, size=50, diff=85, er=35, width=140, mod=30, lowx=0.7, highx=0.9, highf=6000, lc=250, hc=14000),
        P('Plucks - placa ancha (1/16)', esp=PLACA, mix=20, pre=0, presync=4, decay=1.4, size=45, diff=90, er=10, width=180, mod=40, lowx=0.6, highx=0.6, highf=5500, lc=300, hc=11000),
        P('Plucks - Nube lejana (1/8)', esp=NUBE, mix=28, pre=0, presync=7, decay=3.5, size=70, diff=92, er=0, width=180, mod=55, lowx=0.6, lowf=300, highx=0.5, highf=4500, lc=300, hc=9000),
        P('Campanas - catedral', esp=CATEDRAL, mix=26, pre=40, decay=5, size=70, diff=88, er=30, width=160, mod=40, lowx=0.8, highx=0.5, highf=4500, lc=250, hc=10000),
        P('Melodia trap - sala oscura (ducking)', esp=SALA, mix=24, pre=20, decay=2.5, size=60, diff=88, er=20, width=160, mod=45, lowx=0.6, lowf=300, highx=0.4, highf=3500, lc=280, hc=6000, duck=10, duckrel=400),
    ]),
    # 1.2, tanda 5: reverbs cortas con el método de la masterclass de reverbs cortas de Ruslan Slatin: todas en
    # Paralelo (la seca queda entera, compatible con mono), graves cortados, EQ de entrada contra resonancias o para
    # dar color, chorus sobre la reverb para anchura. Centro 0 = solo lados: en mono la reverb desaparece.
    # Salida en 0: en Paralelo la Salida también mueve la seca.
    ('Cortas (profundidad y anchura)', [
        P('Master - ambiencia oscura filtrada', esp=CUARTO, uso=2, mix=6, pre=0, decay=0.4, size=30, diff=80, er=80, width=110, mod=20, lowx=0.6, highx=0.4, highf=3500, lc=300, hc=4500),
        P('Master - pegamento sutil', esp=CAMARA, uso=2, mix=5, pre=15, decay=0.3, size=25, diff=80, er=70, width=110, mod=15, lowx=0.6, highx=0.6, highf=5000, lc=350, hc=9000),
        P('Master - microsala de anchura (solo lados)', esp=CUARTO, uso=2, mix=8, pre=0, decay=0.1, size=0, diff=80, er=100, width=150, mod=0, lowx=0.5, lc=300, hc=12000, center=0),
        P('Master - aire corto', esp=PLACA, uso=2, mix=4, pre=10, decay=0.35, size=20, diff=90, er=30, width=130, mod=20, lowx=0.5, highx=1, highf=6000, lc=1000, hc=20000),
        P('Voz - microsala de profundidad', esp=CUARTO, uso=2, mix=14, pre=0, decay=0.2, size=10, diff=80, er=90, width=120, mod=15, lowx=0.5, highx=0.6, highf=5000, lc=250, hc=9000, deess=8),
        P('Voz - anchura transparente (solo lados)', esp=CUARTO, uso=2, mix=12, pre=0, decay=0.1, size=0, diff=80, er=100, width=160, mod=0, lowx=0.5, lc=300, hc=12000, deess=6, center=0, chorus=25),
        P('Bateria - sala corta sin resonancia', esp=CUARTO, uso=2, mix=16, pre=0, decay=0.4, size=40, diff=78, er=85, width=130, mod=10, lowx=0.5, highx=0.6, highf=5000, lc=200, hc=9000, eqf=900, eqg=-6, eqq=1.5),
        P('Bateria - microsala de pegamento', esp=CAMARA, uso=2, mix=10, pre=0, decay=0.2, size=15, diff=80, er=90, width=120, mod=0, lowx=0.5, highx=0.7, highf=6000, lc=250, hc=11000),
        P('Hats - anchura sin perder ataque', esp=CAMARA, uso=2, mix=22, pre=0, decay=0.15, size=5, diff=85, er=100, width=180, mod=0, lowx=0.5, lc=2000, hc=16000, center=20, chorus=35),
        P('808 - anchura sin perder graves', esp=CUARTO, uso=2, mix=40, pre=0, decay=0.15, size=5, diff=80, er=100, width=160, mod=0, lowx=0.5, lc=180, hc=8000, center=25),
        P('Clap y snare - brillo que rellena', esp=PLACA, uso=2, mix=20, pre=0, decay=0.2, size=10, diff=90, er=60, width=140, mod=10, lowx=0.5, highx=1, highf=6000, lc=1500, hc=18000, eqf=6000, eqg=6, eqq=0.7),
        P('Snare - cuerpo calido', esp=CUARTO, uso=2, mix=18, pre=0, decay=0.25, size=20, diff=80, er=85, width=120, mod=10, lowx=0.7, highx=0.5, highf=4000, lc=120, hc=5000, eqf=250, eqg=5, eqq=0.8),
        P('Synths - anchura sin barro (solo lados)', esp=CAMARA, uso=2, mix=15, pre=0, decay=0.15, size=5, diff=80, er=100, width=170, mod=0, lowx=0.5, lc=300, hc=12000, center=0, chorus=30),
        P('Synths y pads - corta con chorus', esp=SALA, uso=2, mix=16, pre=10, decay=0.5, size=20, diff=85, er=60, width=150, mod=20, lowx=0.5, highx=0.55, highf=5000, lc=250, hc=8000, chorus=60),
        P('Synths y pads - capas pegadas', esp=SALA, uso=2, mix=18, pre=10, decay=0.5, size=20, diff=85, er=60, width=150, mod=20, lowx=0.5, highx=0.55, highf=5000, lc=250, hc=8000, chorus=60, glue=35),
        P('Bateria - sala pegada', esp=CUARTO, uso=2, mix=16, pre=0, decay=0.4, size=40, diff=78, er=85, width=130, mod=10, lowx=0.5, highx=0.6, highf=5000, lc=200, hc=9000, eqf=900, eqg=-6, eqq=1.5, glue=30),
        P('Keys - cuarto chico de estudio', esp=CUARTO, uso=2, mix=12, pre=0, decay=0.3, size=25, diff=78, er=80, width=120, mod=15, lowx=0.6, highx=0.65, highf=6000, lc=200, hc=11000),
        P('Guitarra y coros - doble corto (lados)', esp=PLACA, uso=2, mix=14, pre=0, decay=0.25, size=10, diff=85, er=60, width=180, mod=20, lowx=0.5, highx=0.7, highf=6000, lc=300, hc=12000, center=20, chorus=45),
    ]),
    ('Ambientes y efectos', [
        P('Pads infinitos (Nube)', esp=NUBE, mix=40, pre=40, decay=12, size=80, diff=90, er=10, width=150, mod=60, modhz=0.3, highx=0.4, lc=200),
        P('Shimmer celestial', esp=NUBE, mix=35, pre=50, decay=8, size=75, diff=90, er=10, width=150, mod=50, highx=0.6, lc=250, shim=45),
        P('Shimmer octava + quinta', esp=NUBE, mix=35, pre=50, decay=9, size=80, diff=90, er=10, width=150, mod=50, highx=0.6, lc=300, shim=40, shimint=3),
        P('Catedral', esp=CATEDRAL, mix=30, pre=30, decay=6, size=60, width=120, lowx=1.2, highx=0.45),
        P('Cine - catedral oscura', esp=CATEDRAL, mix=35, pre=60, decay=8, size=80, diff=85, er=30, width=150, mod=40, lowx=1.2, highx=0.3, highf=2500, lc=100, hc=7000),
        # 1.2, tanda 4 (ambientes y pads): crecimiento, shimmer y colas enormes
        P('Pad - Nube infinita que crece', esp=NUBE, mix=40, pre=40, decay=12, size=85, diff=92, er=0, width=180, mod=65, modhz=0.25, lowx=0.7, lowf=300, highx=0.45, highf=4500, lc=200, hc=10000, grow=800),
        P('Pad - hall enorme 80s', esp=SALA, mix=35, pre=50, decay=6, size=90, diff=90, er=25, width=170, mod=50, modhz=0.5, lowx=0.8, highx=0.5, highf=5000, lc=180, hc=11000, era=E80),
        P('Pad - catedral luminosa', esp=CATEDRAL, mix=35, pre=40, decay=8, size=80, diff=88, er=30, width=170, mod=40, lowx=0.9, highx=0.8, highf=6000, lc=150, hc=16000),
        P('Pad - shimmer octava que florece', esp=NUBE, mix=35, pre=50, decay=10, size=80, diff=92, er=0, width=180, mod=55, lowx=0.6, lowf=300, highx=0.6, lc=300, hc=12000, shim=35, grow=500),
        P('Pad - shimmer quinta oscura', esp=NUBE, mix=35, pre=40, decay=9, size=80, diff=92, er=0, width=170, mod=50, lowx=0.7, highx=0.35, highf=3500, lc=250, hc=6000, shim=30, shimint=1),
        P('Ambiente - nube lenta', esp=NUBE, mix=45, pre=60, decay=15, size=90, diff=92, er=0, width=190, mod=80, modhz=0.15, lowx=0.7, lowf=300, highx=0.4, highf=4000, lc=200, hc=9000, grow=300),
        P('Ambiente - cinta vieja 70s', esp=NUBE, mix=38, pre=30, decay=6, size=70, diff=70, er=10, width=140, mod=70, modhz=0.3, lowx=0.8, highx=0.35, highf=3000, lc=200, hc=5000, era=E70),
        P('Ambiente - octava abajo (oscuro)', esp=CATEDRAL, mix=35, pre=40, decay=8, size=85, diff=88, er=10, width=160, mod=45, lowx=0.9, highx=0.35, highf=3000, lc=120, hc=5000, shim=30, shimint=5),
        P('Swell - golpe que florece (1 s)', esp=SALA, mix=55, out=2, pre=0, decay=4, size=70, diff=92, er=0, width=170, mod=45, lowx=0.7, lowf=300, highx=0.5, highf=4500, lc=200, hc=10000, grow=1000),
        P('Swell - reversa larga', esp=CATEDRAL, mix=55, out=2, pre=0, decay=3, size=75, diff=92, er=0, width=170, mod=40, lowx=0.6, lowf=300, highx=0.5, highf=4500, lc=250, hc=10000, gate=-35, hold=750, grow=700),
        P('Coros - catedral angelical', esp=CATEDRAL, mix=35, pre=50, decay=7, size=80, diff=88, er=25, width=170, mod=40, lowx=0.8, highx=0.7, highf=5000, lc=200, hc=13000, deess=6),
        P('Coros - Nube eterea ancha', esp=NUBE, mix=38, pre=40, decay=6, size=75, diff=92, er=0, width=200, mod=60, modhz=0.4, lowx=0.6, lowf=300, highx=0.55, highf=5000, lc=250, hc=11000, deess=6, grow=300),
        P('Cine - sala gigante que crece', esp=CATEDRAL, mix=35, pre=60, decay=10, size=100, diff=90, er=20, width=180, mod=45, lowx=1.3, highx=0.4, highf=3500, lc=60, hc=8000, grow=600),
        P('Texturas - placa infinita 80s', esp=PLACA, mix=35, pre=20, decay=12, size=70, diff=92, er=0, width=170, mod=60, modhz=0.4, lowx=0.7, highx=0.6, highf=5000, lc=200, hc=11000, era=E80),
        P('Ambiente - envio enorme (bus)', esp=NUBE, mix=100, pre=40, decay=8, size=85, diff=92, er=0, width=180, mod=60, modhz=0.3, lowx=0.6, lowf=300, highx=0.45, highf=4500, lc=250, hc=9000, grow=300, envio=1),
    ]),
    (None, [
        P('Por defecto'),
    ]),
]
