# Reel "Los tiburones existen desde antes que los árboles" (con narrador)

- Archivo: `reel_tiburones_1080x1920.mp4` (29.8 s, 1080×1920, H.264 + AAC, −14 LUFS). Narrador, voces de los personajes, efectos y música chiptune.
- Portada sugerida: `portada_reel.png` (segundo 12.5: el bache antiguo con telarañas, huesos, aleta y patito, y "el bache de tu calle."). Si prefieres el gancho, usa el segundo 0.
- Idea elegida por Carlos el 29 nov (dato curioso → giro al Bachetón). El patrón "Desde antes que…" se repite hasta que el narrador anuncia los premios.
- Estado: **falta la aprobación de Carlos.** No pasó por el consejo. Sin fecha en el calendario todavía.
- Los Reels no se programan: Carlos sube el MP4 a mano.

## Qué pasa en pantalla

| Tiempo | Escena | Narrador o personaje |
|---|---|---|
| 0:00–0:03 | Gancho completo desde el cuadro 0: tiburón en el mar y contador "~450 millones de años". Brota un árbol (~385) | "Los tiburones existen desde antes que los árboles." |
| 0:03–0:05 | Pasa un dinosaurio (~230) | "Desde antes que los dinosaurios." |
| 0:05–0:07 | El vecino aparece y saluda (~300 mil años) | "Desde antes que los humanos." |
| 0:07–0:08.6 | Letrero de Ixtapaluca; una aleta asoma en un charco. Contador: HOY | "Desde antes que Istapaluca." |
| 0:08.6–0:11.4 | Suspenso: latidos, la pantalla se agrieta, contador "¿?" | "Pero hay algo que se siente igual de antiguo…" |
| 0:11.4–0:14.8 | Revelación: bache gigante con telarañas, huesos, aleta y patito, de día | "el bache de tu calle." Vecino: "¡Ya hasta tiene tiburón!" |
| 0:14.8–0:20.4 | El contador pasa de años a pesos: $500 → $1,000 → $2,000; el bache crece y caen monedas; salen las 3 tarjetas de premio | "Bachetón Istapaluca: premios de quinientos, mil… ¡y dos mil pesos! Para los tres baches más grandes." |
| 0:20.4–0:22 | La vecina llega por la banqueta con su cinta; marcas LARGO y ANCHO y el cono | Vecina: "¡Mídelo y regístralo!" |
| 0:22–0:25 | Siguen midiendo desde la banqueta | "De día, desde la banqueta y con alguien que te eche aguas." |
| 0:25–0:29.8 | Cierre en panel (sin oscurecer la escena): premios, 12 dic 11:59 p. m., "Liga en comentarios" + URL, aviso de seguridad y nombre de la página | "Cierra el doce de diciembre, antes de que cumpla otro millón de años." |

Seguridad en pantalla: es de día (sol con rayos), miden desde la banqueta, con cono y acompañados.

## Texto de la publicación

Los tiburones existen desde antes que los árboles 🦈🌳
Y el bache de tu calle… parece que también 😅

Si tienes uno así de "antiguo", regístralo en el Bachetón Ixtapaluca 2026, el concurso de los baches más grandes de Ixtapaluca. Hay premios de $2,000, $1,000 y $500 para los 3 más grandes.
⏳ Cierra el sábado 12 de diciembre a las 11:59 p. m.
La liga para registrarlo está en el primer comentario 👇
⚠️ Mídelo de día, desde la banqueta y con alguien que te eche aguas.

#Ixtapaluca #Bachetón

## Primer comentario (fijarlo)

📏 Para participar necesitas una foto completa del bache y otra con la cinta métrica. Registro aquí 👉 https://bacheton-ixtapaluca.netlify.app/
Solo mayores de edad. Hasta 3 baches por teléfono y un premio por persona.
Esta promoción no está patrocinada, avalada ni administrada por Facebook/Meta.
[Pendiente de Carlos: liga a las bases y al aviso de privacidad]

## Voces

- Hechas aquí con **Kokoro** (gratis, licencia Apache 2.0). Suenan a voz sintética.
- Narrador: `em_santa`. Vecino: `em_alex`. Vecina: `ef_dora`. "Ixtapaluca" se escribe "Istapaluca" para que se pronuncie bien.
- Para cambiar una línea: edita `fuente/tibu/audio/vo/lineas.tsv` (columnas: archivo, voz, velocidad, texto) y vuelve a generar con `lines.py`.

| Archivo | Quién | Empieza en | Texto |
|---|---|---|---|
| t1 | Narrador | 0.1 s | Los tiburones existen desde antes que los árboles. |
| t2 | Narrador | 3.08 s | Desde antes que los dinosaurios. |
| t3 | Narrador | 4.98 s | Desde antes que los humanos. |
| t4 | Narrador | 6.64 s | Desde antes que Istapaluca. |
| t5 | Narrador | 8.6 s | Pero hay algo que se siente igual de antiguo… |
| t6 | Narrador | 11.4 s | el bache de tu calle. |
| t7 | Vecino | 13.05 s | ¡Ya hasta tiene tiburón! |
| t9 | Narrador | 14.8 s | Bachetón Istapaluca: premios de quinientos, mil… ¡y dos mil pesos! Para los tres baches más grandes. |
| t10 | Vecina | 20.5 s | ¡Mídelo y regístralo! |
| t11 | Narrador | 22.0 s | De día, desde la banqueta y con alguien que te eche aguas. |
| t12 | Narrador | 25.25 s | Cierra el doce de diciembre, antes de que cumpla otro millón de años. |

## Cifras y datos usados

- Del Bachetón (bases): premios $2,000, $1,000 y $500; ganan los 3 baches más grandes; cierre sábado 12 dic 11:59 p. m.; liga de Netlify.
- Datos del gancho, aproximados (por eso llevan "~"):
  - Tiburones, ~450 millones de años, antes que los árboles (~385 millones): [Live Science](https://www.livescience.com/animals/sharks/are-sharks-really-older-than-trees), [Smithsonian](https://www.smithsonianmag.com/legacy_blog/respect-sharks-are-older-than-trees/).
  - Dinosaurios, ~230 millones de años: [Natural History Museum](https://www.nhm.ac.uk/discover/when-did-dinosaurs-live.html).
  - Humanos (Homo sapiens), ~300 mil años: [Natural History Museum](https://www.nhm.ac.uk/discover/news/2017/june/oldest-known-homo-sapiens-fossils-discovered-in-morocco.html).
- Son chiste, no datos: los números intermedios que ruedan en el contador, el "¿~450?" del bache y "otro millón de años".

## Archivos fuente

`fuente/tibu/tibu.html` (animación), `fuente/tibu/audio/sfx_tibu.py` (efectos y música), `fuente/tibu/audio/vo/` (voces y `lineas.tsv`). `fuente/lib/` y `fuente/runtime/` traen el personaje y el motor de animación.
