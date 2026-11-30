# HERRAMIENTAS Y SKILLS para animar Reels

Todo vive en el repo `carlosfuentes20002000-alt/red-vecinal-skills` (rama `main`). Si el proyecto nuevo tiene ese repo conectado, las skills se cargan solas desde `.claude/skills/` y los plugins desde `.claude/settings.json`. No hace falta instalar nada skill por skill.

## A. Imprescindibles (ya están en el repo)
| Skill / herramienta | Para qué en animación | Dónde |
|---|---|---|
| `motionmaxxing` | Motor principal: runtime GSAP local, `render.mjs`, `look.py` (revisión), `lint.mjs`, `mix.py` (mezcla de audio), `voice.py` | `.claude/skills/motionmaxxing/` (Node 22+, Chrome, ffmpeg) |
| `brand-intake` | Genera `brand.md` y `MOTION.md` con la paleta y las reglas de movimiento. **Correrlo una vez al inicio** del proyecto nuevo | `.claude/skills/brand-intake/` |
| `motion-brief-writer` | Convierte una idea en un brief preciso (sin inventar cifras) | `.claude/skills/` |
| `reel-export` | Contrato final: 1080×1920, zona segura, H.264, revisión con ffprobe | `.claude/skills/` |
| HyperFrames (plugin) | Reels desde HTML con CLI, subtítulos, overlays y bloques | `.claude/settings.json` (`hyperframes@hyperframes`, de `heygen-com/hyperframes`, Apache-2.0) |
| `ffmpeg` | Mezcla, unir audio, recortes, normalizar a −14 LUFS | Instalado en la nube; si falta: `apt-get install -y ffmpeg` |
| Chrome / Chromium | Render de los HTML. Con `--no-sandbox` (`chrome-ns.sh`) | Preinstalado en la nube (`/opt/pw-browsers/chromium`) |
| Biblioteca `rv-*` y personaje | Dibujo y animación de la vecina y el vecino | `traspaso-animacion/personaje/` y `traspaso-animacion/fuentes/*/fuente/lib/` |

## B. Muy útiles
| Skill | Para qué | Notas |
|---|---|---|
| `motion-prompt-writer`, `reference-to-motion` | Pasar un Reel de referencia a un brief propio | Se replica el formato, nunca el video, voz o cara |
| `motion-effects`, `animated-chart`, `milestone-reveal`, `loop-cover`, `title-sequence-3d`, `vox-explainer`, `launch-video` | Efectos, contadores, revelar un número real, intros | Solo con datos reales (ej. registros) |
| `canvas-design` | Imágenes fijas a 1080×1350 (tarjetas de aprobación) | |
| `tendencias-a-reels` + `tt-trend-mapper` + `tt-hook-scripter` + `tt-caption-writer` | Ideas de Reels desde tendencias de México y ganchos de 3 s | Propia + sergebulaev/tiktok-skills |
| `ig-reel`, `ig-caption`, `ig-viral`, `video-structure-analyzer` | Guion, caption, desarmar Reels virales. `ig-viral` solo con el navegador de Carlos y con él presente, o con lo que pegue | Guardar sus archivos en `/mnt/project-files/contenido/tendencias/` |
| `llm-council` | Consejo de 5 asesores para calificar un Reel (se usó en 4 rondas) | No está en el repo; es una skill de la cuenta de Carlos (`anthropic-skills:llm-council`). Pídele que la agregue al proyecto nuevo |
| `contagious`, `made-to-stick`, `influence-psychology` | Puntuar ideas (¿se comparte? ¿se recuerda?) | |
| MCP `google-news-trends` | Búsquedas en tendencia en México (`geo="MX"`) | `.mcp.json`, requiere `uv` |
| Plugin `last30days` | Qué se comenta en los últimos 30 días | `.claude/settings.json`; Instagram completo pide clave de pago, no lo uses |
| `context-health`, `find-bloat`, `inspect-context` | Ahorro de tokens en sesiones largas | Manuales |

## C. Sonido
| Herramienta | Qué hace | Instalación |
|---|---|---|
| `earshot` (skill) | Genera efectos con código y califica sonidos | `pip install "earshot @ git+https://github.com/Leonxlnx/earshot"` (el nombre `earshot` en PyPI es de otro proyecto). Para calificar: `pip install "earshot[listen] @ git+https://github.com/Leonxlnx/earshot"` (~2 GB, incluye torch) y luego `earshot doctor --fetch` (modelos 1.1 GB, ~2 min) |
| `real-sound` (skill) | Banda sonora con grabaciones reales con licencia (música, foley, ambientes) | Usa `earshot` |
| `foley` (skill) | Baja efectos CC0 de Openverse, los coloca en su cuadro con ffmpeg y revisa el desfase | `.claude/skills/foley/scripts/fetch_cc0.py "punch impact"`; lista la página de origen de cada sonido |
| Entorno de nube **"Red Vecinal (sonido)"** | Red limitada que permite Openverse, Freesound, Hugging Face y paquetes | Ya creado en la cuenta de Carlos (personal). Elegirlo en Project settings > Cloud environment del proyecto nuevo |

Hosts que debe permitir el entorno (por si hay que recrearlo): `api.openverse.org`, `cdn.freesound.org`, `freesound.org`, `huggingface.co`, `cdn-lfs.huggingface.co`, `cdn-lfs.hf.co`, `cas-bridge.xethub.hf.co`, `cas-server.xethub.hf.co`, `transfer.xethub.hf.co`, `us.aws.cdn.hf.co` y los de paquetes (PyPI, npm, GitHub). Sin `cas-server` y `us.aws.cdn` la descarga de modelos falla con 403.

Pruebas del 30 nov 2026: Openverse con `foley` funciona (4 efectos CC0 de Freesound); Earshot generó un golpe y calificó 5 sonidos (el mejor salió "strong"). Son mediciones, no oído humano. Detalle en el PR #7 de `red-vecinal-skills` ("Sonido en la nube" del README); si no está fusionado, pídele a Carlos que lo fusione antes de usarlo.

## D. Voces
1. **Kokoro (gratis, corre en la nube, Apache 2.0).** Suena sintético; es la opción por defecto.
   ```
   python3 -m venv /tmp/kokoro && . /tmp/kokoro/bin/activate
   pip install kokoro-onnx soundfile
   # Los modelos se bajan de GitHub (huggingface está bloqueado en el entorno por defecto):
   #   repo thewh1teagle/kokoro-onnx, release "model-files-v1.0":
   #   kokoro-v1.0.onnx y voices-v1.0.bin  (≈340 MB; no persisten entre sesiones)
   python3 lines.py lineas.tsv carpeta_salida     # tsv: archivo, voz, velocidad, texto
   ```
   Usar `lang='es-419'`. Voces: `ef_dora` (vecina), `em_alex` (vecino), `em_santa` (chofer/narrador). Escribir "Istapaluca" en el texto. Ajusta la ruta de los modelos dentro de `lines.py`. Ejemplos de `lineas.tsv`: `fuentes/*/fuente/*/audio/vo/`.
2. **Voice Studio (la preferida de Carlos, en su computadora).** Repo [debpalash/VoiceStudio](https://github.com/debpalash/VoiceStudio): app local de código abierto (AGPL-3.0), muchas voces gratis, trae una skill (`skills/voicestudio`) que se conecta a la app corriendo en `http://localhost:3900`. Desde la nube no se puede usar (necesita Hugging Face y GPU). Opciones: (a) Carlos genera los audios con el guion (`guion_para_grabar.md`) y me los manda, un audio por línea (WAV o MP3, sin música); (b) abre una sesión de Remote Control en su computadora y ahí se le piden las voces con la skill. Revisar la licencia de cada voz antes de usarla en un anuncio.
3. Bloqueados o descartados: ElevenLabs (bloqueado; la clave `ELEVENLABS_API_KEY` es opcional en motionmaxxing y no se usa), `edge-tts` (bloqueado), Piper (no corrió).

## E. Script de preparación sugerido (cada sesión nueva)
```
# 1) herramientas del sistema
which ffmpeg node || true
# 2) sonido
python3 -m venv /tmp/snd && . /tmp/snd/bin/activate
pip install "earshot[listen] @ git+https://github.com/Leonxlnx/earshot" && earshot doctor --fetch
# 3) voces
pip install kokoro-onnx soundfile   # y bajar los 2 modelos del release de GitHub
```
Para que corra solo, se puede poner en el "setup script" del entorno (Project settings > Cloud environment); lo guardado ahí se ejecuta al iniciar cada sesión.

## F. Qué NO existe en este proyecto
`lib.publish`, Publora, Apify y Pixfaro (las skills `fb-*` los mencionan): aquí no hay publicación automática; se entrega el borrador y Carlos publica (por Windsor solo con su aprobación). Los conectores de Windsor sirven para leer métricas, no para subir Reels.
