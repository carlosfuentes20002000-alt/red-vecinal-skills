# Contexto de la mascota (vecina y vecino animados) para traspaso

Corte: domingo 29 nov 2026, 3:30 p. m. (CDMX). Hilo de origen: "Crear contenido animado con mascota".
Las rutas `/mnt/project-files/...` son la carpeta compartida del proyecto, no el repo.

## 1. Objetivo
- Dar a la página Red Vecinal Ixtapaluca una cara animada propia, para llenar la página sin que Carlos salga a grabar.
- Todo el contenido animado es solo del Bachetón Ixtapaluca 2026: premios de $2,000, $1,000 y $500 a los 3 baches más grandes (largo × ancho). Cierra el sábado 12 de diciembre, 11:59 p. m.
- Registro: https://bacheton-ixtapaluca.netlify.app/ (va en el cierre de los Reels).
- Metas de los Reels: más registros y más alcance de la página. Un objetivo y un KPI por Reel.
- Lo animado y las Historias son de este frente. Las fotos y el calendario son del hilo "Crear contenido general de Red Vecinal".

## 2. Mascota
- **Nombre: no tiene.** El Reel "¿Cómo me llamo?" se canceló. Si Carlos quiere nombre, hay que decidirlo (ver pendientes).
- **Quiénes son:** una pareja de vecinos, vecina y vecino. Aprobados por Carlos ("me parece bien los personajes"). El cono de mascota se descartó; el cono de tráfico solo sale como utilería.
- **Rasgos visuales** (ver `personaje/fuente/personaje.js`):
  - Vecina: cola de caballo con liga ámbar, aretes ámbar, piel `#C68A5E`.
  - Vecino: gorra ámbar con "RV", piel `#A8714A`.
  - Los dos: chaleco turquesa con franja ámbar e insignia "RV", cinta métrica con carcasa turquesa, tenis blancos con suela turquesa, pelo `#2A1A12`.
- **Paleta de marca:** TEAL `#0F7C86`, TEAL_D `#0B4F57`, INK `#0B2A30`, INK2 `#061A1F`, AMBER `#F4B740`, OFF `#F2F6F5`. Tipografía Inter Display Black; emojis con Noto Color Emoji.
- **Personalidad:** no hay ficha escrita. Lo que muestran los Reels: el vecino se queja con humor de los baches y la vecina es quien lo lleva a medir y registrar ("¡Mídelo y regístralo!"). También hay un chofer de combi.
- **Tono:** español de México, de barrio, cercano, tuteo. Humor sobre el bache, nunca sobre autoridades ni política.
- **Voces** (Kokoro, acento latino, suenan sintéticas): vecino `em_alex`, vecina `ef_dora`, chofer `em_santa`. En el texto de la voz se escribe "Istapaluca" para que suene como en México; en pantalla va "Ixtapaluca".

### Reglas que no se rompen
- No publicar ni programar nada. Carlos aprueba y sube los MP4 (los Reels no se programan).
- Nada de "comparte para participar" ni "etiqueta a X para participar". Sin compra ni coacción del voto.
- No inventar cifras, fechas ni nombres. No dar a entender que participa mucha gente: al 29 nov solo había 1 registro.
- Nada político. Si un anuncio toca tema social o político, Meta pide autorización y el aviso "Pagado por".
- Difuminar placas y rostros en fotos de vecinos.
- Gancho completo en el cuadro 0; Bachetón y premios en pantalla desde el inicio ("Premios de…", no "puedes ganar").
- Seguridad: medir de día, desde la banqueta, con cono y con alguien que te eche aguas. Nadie se baja de la combi ni camina entre coches.
- El día se ve de día. El cierre va en panel, sin oscurecer la escena, con "11:59 p. m.", "Liga en comentarios" y la URL.
- Primer comentario con "Esta promoción no está patrocinada, avalada ni administrada por Facebook/Meta".
- No cambiar las ligas de los anuncios hasta que Carlos actualice Codigo_v2.gs y confirme un registro de prueba.
- Nunca pedir tokens, claves ni contraseñas en el chat. No publicar en Netlify sin aprobación.
- Presupuesto real: $5,000 MXN al mes. El tamaño real de la página es un dato fijo, no un supuesto.

## 3. Decisiones tomadas
- **Personaje:** vecina y vecino en lugar de cono, cinta o banner. Carlos los eligió y quiere una identidad humana de barrio.
- **Flujo:** normalmente imagen y guion primero, y se anima con su visto bueno. Excepción: el encargo nocturno del 29 nov autorizó animar solo ideas con luz verde del consejo.
- **Estilo:** ilustración vectorial plana en SVG/HTML, con globos de diálogo, efectos de sonido y música chiptune. Mismo estilo en todos los Reels.
- **Formato y duración:** Reels de 1080×1920, 30 fps, de 20 a 30 s ("más no", pidió Carlos). Fijas en 1080×1350. H.264, yuv420p, bt709, AAC 48 kHz, −14 LUFS.
- **Herramientas:** `motionmaxxing` (runtime GSAP, `render.mjs`, `look.py`, `mix.py`), Chrome sin sandbox, ffmpeg. Se eligió porque corre en la nube sin tarjeta de video y ya trae el control de calidad del render.
- **Skills de calificación:** `llm-council` (4 rondas), con `contagious`, `made-to-stick` e `influence-psychology` para puntuar ideas.
- **Voces:** Kokoro (`kokoro-onnx`), libre (Apache 2.0, se puede usar en anuncios), sin cuenta ni pago. Carlos pidió voces gratis y hechas aquí; se descartaron ElevenLabs (bloqueado) y VoiceStudio (no corre aquí). VoiceStudio en la computadora de Carlos queda como plan B.
- **Un solo anuncio** (Mide tu bache) y solo Reels/Historias, 18 a 54 años. Si no hay registros, se detiene y no se anima más. Detalle en `consejo/consejo_ronda4_final.md`.

## 4. Archivos clave
Base: `/mnt/project-files/contenido/animado/`. Cada carpeta trae MP4, `portada_reel.png`, `texto.md` (texto, primer comentario, escenas, líneas de voz) y `fuente/`.
- `personaje/personajes_vecina_vecino.png`: imagen aprobada de los dos personajes.
- `personaje/fuente/personaje.js`, `personajes.html`: dibujo del personaje (ids `p-*` para animar).
- `ideas_reels.md`: las 5 primeras ideas de Reel (del 29 nov).
- `consejo/`: `consejo_ideas_reels.md` (ronda 1), `consejo_auditoria_reels.md` (2), `consejo_verificacion_reels.md` (3), `consejo_ronda4_final.md` (4, la final).
- `2026-11-29_mide_tu_bache/`: `reel_mide_tu_bache_1080x1920.mp4` y `..._anuncio_...mp4`, 24.5 s, sin voz. Fuente en `fuente/mide/`.
- `2026-11-29_pov_combi/`: cuatro MP4, 23.3 s: normal y anuncio, cada uno sin voz y con voz (`..._voz_...`). Fuente con voz: `fuente/combi/combi_voz.html`, `combi_voz_anuncio.html`; voces en `fuente/combi/audio/vo/` (`lineas.tsv`, `lines.py`).
- `2026-11-29_tipos_de_vecinos/`: `reel_tipos_de_vecinos_1080x1920.mp4`, 23 s, sin voz. Fuente en `fuente/tipos/`.
- `2026-11-29_camino_al_trabajo/`: `reel_camino_al_trabajo_1080x1920.mp4`, 29 s, a pie, sin voz. `voces_opcional.md` guarda las líneas de voz de esa versión.
- `2026-11-29_camino_en_coche/`: `reel_camino_en_coche_voz_1080x1920.mp4`, 29 s, con voz. Fuente en `fuente/auto/` (`reel_auto.html`, `audio/synth.py`, `audio/vo/`).
- `2026-11-30_mascota_como_me_llamo/`: Reel y foto de la versión con cono. **Descartada**, no usar.
- `fuente/lib/` (en cada carpeta): `personaje.js`, `rv-draw.js`, `rv-anim.js`, `rv.css`, `sfxlib.py`, `chrome-ns.sh`. Es la biblioteca compartida.
- Herramientas en el repo: `.claude/skills/motionmaxxing/scripts/` (`render.mjs`, `look.py`, `mix.py`, `lint.mjs`). Reglas del repo en `CLAUDE.md`.
- Calendario unificado (lo lleva el hilo general): https://claude.ai/artifact/MWJqgCtRsTW4VFV22SkWvp
- Memoria del proyecto: `contenido-animado` y `render-reels-animados`.

### Cómo regenerar un Reel
- La carpeta de trabajo con Kokoro estaba en el espacio temporal de la sesión y **no se conserva**. Hay que recrearla: venv, `pip install kokoro-onnx soundfile`, y bajar `kokoro-v1.0.onnx` y `voices-v1.0.bin` del release `model-files-v1.0` de `thewh1teagle/kokoro-onnx` en GitHub. Después, ajustar la ruta de los modelos dentro de `lines.py`.
- Voces: `lines.py lineas.tsv carpeta_salida` (tsv: nombre, voz, velocidad, texto), con `lang='es-419'`.
- Sonido: `python3 synth.py` (o `sfx_combi.py`) genera música y efectos; luego `mix.py --duration D --out mix.wav --vo clip@t … --music music.wav --music-gain -10 --sfx sfx.wav@0:-6 --duck --tp -2`.
- Render: `CHROME_PATH=…/chrome-ns.sh node …/render.mjs archivo.html salida.mp4 --fps 30`; cuadros fijos con `--still t1,t2`. Se une al audio con ffmpeg y se revisa con `look.py … --expect-audio`.
- Los `mix.wav` finales no se guardaron en las carpetas; se rehacen con los comandos de arriba.

## 5. Terminado y aprobado
- **Aprobado por Carlos:** los personajes vecina y vecino; la idea "Camino al trabajo" (la eligió); usar la liga de Netlify en los cierres; voces gratis hechas aquí. Dijo que le gustaron Camino y Combi.
- **Terminado, falta su aprobación para publicar** (ningún Reel está aprobado para subir):
  - Mide tu bache, borrador 3, 24.5 s, más versión anuncio. Consejo: 8.5.
  - POV combi, borrador 3, 23.3 s, sin voz y con voz, más anuncio. Consejo: 8.
  - Tipos de vecinos, borrador 4, 23 s. Consejo: 8.
  - Camino al trabajo a pie, borrador 5, 29 s. Consejo: 7.
  - Camino al trabajo en coche con voz, 29 s. No pasó por el consejo.
- El consejo (ronda 4) dijo que no hace falta otra ronda: lo que falta para traer registros no es animación.

## 6. Pendiente, en orden de prioridad
1. **Carlos escucha y revisa Camino en coche y Combi con voz.** No pude transcribir ni escuchar las voces aquí; solo revisé los fonemas. Siguiente paso: que Carlos diga qué cambiar (voz, frases, color del coche, que podría parecer taxi) y decida si el coche sustituye a la versión a pie el jue 10.
2. **Lun 30, 7:00 p. m.: Mide tu bache.** Siguiente paso: aprobación de Carlos y que suba el MP4. El anuncio (unos $200, del lun 30 al vie 4, se juzga el dom 6 por la noche) depende de que Carlos confirme un registro de prueba con Codigo_v2.gs.
3. **Pendientes de Carlos que frenan el anuncio:** quién organiza y paga, verificación de medidas y entrega de premios, liga a bases y aviso de privacidad, y autorización de Meta si aplica.
4. **Mié 2 Combi, vie 4 Tipos, jue 10 Camino** (7:00 p. m.). Siguiente paso: que Carlos elija con voz o sin voz en Combi y Camino.
5. **Medir el origen de los registros:** propuesta de `?origen=` por Reel en la liga y un campo oculto o la pregunta "¿Dónde viste el Bachetón?". Falta que Carlos la apruebe.
6. **Nombre de la mascota:** decidir si se le pone nombre y cómo (sin premio y sin "comparte para participar").
7. **Más Reels:** solo después de los resultados del dom 6. Candidatas sin hacer: "El bache a vencer" (necesita un registro válido y su medida real) y "Los baches que todo Ixtapaluca conoce". Para ideas nuevas está la skill `tendencias-a-reels`.
8. **Avisar al hilo general** (calendario) cuando Carlos decida versiones o fechas.

## 7. Problemas y soluciones
- **Voces:** ElevenLabs y Hugging Face están bloqueados, y VoiceStudio no corre aquí. Solución: Kokoro, con los modelos del release de GitHub.
- **Revisión de voces:** whisper, vosk y pytorch no se pueden bajar, así que no hay transcripción automática. Se revisó con el tokenizador de Kokoro y Carlos tiene que escuchar.
- **Pronunciación:** "Ixtapaluca" sale mal; escribir "Istapaluca" en el texto de la voz. Usar `lang='es-419'`.
- **Sincronía:** si la frase dura más que su ventana, se ve mal la boca. Ajustar `talk()` a la duración real de cada voz, o acortar la frase.
- **Chrome:** necesita `--no-sandbox` (envoltorio `chrome-ns.sh`).
- **rv-anim:** una pista con una sola clave no se emite; usar `hold(sel, prop, N)`. `lampSVG` usa el id "cone", así que el cono de tráfico usa `tcone`. `M.words` pierde el estilo de `<b>`. Los valores de `M.camera` x/y van en píxeles de pantalla.
- **Mide:** el CTA grande se encimaba con la tarjeta de seguridad; se bajó la letra a 44 y se movió.
- **Camino a pie:** el consejo vio a los vecinos en el carril, de noche y entre coches. Quedó en la banqueta con las lámparas apagadas, pero el arranque de 14 s no se pudo rehacer.
- **Camino en coche:** globos mal ubicados (b6 y b7), chip que se partía en 3 líneas y cabezas pegadas al panel; se reacomodó. En la salpicadura el vecino se ve manchado (es parte del chiste). Conduce sin celular, se estaciona con intermitentes y mide desde la banqueta.
- **Combi:** el "¡Bajan!" se retiró por seguridad. La línea combi6 era muy larga y se acortó.
- **Anuncio:** el consejo rechazó dos anuncios de $100 por 24 horas (0 contra 0). Los 230 clics previos no sirven de base porque la liga salía en blanco.
- **Control de calidad:** `look.py` marca G3 en los cierres largos; se aceptó. Esto es esperado.
- **Carpeta compartida:** es un montaje de red. Releer los archivos unos 10 s después de escribir. Al copiar un MP4 cambian los bytes del contenedor; verificar con `ffmpeg -i f.mp4 -map 0:v -c copy -f streamhash -hash md5 -` en vez de comparar archivos. `post_message` acepta máximo 6 adjuntos.
