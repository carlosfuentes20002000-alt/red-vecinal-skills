# Reel "Camino al trabajo, en coche" (con voz)

- Archivo: `reel_camino_en_coche_voz_1080x1920.mp4` (29 s, 1080×1920, H.264 + AAC, −14 LUFS). Con voces, efectos y música chiptune.
- Portada sugerida: `portada_reel.png` (segundo 8: el coche salpicado de lodo y "¡Nooo, lo acabo de lavar!"). Si prefieres el cierre, usa el segundo 21 al subirlo.
- Es la versión que pidió Carlos el 29 nov: la misma historia de "Camino al trabajo", pero el vecino va manejando su coche y se queja de los baches. La versión a pie sigue en `../2026-11-29_camino_al_trabajo/`.
- Estado: **falta la aprobación de Carlos.** No pasó por el consejo. Sugerencia: publicarlo el jueves 10 de diciembre en lugar de la versión a pie, sin anuncio.
- Los Reels no se programan: Carlos sube el MP4 a mano.

## Qué pasa en pantalla

| Tiempo | Escena | Voz (y globo en pantalla) |
|---|---|---|
| 0:00–0:03 | El vecino arranca su coche frente a su casa, de noche. Texto: "Yo saliendo a las 6 a. m. en Ixtapaluca:" y la franja de premios (hasta el segundo 5.7) | Vecino: "¡Ya voy tarde, ya voy tarde!" |
| 0:03–0:06 | El coche cae en el primer bache: tumbo de la llanta de adelante y luego de la de atrás | Vecino: "Uno… ¡ay, mi suspensión!" |
| 0:06–0:09 | La combi pasa por un charco y le embarra el coche | Vecino: "¡Nooo, lo acabo de lavar!" |
| 0:09–0:14 | Bache tras bache, con el marcador "BACHES DEL CAMINO" | Vecino: "Esto ya es videojuego…" |
| 0:14–0:19 | Frena antes de un bache gigante y la cámara se abre. Amanece, se apagan postes y faros | Vecino: "¿Y este…?" / "Este sí está para el Bachetón." |
| 0:19–0:22 | Se estaciona con las intermitentes prendidas y se baja de un brinco a la banqueta. La vecina llega por la banqueta. Se marcan en el bache las cintas LARGO y ANCHO | Vecina: "¡Mídelo y regístralo!" y letrero "📏 Primero el largo, luego el ancho" |
| 0:22–0:29 | Cierre en panel con premios, fecha, liga y aviso de seguridad; los dos saludan desde la banqueta | Vecina: "Ganan los tres baches más grandes: dos mil, mil y quinientos pesos. Cierra el doce de diciembre." |

Cuidado con la seguridad, ya resuelto en pantalla: maneja sin celular, frena antes del bache, se estaciona con intermitentes y mide desde la banqueta, de día y acompañado.

## Texto de la publicación

Así es el camino al trabajo en Ixtapaluca 😅🚗
¿A tu coche también le duele cada bache?

Si en tu camino hay uno que ya parece lago, no lo midas con prisa ni desde el coche: regresa de día, con alguien que te eche aguas, y regístralo en el Bachetón Ixtapaluca 2026, el concurso de los baches más grandes de Ixtapaluca. Hay premios de $2,000, $1,000 y $500 para los 3 más grandes.
⏳ Cierra el sábado 12 de diciembre a las 11:59 p. m.

La liga para registrarlo está en el primer comentario 👇
⚠️ Y mídelo siempre lejos de los coches.

#Ixtapaluca #Bachetón

## Primer comentario (fijarlo)

📏 Para participar necesitas una foto completa del bache y otra con la cinta métrica. Registro aquí 👉 https://bacheton-ixtapaluca.netlify.app/
Solo mayores de edad. Hasta 3 baches por teléfono y un premio por persona.
Esta promoción no está patrocinada, avalada ni administrada por Facebook/Meta.
[Pendiente de Carlos: liga a las bases y al aviso de privacidad]

## Voces

- Hechas aquí con **Kokoro**, un modelo de voz gratis y libre (licencia Apache 2.0, se puede usar en anuncios), con acento latinoamericano (es-419). No necesita cuenta ni pago.
- Vecino: voz `em_alex`. Vecina: voz `ef_dora`. Kokoro solo trae tres voces en español (dos de hombre y una de mujer), y suenan a voz sintética.
- Si alguna línea suena rara, se cambia el texto o la velocidad en `fuente/auto/audio/vo/lineas.tsv` y se vuelve a generar con `lines.py`.
- En el texto de la voz "Ixtapaluca" se escribe "Istapaluca" para que se pronuncie como en México.

| Archivo | Quién | Empieza en | Texto |
|---|---|---|---|
| auto1 | Vecino | 1.0 s | ¡Ya voy tarde, ya voy tarde! |
| auto2 | Vecino | 3.8 s | Uno… ¡ay, mi suspensión! |
| auto3 | Vecino | 7.75 s | ¡Nooo, lo acabo de lavar! |
| auto4 | Vecino | 13.2 s | Esto ya es videojuego… |
| auto5 | Vecino | 15.1 s | ¿Y este…? |
| auto6 | Vecino | 16.9 s | Este sí está para el Bachetón. |
| auto7 | Vecina | 20.0 s | ¡Mídelo y regístralo! |
| auto8 | Vecina | 21.9 s | Ganan los tres baches más grandes: |
| auto9 | Vecina | 24.0 s | dos mil, mil y quinientos pesos. |
| auto10 | Vecina | 26.0 s | Cierra el doce de diciembre. |

## Cifras y datos usados

Solo datos de las bases: premios $2,000, $1,000 y $500; ganan los 3 baches más grandes (largo × ancho); cierre sábado 12 dic 11:59 p. m.; liga de Netlify que compartió Carlos. El marcador "baches del camino" es parte del chiste, no es un dato.

## Archivos fuente

`fuente/auto/reel_auto.html` (animación), `fuente/auto/audio/synth.py` (efectos y música, incluye motor, tumbos e intermitentes), `fuente/auto/audio/vo/` (voces y `lineas.tsv`). La carpeta `fuente/auto/` trae todo lo que necesita (personaje y runtime).
