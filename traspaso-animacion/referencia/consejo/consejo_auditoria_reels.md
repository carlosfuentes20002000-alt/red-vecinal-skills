# Consejo, ronda 2: auditoría de los Reels ya animados

Fecha: 29 de noviembre de 2026, de madrugada (encargo nocturno de Carlos).
Método: skill llm-council. Cinco asesores (contrario, primeros principios, expansionista, forastero y ejecutor) vieron las hojas de contacto y los guiones de "Mide tu bache", "Tipos de vecinos" y "POV combi". Después se revisaron entre sí de forma anónima, y un presidente dio el veredicto.

Pregunta: ¿cuáles están listos para publicarse, cuál es el arreglo más importante de cada uno, qué riesgos hay, en qué orden publicarlos y a cuál ponerle anuncio?

## En qué coincidió el consejo

- El anuncio va a **Mide tu bache**, porque es el único que enseña el formulario real.
- Los tres Reels enseñaban lo contrario de su aviso de seguridad. En Mide y Tipos se medía de noche, y en Combi el vecino se bajaba a medir gritando "¡Bajan!". Además, el aviso "lejos de los coches" salía en letra chica y al final.
- Combi y Tipos empezaban con el título a medio armar, así que el primer cuadro no se entendía sin sonido.
- El gasto va solo a Reels e Historias, de 18 a 54 años, y nada a mayores de 55.
- Un concurso con premios en efectivo, en una página nueva y con una liga netlify.app que pide teléfono y calle puede parecer fraude si nadie dice quién organiza.

## En qué no coincidió

- **Mide:** convence a quien ya está interesado, pero no detiene a quien va pasando, porque los premios salían hasta el segundo 16.5.
- **Tipos:** el expansionista lo publicaba así. Los demás no, porque el concurso salía hasta el segundo 17.3 y el cierre pedía un comentario en vez de un registro.
- **Combi:** tiene el mejor gancho y es el más local, pero era el peor ejemplo de seguridad. Sin el "¡Bajan!", queda como candidato a segundo anuncio.

## Lo que ya se arregló (borrador 2)

Nota: la ronda 3 encontró que el "día" del borrador 2 todavía parecía de noche y que el aviso había perdido "lejos de los coches". Ver `consejo_verificacion_reels.md`.

| Reel | Arreglos hechos |
|---|---|
| Mide tu bache | Pasa de día (cielo claro, sol, sin la luz del poste). Cono junto al bache. La vecina dice "¡Yo te echo aguas! 👀". Franja "Bachetón: premios de $2,000, $1,000 y $500" desde el segundo 0.2. Aviso grande "Mide de día y con alguien que te eche aguas". Cierre con "11:59 p. m." que se queda más tiempo en pantalla (el Reel dura 24.5 s). Versión para anuncio con "Toca «Más información»" en lugar de "Liga en comentarios". |
| Tipos de vecinos | Título completo desde el cuadro 0. Franja "Bachetón: concurso de los baches más grandes · Premios de $2,000, $1,000 y $500" desde el segundo 0.1. De día, con cono, y el aviso de seguridad mientras la vecina mide. Cierre "¿Ya mediste tu bache? Regístralo 👇" y "11:59 p. m.". El "¿cuál eres?" queda solo en el texto de la publicación, sin números. |
| POV combi | El vecino ya no se baja: se queda sentado, saca su cinta y dice "Este fin lo mido, de día y con alguien que me eche aguas 📏". Título completo desde el cuadro 0. Globo "¡Mi tamal! 😱" para que se entienda qué vuela. Aviso de seguridad grande en el cierre, "11:59 p. m." y cierre 2 s más largo (dura 23.3 s). |

## Puntos ciegos que encontró la revisión

- **Saber qué Reel trae registros:** con una sola liga no se puede. Se puede usar una liga por Reel (por ejemplo `?r=mide`) o agregar al formulario la pregunta "¿Dónde lo viste?". La liga de los anuncios no se cambia hasta que Carlos actualice `Codigo_v2.gs` y confirme un registro de prueba.
- **Quién organiza y cómo se gana:** falta decir quién organiza, quién paga, cómo se verifican las medidas, qué pasa con las fotos trucadas y cómo se entrega el premio. Eso también sirve para el "Pagado por" si Meta lo pide.
- **Primer comentario:** faltan la liga a las bases, el aviso de privacidad y la aclaración "Esta promoción no está patrocinada, avalada ni administrada por Facebook/Meta".
- **Voces:** si se resube un Reel con voz, se pierden los comentarios y lo que el anuncio ya aprendió. Recomiendan publicarlos sin voz.
- **Calendario:** la gente mide de día y en fin de semana. El 12 de diciembre es el día de la Virgen de Guadalupe, así que el último llamado fuerte va el viernes 11.

## Orden y anuncio que recomienda el consejo

1. Lunes 30 de noviembre: Mide tu bache, con anuncio un día de prueba.
2. Miércoles 2 de diciembre: POV combi.
3. Viernes 4 de diciembre: Tipos de vecinos, sin anuncio.
4. Jueves 10 de diciembre: Camino al trabajo.
5. Viernes 11 de diciembre: último llamado.

El gasto se concentra el 5 y 6 y el 10 y 11 de diciembre. Si para el sábado 5 Mide no trae registros, el anuncio pasa a Combi. Si unas 100 visitas a la página del Bachetón no dan ningún registro, hay que dejar de pagar, porque entonces falla la confianza y no el Reel.

Nada se publica sin el visto bueno de Carlos. El hilo del calendario decide las fechas finales.

## Lo primero que hay que hacer

Antes de aprobar: abrir la liga desde la app de Facebook en un Android sencillo con datos, registrar un bache de prueba con 2 fotos pesadas y confirmar que llega a la hoja.

## Calificaciones

| Reel | Ronda 1 (idea) | Después de la auditoría (borrador 1) |
|---|---|---|
| Mide tu bache | 9.5 | 8 |
| POV combi | 7 | 7.5 |
| Tipos de vecinos | 8 | 7 |

Las calificaciones de la auditoría son del borrador 1. Los arreglos de la tabla de arriba atienden el arreglo principal que el consejo pidió para cada Reel, pero no se volvió a calificar el borrador 2.
