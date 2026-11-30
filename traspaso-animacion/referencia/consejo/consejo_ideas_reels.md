# Consejo de ideas de Reels (29 nov 2026, madrugada)

Proceso: 7 ideas, 5 asesores independientes (Contrario, Primeros principios, Expansionista, Externo, Ejecutor), 5 revisiones anónimas entre pares y síntesis del presidente (skill llm-council).

## Pregunta y contexto

QUESTION FOR THE COUNCIL (answer in Spanish)

Which 3 of these 7 animated Reel ideas should we animate tonight for the "Bachetón Ixtapaluca 2026" contest? For each one you back, what must change so it hooks people in the first 2 seconds, gets shared and commented, and actually drives registrations? Which ones should be killed?

CONTEXT
- The page is "Red Vecinal Ixtapaluca", a new Facebook page in Ixtapaluca, Estado de México. It is a working-class, commuter municipality east of Mexico City.
  - About 113 followers on Nov 27.
  - Long-term goal: become a trusted civic neighbourhood page before the June 2027 election.
  - Content must stay non-political. Humor is about the potholes themselves, never about officials or government.
- The Bachetón is a contest for the 3 biggest potholes in Ixtapaluca.
  - Size is measured as length × width.
  - Prizes: $2,000, $1,000 and $500 MXN.
  - Closes Saturday Dec 12, 11:59 p.m. Winners are announced Dec 13.
  - Registration is only on the web page (bacheton-ixtapaluca.netlify.app). It requires a full photo of the pothole, a photo with a measuring tape, and colonia/street.
  - Adults only. Up to 3 potholes per phone, one prize per person.
- Real numbers so far:
  - About 230 ad clicks to the old link produced 1 real registration. The old link showed blank inside the Facebook app, which is now fixed with Netlify.
  - Ad budget is about 5,000 MXN/month.
  - Reels and Stories placements cost about $0.64 MXN per landing-page visit, versus $1.45 in the feed.
  - Most ad spend went to people 55+.
- Rules:
  - No "share to participate" or "tag a friend to participate".
  - No vote buying.
  - Never invent numbers or imply many people already participate. Only 1 registration exists.
  - Blur faces and plates in photos.
- Format and production:
  - Animated Reels, 20–30 s, 1080×1920, built in code (HTML/SVG + GSAP).
  - Brand characters: a "vecina" (ponytail, amber earrings) and a "vecino" (amber "RV" cap). Both wear a teal "Red Vecinal" vest and carry a measuring tape.
  - Palette: teal and amber.
  - Voices are not available tonight. Dialogue goes in comic speech bubbles plus synthesized SFX and chiptune music; voices get added later.
  - One Reel is already done, "Camino al trabajo". In it, the vecino runs to work at 6 a.m., hops potholes, a combi splashes him from a puddle, a video-game "baches esquivados" counter appears, he meets a giant pothole with a rubber duck floating in it, and the vecina gives the prizes and the link.
  - Capacity tonight: about 3 more Reels in ~3 hours.
- Trend research found these viral formats in Mexico:
  - Neighbours "decorating" potholes: trees planted in them, a coffin, a sofa on an open manhole (Tampico), coconuts (Nayarit), a mannequin or doll as a pothole guard (Nuevo León).
  - A pothole presented as a "cenote" with a zipline and "hot springs" (Ecatepec, Edomex; it mocked the government).
  - Neighbours celebrating the 6-month "anniversary" of a sinkhole (Michoacán).
  - Pigs swimming in a flooded pothole (Puebla).
  - "Tipos de personas" listicle formats.
  - POV commuting jokes.

THE 7 IDEAS
1. "Tipos de vecinos frente a un bache". Listicle: the one who dodges like an F1 driver, the one who puts a branch/tire in it "to warn", the one who names it and greets it every morning, the one who forgets and falls in, and the smart one who measures it and registers it in the Bachetón (can win $2,000). Ends with: "¿Cuál eres tú? Comenta el número."
2. "Tour por los 'cenotes' de Ixtapaluca". The vecina as a tour guide with a little flag presents potholes as tourist attractions: "el cenote de mi calle", "la alberca con patito", "el Gran Cañón". Ends with the twist: "El más grande gana $2,000 en el Bachetón".
3. "Feliz cumpleaños, bache". The neighbours throw a party for the pothole that has "been here so long": cake, candles, piñata, singing "las mañanitas". Twist: "Mejor regálale algo útil: regístralo en el Bachetón."
4. "Mide tu bache (y no, no es con la chancla)". How-to with humor. The vecino tries to measure with his foot, a chancla, then tortillas. The vecina shows the real 3 steps: full photo, photo with tape (length × width), register at the link.
5. "POV: vas en la combi en Ixtapaluca". Passengers bounce at every pothole, the tamal flies, the driver says "¡Agárrense!". A passenger sees a giant pothole out the window: "¡Ese gana el Bachetón!"
6. "¿Cómo me llamo?" The vecina and vecino ask followers to name them in the comments. Light link to the Bachetón.
7. "Lo que le ponemos al bache para avisar". Branch, tire, bucket, chair, doll. The vecina's final "best warning": measure it and register it in the Bachetón.

What is at stake: the contest has 13 days left and only 1 registration. Every Reel tonight costs production time, and a weak one wastes paid budget. The page needs both reach (followers) and registrations, without looking political or exploiting neighbours.

## Respuestas de los asesores (anónimas)

RESPUESTAS ANÓNIMAS DEL CONSEJO

**Response A:**
Top 3 por resultado/hora: #1, #4, #5. Descartar #2, #3, #6, #7. Reutilizar de "Camino al trabajo": rig vecino/vecina, fondo de calle con parallax, bache gigante con patito, contador videojuego, globos de texto, SFX chiptune, escena final con premios y link, timeline GSAP.
1. Tipos de vecinos (~25 s, ~70 min): más barato, misma calle y mismo bache repetido con variaciones de pose. 0–2 s gancho "Todos en Ixtapaluca somos uno de estos 5"; 2–5 s F1 esquivando; 5–8 s rama/llanta; 8–11 s "Buenos días, Bachito"; 11–14 s el que cae (splash reutilizado); 14–19 s la vecina mide con cinta; 19–25 s "¿Cuál eres? Comenta el número" + link. El 5 es el único con premio.
4. Mide tu bache (~25 s, ~60 min): más registros. 0–2 s pie y chancla volando; 2–6 s tortillas; 6–9 s vecina con cinta; 9–19 s los 3 pasos con íconos grandes; 19–25 s premios, link, fecha límite.
5. POV combi (~25 s, ~60 min): cabina SVG + 3 pasajeros, rebote en loop. 0–2 s "POV: Combi, 6 a.m." y tamal en el aire; 2–12 s tres baches, "¡Agárrense!"; 12–17 s bache gigante por la ventana, "¡Ese gana!"; 17–25 s vecina, premio, link.
Matar: #2 (3 escenarios distintos y riesgo de burla al gobierno), #3 (muchos assets nuevos, chiste flojo), #6 (no lleva a registros, plano sin voces), #7 (subconjunto del #1). Si falta tiempo, recortar #5.

**Response B:**
(Como vecino que no conoce el Bachetón ni la página.)
1 Tipos: frenaría con "el que lo saluda cada mañana" porque me reconozco; comentaría el número y lo mandaría a alguien ("eres el 2"). Pero el Bachetón aparece solo al final y no sé qué es ni dónde registrarme: hay que poner "Bachetón: concurso de baches" en pantalla.
2 Cenotes: "Bienvenidos al cenote de mi calle" me haría frenar; se entiende sin explicación; la más compartible, aunque se parece al meme de Ecatepec y no debe tocar autoridades.
3 Cumpleaños: llama la atención pero "regálale algo útil" confunde.
4 Mide tu bache: chancla y tortillas hacen reír y es la única que explica los 3 pasos, pero si empieza con alguien midiendo no hay gancho en 2 s. Es la que mueve registros.
5 POV combi: mi día a día; frenaría con el tamal volando; lo mandaría al grupo del trabajo. Sin el final del premio solo sería un meme.
6: nadie conoce a los personajes; matar. 7: lo mismo que la 1; matar o meter en la 1.
Mis 3: 5, 2, 4 (la 1 de reserva). En los primeros 2 s un golpe visual o texto grande, sin logo. Mostrar "BACHETÓN = concurso del bache más grande" fijo y un solo paso: "Registra el tuyo, link en comentarios".

**Response C:**
El riesgo es hacer tres reels graciosos sin registros: 230 clics y 1 registro; el cuello de botella es la fricción del formulario (foto completa, foto con cinta, colonia). Los anuncios se muestran a 55+ que quizá no suben fotos con cinta.
1. #4 Mide tu bache (animar, prioridad uno): el único que baja la fricción. Abrir en 0 s con chancla y tortilla, a los 6 s los 3 pasos con íconos grandes, URL en texto enorme, "mide con cinta, largo por ancho".
2. #1 Tipos (animar): mejor para comentarios. Máximo 4 tipos de 3 s, el 5 como cierre con info. No prometer "puedes ganar $2,000"; decir "premios de $2,000, $1,000 y $500".
3. #5 POV combi (animar): lo más cotidiano. Tamal volando a los 2 s, cartel del concurso en la ventana al final. Quitar cualquier gag que parezca burla del transporte público.
Matar: #2 (el referente se burlaba del gobierno; lo mejor ya está en "Camino al trabajo" con el patito), #3 (gracia débil), #7 (intégralo en el #1), #6 (no genera registros).
Medir: si ninguno sube registros en 3 días, el problema es el formulario, no el reel.

**Response D:**
Las 3 con más techo: 1, 2 y 7 fusionada con 4.
1 Tipos: formato con potencial de serie ("Tipos de vecinos en la combi / en la tienda / en el tianguis"). Gancho: empezar directo con el F1 esquivando y un letrero tipo "El que esquiva como Checo Pérez". El tipo 5 aspiracional con más peso.
2 Cenotes: identidad local; lo mismo que Ecatepec pero sin burlarse del gobierno; usar colonias reales que dé el usuario (nunca inventadas) para invitar a "el de mi calle es peor"; serie semanal de "destinos turísticos".
7+4: desfile de avisos absurdos (rama, llanta, cubeta, silla, muñeco) y luego "el mejor aviso es la cinta"; 3 pasos claros y link visible.
Descartar: 6 (no informa del Bachetón), 3 (no lleva a registrarse), 5 (ya cubierta por "Camino al trabajo", repetirla resta valor).

**Response E:**
El cuello de botella real es el embudo, no el guion: registrar exige salir a la calle y medir. El Reel debe empujar a una acción concreta: "sal con tu cinta y mide el bache de tu calle". Además el gasto fue a 55+ y el Reel gira en tareas de gente más joven. La pregunta correcta: qué idea mueve a alguien a medir y registrar en 13 días.
Animar: 4 (número 1, única que ataca el cuello de botella; gag en el segundo 0; cierre con tarjeta fija de 3 pasos y link legible y capturable; no burlarse de quien no sabe medir), 1 (más compartible; recortar a 4 tipos; el listo como desenlace; cambiar "comenta el número" por "¿cuál eres? cuéntanos tu bache"), 5 (mayor alcance, formato probado, rebote y "¡Agárrense!" en el primer segundo; el "¡Ese gana!" debe mandar a medir).
Matar: 6, 7 (redundante con la 1), 2 y 3 (imitan el cenote de Ecatepec que se burló del gobierno; guardarlas para después).
Regla común: un objetivo por Reel, link visible en los últimos 3 s, cero cifras inventadas.

MAPA DE RESPUESTAS (des-anonimizado)
- Response A = The Executor
- Response B = The Outsider
- Response C = The Contrarian
- Response D = The Expansionist
- Response E = The First Principles Thinker

REVISIONES DE PARES (5)

Revisión 1: La más fuerte: E (parte del cuello de botella real; 4 en primer lugar; reglas concretas). Mayor punto ciego: D (mete la 2 que imita el referente burlón del gobierno, deja fuera la única que explica los pasos; series sin presupuesto). Omitieron: el gancho visto por alguien de 55+; medir resultado / A/B; Reels sin audio: texto grande desde el segundo 0; página nueva sin prueba social; el registro necesita ayuda (ejemplo de foto con cinta); un solo registro hace delicado cualquier "ya participan"; orden de publicación en 13 días; mandar a Messenger para ayudar a quien no sabe medir.

Revisión 2 (sonido apagado): La más fuerte: E; C cercana; A la más ejecutable. Punto ciego: D (descarta la 5, ignora embudo y 55+); B no usa datos de costo. Omitieron: el gancho debe entenderse sin audio (globos y letreros grandes en el segundo 0; los SFX no pueden cargar el chiste); "Bachetón = concurso del bache más grande" fijo desde el inicio; el link en un Reel no se puede tocar: "liga en comentarios" + URL corta legible; razón para seguir la página; medir éxito por Reel.

Revisión 3 (confianza y riesgo político): La más fuerte: E; C cercana ("premios de $2,000, $1,000 y $500" en vez de prometer ganar). Punto ciego: D (cenotes como serie = riesgo máximo; colonias reales pueden leerse como denuncia). Omitieron: filtro explícito de neutralidad (ningún bache atribuido a autoridad); "comenta el número" no debe parecer participación obligada; seguridad física al medir en la vía pública (tráfico, de noche); privacidad; declarar quién organiza y cómo se elige a ganadores; mensaje honesto de que apenas arranca.

Revisión 4 (pauta): La más fuerte: E. Punto ciego: D. Omitieron: criterios para impulsar un Reel (retención 3 s, envíos y guardados); segmentación 25–45 en vez de 55+; un Reel de pauta puede tener un cierre CTA distinto; no prometer "gana $2,000" sin matiz en anuncios; probar 2 ganchos con poco gasto; medir clics a la liga; calendario de 13 días.

Revisión 5 (humor): La más fuerte: E; C casi igual; A mejor para producción. Punto ciego: D ("Checo Pérez", colonias reales sin fuente). Omitieron: si el humor cae en México: "tamal volando", "¡Agárrense!" y la chancla sí; "Checo Pérez", "cenote" y "Gran Cañón" dependen del meme. Los 55+ leen mal globos pequeños: subtítulos grandes; gancho mudo. El Reel debe nombrar "Red Vecinal" para que crezca la página. Falta KPI por Reel.

## Veredicto del presidente

**Dónde coincide:** la #4 "Mide tu bache" es la única que baja la fricción del embudo (230 clics, 1 registro). La #1 y la #5 tienen el apoyo de 4 de 5 asesores. La #6 se mata por unanimidad y la #7 se funde en la #1. Reglas comunes: un objetivo por Reel, la liga legible en los últimos 3 s y cero cifras inventadas.

**Dónde choca:** la #2 (cenotes) se queda fuera porque imita un referente que se burló del gobierno. La #5 entra, pero con un cierre distinto al de "Camino al trabajo". La #3 muere porque el chiste es flojo.

**Puntos ciegos:**
- Todo debe entenderse sin audio.
- Hay que segmentar 25–45 años.
- Poner "liga en comentarios" y la URL legible.
- Explicar qué es el Bachetón.
- Nombrar a Red Vecinal.
- No decir "ya participan".
- Decir "premios de $2,000, $1,000 y $500", nunca "puedes ganar".
- Agregar una nota de seguridad al medir.
- Definir un KPI por Reel.

**Luz verde, en este orden:**
1. **#4 Mide tu bache.** Gancho con letrero enorme "¿Mides tu bache así?". Cierre con tarjeta fija de 3 pasos.
2. **#1 Tipos de vecinos.** 4 tipos y el desenlace con el que mide y registra. CTA: "¿Cuál eres? Cuéntanos tu bache".
3. **#5 POV combi.** "POV: combi, 6 a. m.", con el tamal en el aire. El "¡Ese gana!" debe mandar a medir.

**Calificación del consejo (0–10):** #1 8 · #2 3 · #3 2 · #4 9.5 · #5 7 · #6 1 · #7 3.

## Investigación de tendencias (búsqueda web, 29 nov 2026)

Formatos virales en México sobre baches:
- Vecinos que "decoran" baches: árboles, un ataúd en Querétaro, un sillón en una coladera de Tampico, cocos en Nayarit, una muñeca o un maniquí "cuida baches" en Nuevo León.
- Baches presentados como "cenote, tirolesa y aguas termales" en Ecatepec. Se burlaba del gobierno; por eso no se usa.
- El "aniversario" de un socavón en Michoacán.
- Cerditos bañándose en un bache inundado en Puebla.

Fuentes:
- https://www.sdpnoticias.com/estados/edomex/video-cenote-en-ecatepec-tirolesa-y-aguas-termales-se-burlan-de-la-inaccion-del-gobierno-a-reparar-baches-y-fugas/
- https://www.adn40.mx/estados/pobladores-michoacan-festejan-6-meses-de-un-socavon-jap-especial
- https://www.adn40.mx/mexico/vecinos-ataud-bache-queretaro-lmo/
- https://www.milenio.com/virales/tampiquenos-ponen-sillon-en-coladera-abierta-del-cascajal-video
- https://www.adn40.mx/mexico/vecinos-nayarit-baches-cocos-sga
- https://www.posta.com.mx/nuevoleon/aparece-muneca-cuida-baches-en-nuevo-leon/v-vl1611935
- https://tiempo.com.mx/nacional/puebla-video-viral-cerditos-usar-bache-inundado-darse-chapuzon/
