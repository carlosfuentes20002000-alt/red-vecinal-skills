# Traspaso: proyecto de animación de Reels

Paquete para abrir un proyecto nuevo de Claude Code dedicado solo a animar los Reels de Red Vecinal (vecina y vecino, HyperFrames/motionmaxxing, ffmpeg, voces y sonidos).

| Archivo | Qué es |
|---|---|
| `CONTEXTO.md` | Objetivo, personaje, reglas, flujo, render y mezcla, inventario de Reels, fechas, pendientes y trampas. **Es el archivo principal.** |
| `HERRAMIENTAS.md` | Skills, plugins, entorno de nube, sonido y voces: qué son y cómo instalarlos |
| `CLAUDE-animacion.md` | Reglas cortas para usar como `CLAUDE.md` |
| `personaje/` | Dibujo de la vecina y el vecino (`personaje.js`, `personajes.html`, imagen aprobada) |
| `fuentes/` | Código fuente de cada Reel (HTML, JS, Python, voces `.tsv`, `texto.md`, portadas); sin MP4, WAV ni `runtime/` |
| `referencia/` | Contexto de la mascota, ideas, guiones, y las 4 rondas del consejo |

## Pasos para Carlos
1. **Fusiona el PR** de este paquete en `red-vecinal-skills` (y el PR #7 de sonido, si quieres esa documentación). Así queda en `main`.
2. En Claude, crea el **proyecto nuevo** (por ejemplo "Animación Red Vecinal").
3. En el proyecto nuevo, conecta el repo `carlosfuentes20002000-alt/red-vecinal-skills`. Las skills y los plugins se cargan solos.
4. En **Project settings > Cloud environment** elige el entorno **"Red Vecinal (sonido)"** (permite Openverse y Hugging Face).
5. En las **instrucciones del proyecto** pega el contenido de `CLAUDE-animacion.md`, y en el primer mensaje pega o adjunta `CONTEXTO.md` y `HERRAMIENTAS.md`. Si el proyecto no ve la memoria de este, esa es la forma de pasarla.
6. Primer encargo sugerido: *"Lee `traspaso-animacion/CONTEXTO.md` y `HERRAMIENTAS.md`, corre `brand-intake` con la paleta y las imágenes de `personaje/`, y dime qué falta para cerrar los Reels de la lista de pendientes."*
7. Si quieres seguir con los MP4 y audios existentes: descarga la carpeta `contenido/animado/` del proyecto actual y súbela al nuevo. Si no, todo se puede regenerar desde `fuentes/`.
8. Para mejores voces: instala Voice Studio en tu computadora (ver `HERRAMIENTAS.md`, sección D).
9. Avisa al proyecto original cuando decidas fechas o versiones, para que actualice el calendario.

## Nota
No hay secretos ni claves en este paquete. El entorno "Red Vecinal (sonido)" vive en la cuenta de Carlos y no se puede copiar al repo.
