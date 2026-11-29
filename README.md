# red-vecinal-skills

Estas son las skills de Claude Code para el contenido y la estrategia de Red Vecinal Ixtapaluca. Viven en `.claude/skills/` y se cargan solas al abrir el repo en Claude Code.

## Qué incluye

| Skill | Para qué | Origen (licencia) |
|---|---|---|
| `insurgent-campaign` | Campañas con poco presupuesto: comunidad, movilización, referidos y coaliciones. Incluye reglas para impulsar publicaciones, prueba de incrementalidad y métricas sin vanidad | [bencium/bencium-marketplace](https://github.com/bencium/bencium-marketplace) @ `00261c1` (MIT) |
| `fb-post-writer` | Escribir una publicación de Página con 10 fórmulas de gancho, según el objetivo | [sergebulaev/facebook-skills](https://github.com/sergebulaev/facebook-skills) @ `4e2b1fa` (MIT) |
| `fb-content-planner` | Plan semanal de la Página | ídem |
| `fb-engagement-drafter` | Responder comentarios y quejas | ídem |
| `fb-hook-extractor` | Desarmar una publicación que funcionó para reusar su estructura | ídem |
| `fb-humanizer` | Aprender la voz de la página y quitar los rasgos de IA. Incluye una auditoría antes de publicar | ídem |
| `fb-page-optimizer` | Revisar la Página: perfil, botones y textos | ídem |
| `fb-audience-insights` | Analizar a quienes comentan (pegando los comentarios) | ídem |
| `fb-repurposer` | Adaptar una pieza a otros formatos | ídem |
| `contagious` | Puntuar qué tan compartible es una pieza (STEPPS de Jonah Berger) | [wondelai/skills](https://github.com/wondelai/skills) @ `c376781` (MIT) |
| `made-to-stick` | Puntuar qué tan memorable es un mensaje (SUCCESs de Chip y Dan Heath) | ídem |
| `influence-psychology` | Principios de persuasión de Cialdini | ídem |

Las referencias compartidas de `facebook-skills` están en `.claude/references/`: fórmulas de gancho, heurísticas del algoritmo, perfil de voz y banco de historias. Las licencias originales están en `licencias/`.

## Ajustes respecto al original
- No se copió `lib/` de facebook-skills. Por eso no hay publicación por Publora ni lectura por Apify. Las skills entregan el borrador y la publicación se hace por Windsor, siempre con aprobación. Para analizar comentarios, pégalos.
- `.claude/references/voice-profile.md` y `story-bank.md` están vacíos. Para llenarlos con la voz de Red Vecinal, pide: "fb-humanizer --mode profile" con 3 a 5 publicaciones reales de la página.

## Cómo actualizar
Vuelve a copiar la carpeta de la skill desde el repo de origen y cambia el commit en esta tabla.
