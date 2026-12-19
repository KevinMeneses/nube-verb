<!-- en -->
# Nube Verb

A free algorithmic reverb for [REAPER](https://www.reaper.fm), written as a JSFX (macOS / Windows / Linux), part of the
[Nube plugins](https://github.com/KevinMeneses/nube-plugins).

![Nube Verb](docs/captura.png)

16-line feedback delay network, 6 spaces (Plate, Room, Chamber, Hall, Cathedral, Cloud), decay 0.1–20 s with low/high multipliers, tempo-synced pre-delay, size, diffusion, early reflections, modulation, bloom (the tail swells in), side-only reverb (mono-safe width), de-essing of the tail, ducking, gate, shimmer, freeze, vintage modes, a **parallel mode** (dry stays untouched, the knob only adds reverb), an **input EQ** bell, **reverb chorus** and **glue** (gentle tape-style saturation of dry + reverb together), and **105 presets** in categories, including 18 short reverbs for depth and width (master, vocals, drums, hats, 808, synths). ~4.8 % CPU.

**Install** — with [ReaPack](https://reapack.com): *Extensions → ReaPack → Import repositories*, paste
`https://github.com/KevinMeneses/nube-plugins/raw/main/index.xml`, then install **Nube Verb**. Or copy `nube_verb.jsfx`
into `REAPER/Effects/Nube Verb/` (on macOS `./install.sh` links it). It shows up as **JS: Nube Verb**. The interface is in Spanish.

**How it was made** — designed and built with [Claude Code](https://claude.com/claude-code). Since an AI can't
listen, every feature is verified by rendering test cases inside REAPER and comparing them with the theory
(`tests/run.sh`), plus mouse-driven UI tests (`tests/ui_test.py`).

**License** — GPL-3.0-or-later (see `LICENSE`).

---

## Español
Reverb para REAPER (JSFX, macOS/Windows/Linux), hermana de [Nube EQ](https://github.com/KevinMeneses/nube-eq) y [Nube Comp](https://github.com/KevinMeneses/nube-comp): fácil de
usar, con todo lo de una reverb de pago y seis espacios con carácter propio.

![Nube Verb](docs/captura.png)

- **6 espacios**:
  - **Placa** (estilo EMT 140): densa y brillante desde el primer instante. Voz de rap, snare, clap.
  - **Cuarto**: reflexiones tempranas marcadas y cola corta. Batería, guitarras, voces dobladas.
  - **Cámara** (cámara de eco de estudio): dura y pareja, medios presentes. Rhodes, keys, coros.
  - **Sala**: espaciosa y natural. Voces de hook, pads, envíos generales.
  - **Catedral**: enorme, reflexiones lejanas y cola que crece despacio.
  - **Nube**: espacio irreal, muy modulado y suave. Ambient, chill trap, pads.
- **Decay** de 0.1 a 20 s (RT60 real, medido) y **decay por frecuencia**: graves ×, agudos × y sus cruces, editables
  arrastrando los puntos de la curva.
- **Pre-delay** hasta 500 ms o **a tempo** (1/64 a 1/4, con tresillos y puntillos). **Tamaño**, **difusión**,
  **tempranas**, **ancho** (0–200 %), **modulación** con velocidad.
- **Cortes** grave y agudo de la reverb, y **anti-eses**: baja las s antes de que entren a la reverb (la señal seca no
  se toca).
- **Ducking**: la reverb baja mientras suena la voz y sube en los silencios. **Gate**: corta la cola con hold
  (snare de los 80).
- **Shimmer**: la cola vuelve a entrar subida de tono (+12, +7, +5, +19, +24 o −12).
- **Freeze**: congela la cola para siempre.
- **Crecimiento** (0–1000 ms): la cola entra de a poco y florece, como una ola (swells, golpes que crecen).
- **Centro de la reverb**: en 0 % la reverb suena solo en los lados. Abre el estéreo y al sumar en mono desaparece
  (anchura transparente, sin comb filtering).
- Pestaña **Color**: **EQ de entrada** (una campana sobre lo que entra a la reverb: baja lo que resuena feo o da color,
  la seca no se toca), **chorus** de la reverb (más ancha y gruesa) y **pegamento** (saturación suave tipo cinta de la
  seca y la reverb juntas, para que suenen como un solo sonido).
- **Época**: Moderna, 80s (más brillante, algo de grano) o 70s (oscura y cálida).
- **Uso**: Inserto (fundido seca/reverb), **Envío** (100 % húmeda, para una pista de retorno) o **Paralelo** (la seca
  queda entera y la perilla solo sube la reverb: como un envío, sin crear buses).
- **Calidad**: Alta (16 líneas) o Eco (8 líneas).
- Gráficas: **respuesta al impulso** (pre-delay, tempranas, cola, RT60, gate, freeze) o **en vivo** (entrada, reverb y
  ducking/gate), **curva de decay por frecuencia** con el espectro de la reverb detrás, medidores IN/REV/OUT.
- Ayuda en el pie de la ventana de todo lo que tienes bajo el mouse; cada espacio y cada pestaña traen su explicación.
- **105 presets** por categoría (Voz, Batería y bajos, Instrumentos, Cortas, Ambientes y efectos), con flechas para
  pasar al anterior y al siguiente.
- CPU: ~4.8 % de un núcleo por instancia (~7.4 % con todo encendido, incluidos crecimiento, EQ, chorus y pegamento;
  Eco ~5.5 %).

## Instalar

```sh
./install.sh
```

Crea un enlace en `~/Library/Application Support/REAPER/Effects/Nube Verb/`. En REAPER aparece como
**JS: Nube Verb** en el navegador de FX. Si cambias el código, vuelve a insertar el FX.

## Cómo se usa

| Acción | Cómo |
|---|---|
| Decay | Perilla, **arrastrar izquierda/derecha en la respuesta**, o arrastrar el punto del medio de la curva |
| Tamaño | Perilla o **arrastrar arriba/abajo en la respuesta** |
| Pre-delay | Perilla o **arrastrar la línea punteada** de la respuesta |
| Graves / agudos | Puntos de la curva: **izquierda/derecha = cruce**, **arriba/abajo = cuánto duran**; doble clic = valor por defecto |
| Perillas | Arrastra arriba/abajo o usa la rueda; **Shift** = fino; **doble clic** = valor por defecto |
| Presets | Menú de presets (por categoría), flechas **<** **>**, o clic derecho en las gráficas |
| Más controles | Pestañas **Tono**, **Dinámica**, **Movimiento** y **Color** (el punto indica que hay algo encendido) |
| Reiniciar máximos | Clic en los medidores |

### Reverb en envío (recomendado para voces)

1. Crea una pista de retorno con Nube Verb y pon **Uso = Envío** (o el preset *Voz Tonor - Reverb*).
2. Envía las voces a esa pista. Ajusta cuánta reverb lleva cada una con el nivel del envío.

## Presets

105 presets en cinco categorías (el menú abre submenús):

| Categoría | Qué hay |
|---|---|
| Voz (26) | Placas, cuartos y salas para rap, trap, drill, R&B, hooks, coros y susurros; envíos; la reverb de la voz de *Nube baja*; voces que florecen, shimmer y colas de final de frase |
| Batería y bajos (21) | Snare y clap (placas, gate 80s, reversa), kick, hi-hats, batería en bus (estudio, 70s, boom bap) y 808 con la reverb fuera de los graves |
| Instrumentos (19) | Rhodes y keys, piano lo-fi, guitarras, plucks, campanas, kalimba y melodías de trap |
| Cortas (18) | Reverbs de verdad cortas para profundidad, anchura y pegamento, todas en **Paralelo**: master (ambiencia filtrada, microsala solo lados, aire), voz, batería, hats y 808 (anchos sin perder ataque ni graves), clap y snare de color (la reverb como EQ), synths con chorus y pegamento |
| Ambientes y efectos (20) | Pads infinitos, shimmer, catedrales, swells con crecimiento, texturas de cine, coros etéreos y envíos enormes |

Las cortas siguen el método de las reverbs cortas de Ruslan Slatin (*Short Reverb Masterclass*): una reverb corta
propia por pista o grupo, en paralelo para no perder ataque ni compatibilidad con mono, graves cortados, EQ antes de
la reverb, chorus sobre la reverb y saturación de la seca + reverb juntas.

![Pestaña Color](docs/color.png)

## Estructura

- `src/nube_verb.template.jsfx`: el código (DSP + interfaz). **Editar este** y correr `python3 tools/build.py`.
- `nube_verb.jsfx`: generado. La red de 16 líneas y las tempranas van desenrolladas con variables sueltas
  (en EEL2 es ~2.5× más rápido que con arreglos).
- `src/presets.py`: los presets (una sola fuente; `build.py` genera el menú, la carga y la lista).
- `tests/run.sh`: renderiza ~155 casos en un REAPER propio (`-newinst`) y los compara con la teoría (165 chequeos,
  más que ningún render tenga NaN ni se dispare): mezcla y salida exactas, envío sin seca, RT60 (0.5/2/6 s, Eco, con
  modulación, los 6 espacios ±15 %), graves/agudos ×, pre-delay en ms y a tempo (±0.6 ms), ancho (mono exacto,
  correlación ~0), cortes, época, ducking (−12.0 dB), gate, shimmer arriba/abajo y que al máximo se apague,
  anti-eses (−10 dB en las s, 0 dB en vocales), freeze, crecimiento (máximo de la cola a tiempo, misma energía),
  microsalas (−40 dB en < 70 ms), centro 0 (mono = silencio), paralelo (seca exacta), EQ de entrada, chorus,
  pegamento y los 105 presets (los cortos, sin cola). `tests/dev.sh` corre todo contra una copia del worktree.
- `tests/ui_run.sh` (+ `ui_test.py`, `ui.py`, `ui_server.lua`, `scroll.swift`, `winid.swift`): pruebas de la
  interfaz con el mouse (`cliclick`, 28 chequeos: espacios, perillas, rueda, doble clic, las 4 pestañas con Centro,
  Crecimiento, EQ, Chorus y Pegamento, Freeze, pre-delay a tempo, menú Uso, curva de decay, menú de presets por
  categoría y flechas) en un REAPER propio que responde los parámetros por archivo. Mueve el mouse de verdad: no
  tocar la Mac mientras corre. `tests/reopen.sh` abre la demo; `tests/ui_close.lua` la cierra.
- `tests/perf.sh` (+ `perf.lua`): CPU en un REAPER propio. `tests/demo_presets.sh`: demos de presets con fuentes propias. `tests/demos.lua`: voz seca por 6 presets en `demos/`.
- `tests/compara_voz_tonor.lua` + `.py`: compara la cadena de reverb de voz original con Nube Verb (RT por octava,
  inicio, espectro, nivel).

## Detalles técnicos

- Red de retardos con realimentación (FDN) de 16 líneas (8 en Eco), matriz de Hadamard, un allpass dentro de cada
  línea (densidad) y modulación senoidal por línea con interpolación lineal (calculada cada 16 muestras e
  interpolada).
- Decay por frecuencia: en cada línea, estante grave y agudo de primer orden (TPT) con las ganancias exactas para el
  RT60 de graves, medios y agudos según el largo de esa línea (incluido su allpass). Freeze = ganancias 1 y entrada
  cerrada.
- Entrada: anti-eses (split Linkwitz-Riley de 4º orden en 4.5 kHz, detección relativa agudos/total, sin depender del
  nivel), saturación de época, pre-delay interpolado (sin clics al moverlo), 4 allpass de difusión por lado.
- Tempranas: 16 ecos por lado, tiempos y signos fijos por espacio, ventana según espacio y tamaño.
- Shimmer: pitch shifter de dos cabezas (ventana de 50 ms, fundido sin² + cos² = 1) sobre la cola, con pasa-altos
  150 Hz y pasa-bajos 7 kHz, normalizado para que al máximo la cola igual se apague (y con un limitador suave de
  seguridad).
- Mezcla de potencia constante (seca × cos, húmeda × sin): el volumen no cambia al mover la mezcla. En Paralelo la
  seca queda × 1 y la reverb sigue la misma curva.
- Crecimiento: 12 tomas por lado con ganancias crecientes antes de la difusión de entrada (energía normalizada).
- EQ de entrada: campana RBJ (biquad TDF-II) después del anti-eses. Chorus: dos retardos de 12 ± 4 ms a 0.8 Hz en
  cuadratura, solo sobre la reverb. Pegamento: tanh con algo de asimetría (armónicos pares), ganancia 1 en señal
  baja, mezclado en paralelo hasta 60 % y con bloqueo de DC.
- La modulación, el shimmer y el chorus arrancan en la misma fase al dar play: dos renders iguales salen idénticos.
- Medido contra ReaVerbate: colas igual de densas (curtosis ≈ 3 desde 50–80 ms) y con coloración parecida o menor
  (desviación del espectro de la cola 5.7–6.6 dB vs 6.3; Cuarto/Placa sin modulación ~7.5).
- Trampas de EEL2 (las mismas del EQ y el Comp): variables sin distinción de mayúsculas, nada de notación
  científica, las funciones se definen antes de usarse (si no, REAPER deja pasar el audio sin procesar), y la
  interfaz corre en otro hilo: la interfaz pide recalcular con `upd = 1` y el audio lo hace en `@block`.

Nota sobre las pruebas: necesitan REAPER y Python con numpy, scipy y soundfile (`NUBE_PY=/ruta/a/python tests/run.sh`). Los casos con voz o música real usan grabaciones propias que no están en el repo (`tests/signals/`); sin ellas esos casos no se pueden correr.
