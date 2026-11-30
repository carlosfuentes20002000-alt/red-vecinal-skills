# CONTEXTO: proyecto de animación de Reels (Red Vecinal Ixtapaluca)

Corte: lunes 30 nov 2026, 10:30 a. m. (CDMX). Pégalo o súbelo como primer archivo del proyecto nuevo. Es autocontenido: no necesitas leer los hilos anteriores.
Dueño: Carlos (escribe en español, zona horaria America/Mexico_City). Todo el contenido va en español de México, tono de barrio de Ixtapaluca, tuteo.

## 1. Objetivo
- Darle a la página Red Vecinal Ixtapaluca una cara animada propia para llenar la página sin que Carlos salga a grabar.
- Todo lo animado de ahora es del **Bachetón Ixtapaluca 2026**: premios de $2,000, $1,000 y $500 a los 3 baches más grandes (largo × ancho). Cierra el **sábado 12 de diciembre, 11:59 p. m.** Registro: https://bacheton-ixtapaluca.netlify.app/ (va en el primer comentario y en el cierre de cada Reel como "Liga en comentarios").
- Un objetivo y un KPI por Reel: más registros y más alcance de la página.
- Alcance de este proyecto: solo la animación (guion → imagen → animación → voz → sonido → MP4). Fotos, calendario, campaña y página web son de otros hilos del proyecto original; avisa a Carlos cuando cambie un Reel para que actualice el calendario.

## 2. Personaje y marca
- Pareja de vecinos: **vecina** (cola de caballo con liga ámbar, aretes ámbar, piel `#C68A5E`) y **vecino** (gorra ámbar con "RV", piel `#A8714A`). Los dos: chaleco turquesa con franja ámbar e insignia "RV", cinta métrica con carcasa turquesa, tenis blancos con suela turquesa, pelo `#2A1A12`. Aprobados por Carlos el 29 nov. También hay un chofer de combi.
- **No tienen nombre.** El Reel "¿Cómo me llamo?" con un cono de mascota se canceló; el cono de tráfico es solo utilería. Si Carlos quiere nombre, hay que decidirlo (sin premio y sin "comparte para participar").
- Personalidad (lo que muestran los Reels): el vecino se queja con humor de los baches; la vecina lo lleva a medir y registrar ("¡Mídelo y regístralo!").
- Paleta: TEAL `#0F7C86`, TEAL_D `#0B4F57`, INK `#0B2A30`, INK2 `#061A1F`, AMBER `#F4B740`, OFF `#F2F6F5`. Tipografía Inter Display Black; emojis con Noto Color Emoji.
- Estilo: ilustración vectorial plana en SVG/HTML, globos de diálogo, efectos de sonido y música chiptune. Mismo estilo en todos los Reels.
- Dibujo del personaje: `personaje/personaje.js` y `personaje/personajes.html` (ids `p-*` para animar) y la imagen aprobada `personaje/personajes_vecina_vecino.png`.
- Formato: Reels 1080×1920, 30 fps, 20 a 30 s ("más no", pidió Carlos). Fijas 1080×1350. H.264, yuv420p, bt709, AAC 48 kHz, −14 LUFS, `--tp -2`.

## 3. Reglas que no se rompen
- **No publicar ni programar nada.** Entregas el MP4 y Carlos lo sube (los Reels no se programan). Nada sale sin su aprobación.
- Nada de "comparte para participar" ni "etiqueta a X para participar". Sin compra ni coacción del voto.
- No inventar cifras, fechas ni nombres. No dar a entender que participa mucha gente (al 29 nov solo había 1 registro). Datos curiosos solo si se pueden comprobar: se verifica la fuente antes de animar y se anota.
- Nada político. Humor sobre el bache, nunca sobre autoridades. Si un anuncio toca tema social o político, Meta pide autorización y el aviso "Pagado por".
- Gancho completo en el cuadro 0. Premios en pantalla desde el inicio ("Premios de $2,000, $1,000 y $500", nunca "puedes ganar"). Se dice "el bache más grande del concurso", no "de Ixtapaluca".
- Seguridad: medir de día, desde la banqueta, con cono y con alguien que eche aguas. Nadie se baja de la combi ni camina entre coches. El día se ve de día.
- Cierre en panel (sin oscurecer la escena) con "11:59 p. m.", "Liga en comentarios", la URL y el nombre de la página. Primer comentario con "Esta promoción no está patrocinada, avalada ni administrada por Facebook/Meta".
- No cambiar las ligas de los anuncios hasta que Carlos actualice `Codigo_v2.gs` y confirme un registro de prueba.
- Nunca pedir tokens, claves ni contraseñas en el chat. Difuminar placas y rostros en fotos de vecinos.
- Presupuesto real: $5,000 MXN al mes; el tamaño real de la página es dato fijo.
- Tendencias: se replica el formato, nunca el video, la voz, el audio con derechos ni la cara de otra persona. El audio del trend lo agrega Carlos al subir el Reel.
- Sonido: Openverse no garantiza la licencia al 100 %. Para cada Reel entrega la lista de sonidos con su página de origen para que Carlos la revise. La música de tendencia no se descarga.

## 4. Flujo de trabajo
1. Idea o guion corto → 1 o 2 imágenes (tarjetas) para que Carlos apruebe. **No animar sin su visto bueno** (excepción: encargo explícito de animar).
2. Brief con `motion-brief-writer`; leer `brand.md` y `MOTION.md` (`brand-intake`) si existen.
3. Animar en HTML con la biblioteca `rv-*` y el runtime de `motionmaxxing` (GSAP local).
4. Voz → música/efectos → mezcla → render → unir audio → revisión (`look.py --expect-audio`).
5. Entregar: MP4, `portada_reel.png` y `texto.md` (texto de la publicación, primer comentario, escenas, líneas de voz, lista de sonidos con su origen).
6. Carlos escucha, pide cambios, aprueba y sube. Se pasa por el consejo (`llm-council`, 5 asesores) solo si Carlos lo pide; la ronda 4 dijo que otro pulido no trae registros.
- Estructura que le gusta a Carlos (3 Reels de referencia): gancho en el cuadro 0, giro inesperado, subtítulo palabra por palabra, cambio cada 2–3 s, contador que escala, cierre que vuelve al gancho. Instagram no se puede leer desde la nube: pedir grabación de pantalla.

## 5. Cómo se renderiza y se mezcla
Las rutas son del repo `red-vecinal-skills` (skills en `.claude/skills/`).
- **Render:** HTML + `runtime/` de `motionmaxxing` + `scripts/render.mjs`. Chrome necesita `--no-sandbox`: usar el envoltorio `chrome-ns.sh` (viene en `fuentes/*/fuente/lib/`) como `CHROME_PATH`.
  `CHROME_PATH=./lib/chrome-ns.sh node .claude/skills/motionmaxxing/scripts/render.mjs reel.html salida.mp4 --fps 30` y `--still t1,t2 dir` para cuadros fijos.
  Requiere Node 22+, Chrome (en la nube ya viene `/opt/pw-browsers/chromium`) y ffmpeg.
- **Biblioteca compartida** (en `fuentes/*/fuente/lib/`): `personaje.js`, `rv-draw.js` (dibujos), `rv-anim.js`, `rv.css`, `sfxlib.py`, `chrome-ns.sh`. La versión más reciente es la de `fuentes/2026-11-30_tiburones/fuente/lib/`.
  El HTML de cada Reel espera `personaje.js` y `runtime/` junto a él (copiar `runtime/` desde `.claude/skills/motionmaxxing/runtime/`; no se guardó en `fuentes/` porque pesa ~4 MB por Reel).
- **Voces:** Kokoro (gratis, Apache 2.0, corre en la nube, suena sintético; Carlos dice que suena robótico). Detalle en `HERRAMIENTAS.md`. Voces: `ef_dora` (vecina), `em_alex` (vecino), `em_santa` (chofer/narrador). En el texto de la voz se escribe "Istapaluca"; en pantalla "Ixtapaluca". `lines.py lineas.tsv carpeta_salida` (columnas: archivo, voz, velocidad, texto; `lang='es-419'`; recorta silencios).
- **Voz preferida de Carlos (plan B/mejor opción):** Voice Studio en su computadora (ver `HERRAMIENTAS.md`). Él genera los audios y los pasa; el guion para grabar de tiburones está en `fuentes/2026-11-30_tiburones/guion_para_grabar.md` (un audio por línea, nombres t1…t12).
- **Música y efectos:** `python3 synth.py` (o `sfx_*.py`, que usan `lib/sfxlib.py`) genera música chiptune y efectos. Luego:
  `mix.py --duration D --out mix.wav --vo clip@t … --music music.wav --music-gain -10 --sfx sfx.wav@0:-6 --duck --tp -2`. Los `mix.wav` no se guardaron: se rehacen.
- **Sincronía de boca:** alinear `talk()` a la duración real de cada línea de voz, o acortar la frase. Las v2 usan un "reloj deformado" (`warp.py` + `warp.json`) para acelerar tramos.
- **Exportar y revisar:** unir audio con ffmpeg, `look.py … --expect-audio`, y `reel-export` para el contrato final (zona segura, H.264, ffprobe). `look.py` marca G3 en los cierres largos: se acepta.
- Para comparar MP4 copiados: `ffmpeg -i f.mp4 -map 0:v -c copy -f streamhash -hash md5 -` (los bytes del contenedor cambian al copiar).

## 6. Inventario de Reels (todos sin aprobación final de Carlos para subir)
Carpeta original: `/mnt/project-files/contenido/animado/` del proyecto anterior (MP4 y audios; **no** viajan en este paquete, ver "Qué hacer a mano"). Las fuentes sin MP4 están en `fuentes/`.

| Reel | Duración | Estado | Fecha propuesta (7:00 p. m.) |
|---|---|---|---|
| Mide tu bache (+ versión anuncio), sin voz | 24.5 s | Consejo 8.5. **Único anuncio**: ~$200, lun 30 nov–vie 4 dic, se juzga dom 6 | Lun 30 nov |
| POV combi (sin voz, con voz, anuncio; v2 con voz 19 s) | 23.3 s / 19 s | Consejo 8. Carlos aprobó el guion y dijo que le gustó. Se quitó el tamal; "¡Bajan!" retirado por seguridad | Mié 2 dic |
| Tipos de vecinos, sin voz | 23 s | Consejo 8 (ya corregido) | Vie 4 dic |
| Camino al trabajo a pie, sin voz | 29 s | Consejo 7. Nunca en anuncio. Cambiar el texto a "no lo midas camino al trabajo: regresa de día, con alguien que te eche aguas, y regístralo" | Jue 10 dic |
| Camino al trabajo **en coche** (con voz; v2 22 s, coche guinda) | 29 s / 22 s | Carlos aprobó el guion y el gancho ("Hay baches en Ixtapaluca con premio de hasta dos mil pesos"). Quiere que el coche se desarme más con cada brinco: **falta animarlo**. Decidir si sustituye a la versión a pie el jue 10 | Jue 10 dic (por decidir) |
| Tiburones ("Los tiburones existen desde antes que los árboles") | 29.8 s | Idea elegida por Carlos. Narrador `em_santa`. No pasó por el consejo. **Sin fecha en el calendario** | Sin fecha |
| ¿Cómo me llamo? (cono) | n/a | **Descartada**, no usar | n/a |

Otras fechas del calendario del Bachetón (de la ronda 4):
- Dom 6 dic, noche: se decide con los datos. Con 0 registros se para el anuncio y no se anima más (se revisa confianza y formulario). Con registros: hasta $100 al día en Mide del lun 7 al jue 10 y se puede sumar Combi.
- Vie 11 dic, en la mañana: un solo recordatorio "Cierra mañana sábado a las 11:59 p. m." Sin anuncio.
- Sáb 12 dic: no se publica nada (día de la Virgen de Guadalupe; no mezclar el concurso). Cierra a las 11:59 p. m.
- Medir el origen: `?origen=mide|combi|tipos|camino|anuncio` en la liga de cada primer comentario y un campo oculto; de respaldo, la pregunta "¿Dónde viste el Bachetón?". Falta aprobación de Carlos.

## 7. Aprobado y pendiente
**Aprobado por Carlos:** los personajes vecina y vecino; la idea Camino al trabajo; los guiones de Camino en coche y POV combi (29 nov); usar la liga de Netlify en los cierres; voces gratis; el gancho del coche; la idea de tiburones.
**Pendiente, en orden:**
1. Carlos escucha Camino en coche (v2) y Combi (v2) y dice qué cambiar (voz, frases, color del coche, que no parezca taxi). Decidir si Camino en coche sustituye a la versión a pie.
2. Lun 30, 7:00 p. m.: Mide tu bache. Falta su aprobación y que suba el MP4.
3. Pendientes de Carlos que frenan el anuncio: quién organiza y paga, verificación de medidas y premios, liga a bases y aviso de privacidad, registro de prueba con `Codigo_v2.gs`, autorización de Meta si aplica.
4. **Voces:** decidir la voz definitiva (Voice Studio en su computadora, o seguir con Kokoro). Combi: le di 3 ganchos nuevos y no ha elegido; tampoco eligió entre las 10 ideas de `referencia/guiones_v2_narrador/ideas_10_con_estructura.md`.
5. **Tiburones:** que Carlos apruebe, escuche, y se le ponga fecha. Verificar los datos (~450 millones de años los tiburones, ~385 los árboles) en una fuente antes de publicar y anotarla.
6. Animar el desarme progresivo del coche; nombre de la mascota; "El bache a vencer" (necesita un registro válido con su medida real) y "Los baches que todo Ixtapaluca conoce". Más Reels solo después de los resultados del dom 6.

## 8. Trampas conocidas
- **Red en la nube:** cada entorno tiene una lista de dominios permitidos. En el entorno "Default" casi todo está bloqueado. Usa **"Red Vecinal (sonido)"** (red limitada con Openverse, Freesound, Hugging Face y GitHub) o "Reel" (sin restricciones). Si ves `403` del proxy o `ERR_PROXY_TUNNEL`, lee el aviso `[agent-proxy]` al final del error: dice qué host falta. No desactives TLS ni cambies el User-Agent para saltarte un 403.
- **Bloqueados o limitados:** `edge-tts` y ElevenLabs bloqueados; `huggingface.co` solo con los hosts listados en `HERRAMIENTAS.md`; whisper/vosk/pytorch no se bajaron en el entorno por defecto (por eso no hay transcripción automática de voces: Carlos tiene que escuchar).
- **403 y 429 de Openverse:** a veces un archivo da 403 al azar (se salta; repetir la consulta lo baja). Da 429 si se piden unas 20 consultas por minuto: esperar un minuto. Límite anónimo ~200 al día.
- **Los modelos no persisten entre sesiones:** Kokoro (~340 MB) y Earshot (modelos 1.1 GB + extra `[listen]` ~2 GB) se reinstalan en cada sesión nueva. Lo que se genera en `/tmp` o en el venv se pierde: guarda siempre WAV/MP3 útiles en la carpeta compartida. Conviene un script de preparación (ver `HERRAMIENTAS.md`).
- **Earshot califica por medición, no por oído:** Carlos debe oír el resultado de cada Reel una vez.
- **Chrome:** necesita `--no-sandbox` (`chrome-ns.sh`).
- **rv-anim:** una pista con una sola clave no se emite (usar `hold(sel, prop, N)`). `lampSVG` usa el id "cone", así que el cono de tráfico usa `tcone`. `M.words` pierde el estilo de `<b>`. `M.camera` x/y van en píxeles de pantalla.
- **Pronunciación:** "Ixtapaluca" sale mal con Kokoro → escribir "Istapaluca" en el texto de voz y usar `lang='es-419'`.
- **Sincronía:** si la frase dura más que su ventana, la boca se ve mal: ajustar `talk()` o acortar.
- **Carpeta compartida:** `/mnt/project-files` es un montaje de red: releer archivos ~10 s después de escribir, nunca buscar en toda la carpeta, y `post_message` acepta máximo 6 adjuntos.
- **Segmentos de seguridad que el consejo ya rechazó:** vecinos corriendo de noche por el carril, caminar entre coches, bajarse de la combi. No repetirlos.
- **Nombre del repo de skills:** son 49+ skills y solo sus descripciones pesan ~5,800 tokens. Si la sesión se alarga, `/context-health` y `/find-bloat`. No uses modos de respuesta corta con copys ni guiones.

## 9. Qué hacer a mano (Carlos)
- Crear el proyecto nuevo y conectarle el repo `red-vecinal-skills` (ver `README.md`).
- Elegir el entorno "Red Vecinal (sonido)" en Project settings > Cloud environment del proyecto nuevo.
- Los **MP4, WAV y portadas de los Reels no viajan** en el repo (pesan decenas de MB). Si quieres seguir con ellos en el proyecto nuevo, descarga la carpeta `contenido/animado/` del proyecto viejo y súbela al proyecto nuevo (o déjala en el viejo y pide la ruta cuando haga falta). Las fuentes HTML/JS/Python sí están aquí, así que cualquier Reel se puede regenerar.
- Instalar Voice Studio en tu computadora si quieres mejores voces y generar los audios del guion; revisar la licencia de cada voz (la app es AGPL-3.0; ningún modelo está marcado como "revisado para uso comercial"; OmniVoice es no comercial). Esto es publicidad de un concurso: usa solo voces con licencia clara.
- Escuchar y aprobar cada Reel; subir los MP4 tú.
- Confirmar el registro de prueba y los pendientes de la sección 7 punto 3.
- Si el nuevo proyecto no ve la memoria del anterior, pega este archivo y `HERRAMIENTAS.md` como contexto del proyecto.
