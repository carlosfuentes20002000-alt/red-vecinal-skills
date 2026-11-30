# Reglas para usar estas skills

- Escribe todo el contenido en español de México, con el tono de una red vecinal de Ixtapaluca. Las skills están en inglés, pero la salida no.
- Las skills de facebook-skills mencionan `lib.publish`, Publora, Apify y Pixfaro. Aquí no existen: entrega el borrador para que Carlos lo apruebe. Se publica por Windsor y nunca sin aprobación.
- Nunca inventes cifras, fechas ni nombres. Usa solo datos que dé el usuario o que estén en `.claude/references/story-bank.md`.
- Nada de "comparte para participar" ni "etiqueta a X para participar".
- No compra ni coacción del voto. No condiciones premios ni información a votar por alguien.
- Si un anuncio toca temas sociales o políticos, Meta exige la autorización y el aviso "Pagado por".
- Al planear con `insurgent-campaign`, trata el presupuesto real (5,000 MXN al mes) y el tamaño real de la página como datos fijos.
- Diseño: antes de animar, lee `brand.md` y `MOTION.md` si existen (`brand-intake`). Las imágenes fijas van a 1080×1350 y los Reels a 1080×1920, con la paleta de contexto.md. Difumina placas y rostros en las fotos de vecinos.
- Los Reels no se programan: entrega el MP4 y Carlos lo sube.
- Tendencias: usa `tendencias-a-reels`. Se replica el formato de una tendencia, nunca el video, la voz, el audio con derechos ni la cara de otra persona. El audio del trend lo agrega Carlos al subir el Reel.
- Instagram: `ig-viral` lee Instagram solo con el navegador de Carlos y con él presente, o con lo que él pegue. Nunca pidas su contraseña. Las skills ig-* hablan de `~/.claude/instagram/`; guarda esos archivos en `/mnt/project-files/contenido/tendencias/`.
- Ahorro de tokens: si la sesión se alarga o se siente lenta, corre `/context-health` y `/find-bloat`. No uses modos de respuesta corta con copys, captions ni guiones.
- Sonido: Openverse no garantiza la licencia al 100 %. Para cada Reel entrega la lista de sonidos con su página de origen para que Carlos la revise. La música de tendencia no se descarga: Carlos la agrega desde la biblioteca de Facebook o Instagram. `earshot`, `real-sound` y `foley` necesitan instalar la herramienta `earshot` (pip) y ffmpeg; si no están, dilo y no inventes sonidos ni resultados.
