# Guion para grabar o generar las voces: Reel de los tiburones

Un audio por línea (WAV o MP3), con el nombre indicado. Sin música ni ruido de fondo, y sin silencio largo al principio o al final. La duración es la máxima aproximada: si te pasas por menos de medio segundo no hay problema.

Pronunciación: di "Ixtapaluca" normal. (Si usas una voz de computadora que lo diga mal, escríbelo "Istapaluca".)

## Narrador (voz de hombre, tono de dato curioso, seguro y con un poco de misterio)

| Archivo | Línea | Duración máx. | Cómo decirla |
|---|---|---|---|
| t1 | Los tiburones existen desde antes que los árboles. | 2.9 s | Gancho: directo, con fuerza, como noticia sorprendente |
| t2 | Desde antes que los dinosaurios. | 1.8 s | Un poco más arriba que la anterior |
| t3 | Desde antes que los humanos. | 1.5 s | Igual, subiendo |
| t4 | Desde antes que Ixtapaluca. | 1.6 s | Con sonrisa, como remate de broma |
| t5 | Pero hay algo que se siente igual de antiguo… | 2.5 s | Bajo y lento, suspenso |
| t6 | el bache de tu calle. | 1.5 s | Revelación, con énfasis en "bache" |
| t9 | Bachetón Ixtapaluca: premios de quinientos, mil… ¡y dos mil pesos! Para los tres baches más grandes. | 5.6 s | Anuncio, con energía; sube en "¡y dos mil pesos!" |
| t11 | De día, desde la banqueta y con alguien que te eche aguas. | 3.0 s | Tono de consejo amable, claro |
| t12 | Cierra el doce de diciembre, antes de que cumpla otro millón de años. | 4.5 s | Cierre con humor; "otro millón de años" más lento |

## Vecino (voz de hombre, sorprendido y divertido)

| Archivo | Línea | Duración máx. | Cómo decirla |
|---|---|---|---|
| t7 | ¡Ya hasta tiene tiburón! | 1.5 s | Asombro, riendo |

## Vecina (voz de mujer, animada)

| Archivo | Línea | Duración máx. | Cómo decirla |
|---|---|---|---|
| t10 | ¡Mídelo y regístralo! | 1.5 s | Alegre, convencida |

## Si usas Edge-TTS (gratis, en tu computadora)

Necesitas Python. En una terminal:

```
pip install edge-tts
edge-tts --voice es-MX-JorgeNeural --rate=+8% --text "Los tiburones existen desde antes que los árboles." --write-media t1.mp3
```

Repite cambiando el texto y el nombre de archivo para cada línea. Voces: narrador y vecino `es-MX-JorgeNeural`, vecina `es-MX-DaliaNeural`.
