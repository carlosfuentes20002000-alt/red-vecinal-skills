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
| `brand-intake` | Convierte la paleta y el estilo de Red Vecinal en `brand.md` y `MOTION.md`, que las skills de motion leen antes de animar. Es el primer paso | [charlie947/motion-graphics-skills](https://github.com/charlie947/motion-graphics-skills) @ `229022e` (MIT) |
| `reel-export` | Pasa cualquier video a Reel 1080×1920 con texto en zona segura, H.264 y revisión con ffprobe | ídem |
| `motion-effects`, `animated-chart`, `milestone-reveal`, `loop-cover`, `title-sequence-3d`, `vox-explainer`, `launch-video` | Animaciones en HTML: efectos, gráficas que se mueven, revelar un número real (por ejemplo, registros o seguidores), portadas en loop, intro 3D, explicador estilo documental y video de lanzamiento | ídem |
| `motion-brief-writer`, `motion-prompt-writer`, `reference-to-motion` | Convertir una idea o un Reel de referencia en un brief preciso, sin inventar cifras | ídem |
| `motionmaxxing` | Dirección de motion de nivel profesional, con runtime GSAP y revisión del render con scripts (`look.py`, `lint.mjs`). Requiere Node 22+, Chrome y ffmpeg. La voz con ElevenLabs es opcional (`ELEVENLABS_API_KEY`) | [Tejashmakwana/motionmaxxing](https://github.com/Tejashmakwana/motionmaxxing) @ `8c8ec0f` (Apache-2.0). Se copió sin `docs/` (20 MB de demos) |
| `canvas-design` | Pósters y piezas fijas (PNG o PDF) con filosofía de diseño y fuentes incluidas | [anthropics/skills](https://github.com/anthropics/skills) @ `e4bb5d9` (Apache-2.0) |
| HyperFrames (plugin) | Reels y video desde HTML: contrato de render, CLI, subtítulos, overlays y registro de bloques. Se instala como plugin desde `.claude/settings.json` y se actualiza con cada versión de HeyGen | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) (Apache-2.0) |
| `tendencias-a-reels` | Busca lo que está en tendencia en México, elige lo que encaja con Red Vecinal y lo convierte en guiones de Reel propios para aprobación | Propia |
| `tt-trend-mapper`, `tt-hook-scripter`, `tt-caption-writer`, `tt-content-planner`, `tt-repurposer`, `tt-humanizer`, `tt-profile-optimizer`, `tt-audience-insights` | Skills de TikTok y Reels: encaje y ciclo de vida de una tendencia, ganchos de 3 segundos, textos, plan semanal y adaptación entre formatos | [sergebulaev/tiktok-skills](https://github.com/sergebulaev/tiktok-skills) @ `ba2f700` (MIT) |
| Google News Trends (MCP) | Búsquedas en tendencia de Google por país (`geo="MX"`) y noticias por lugar. Gratis. Se configura en `.mcp.json` y requiere `uv` | [jmanek/google-news-trends-mcp](https://github.com/jmanek/google-news-trends-mcp) v0.2.10 (MIT) |
| last30days (plugin) | Lo más comentado de los últimos 30 días en TikTok, YouTube y Reddit. Instagram y TikTok completos piden `SCRAPECREATORS_API_KEY` (10,000 consultas gratis, luego de pago) | [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) (MIT) |
| `ig-viral`, `ig-reel`, `ig-caption`, `ig-carousel`, `ig-story`, `ig-plan`, `ig-audit`, `ig-profile`, `ig-reply`, `ig-comment`, `ig-dm`, `ig-repurpose`, `ig-human` | Instagram: buscar los Reels que superan a su propia cuenta (múltiplo de vistas), 26 fórmulas de gancho calificadas, textos, carruseles, Historias y plan semanal. Gratis y sin claves | [Jakeschincariol/instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill) @ `d03c56b` (MIT) |
| `video-structure-analyzer` | Desarmar un video viral toma por toma y sacar una plantilla y un brief para recrear su estructura sin copiarlo. El texto original está en chino; la salida va en español | [sharon-laicc/viral-video-decomposer](https://github.com/sharon-laicc/viral-video-decomposer) @ `3409359` (MIT). Se copió `skill/` sin ejemplos ni `agents/` |
| `inspect-context`, `find-bloat`, `context-health`, `slim-instructions`, `token-forecast`, `mcp-audit`, `suggest-split`, `history-trim` | Ahorro de tokens: muestran qué llena el contexto (skills, conectores, CLAUDE.md), qué sobra y cuándo conviene empezar una sesión nueva. Todas son manuales (`disable-model-invocation`): no gastan tokens hasta que se piden, por ejemplo con `/inspect-context` | [msiShariful/claude-token-inspector](https://github.com/msiShariful/claude-token-inspector) @ `9ad20fa` (MIT). Se copiaron solo las skills, sin el plugin |
| `earshot` | Genera efectos de sonido con código (pasos, whooshes, clics, ambientes) y los escucha para calificarlos. Necesita instalar la herramienta aparte: `pip install "earshot @ git+https://github.com/Leonxlnx/earshot"` (el nombre `earshot` en PyPI es de otro proyecto). Para calificar sonidos descarga unos 1.1 GB de modelos. Probado en la nube el 30 nov 2026 (ver «Sonido en la nube») | [Leonxlnx/earshot](https://github.com/Leonxlnx/earshot) @ `7a7f7c5` (MIT). Solo las skills, sin el paquete |
| `real-sound` | Banda sonora de un video con grabaciones reales con licencia (una pista de música, foley y ambientes), colocada en los cuadros clave, medida y masterizada. Es el "RealSFX". Usa la herramienta `earshot` | ídem |
| `foley` | Pone efectos de sonido a un video: encuentra los momentos que los necesitan, baja sonidos CC0 de [Openverse](https://openverse.org) (sin cuenta, unas 200 consultas al día), los coloca en su cuadro con ffmpeg y revisa el desfase. Lista la página de origen de cada sonido | [ekcheungAI/foley-skill](https://github.com/ekcheungAI/foley-skill) @ `63afb7e` (MIT) |

Las referencias compartidas de `facebook-skills` están en `.claude/references/`: fórmulas de gancho, heurísticas del algoritmo, perfil de voz y banco de historias. Las licencias originales están en `licencias/`.

## Sonido en la nube (probado el 30 nov 2026)

Entorno «Red Vecinal (sonido)». Resultado de la prueba:

- **Openverse (`foley`): funciona.** `fetch_cc0.py "punch impact"` bajó 4 efectos CC0 de Freesound. Hosts necesarios: `api.openverse.org`, `cdn.freesound.org`, `freesound.org`. Dos limitaciones: a veces un archivo da 403 al azar (solo se salta; repetir la consulta lo baja) y Openverse responde 429 si se hacen muchas consultas seguidas (unas 20 por minuto): esperar un minuto y repetir. No cambiar el User-Agent para saltarse un 403.
- **Earshot (`earshot`, `real-sound`): funciona.** `pip install "earshot @ git+https://github.com/Leonxlnx/earshot"` instala; para calificar sonidos hay que agregar el extra: `pip install "earshot[listen] @ git+https://github.com/Leonxlnx/earshot"` (incluye torch, unos 2 GB). Luego `earshot doctor --fetch` baja los modelos (1.1 GB, unos 2 minutos). Hosts necesarios además de `huggingface.co`: `cdn-lfs.hf.co`, `cas-bridge.xethub.hf.co`, `cas-server.xethub.hf.co`, `transfer.xethub.hf.co` y `us.aws.cdn.hf.co`. Sin `cas-server` y `us.aws.cdn` la descarga falla con 403.
- Prueba completa: `earshot make` generó un golpe y `earshot rank` calificó 5 sonidos (4 de Openverse y 1 generado); el mejor obtuvo «strong».
- El entorno se instala de nuevo en cada sesión; conviene agregarlo al script de preparación del entorno si se usa seguido. Todo lo que `earshot` califica es una medición, no escucha humana: Carlos debe oír el resultado una vez.

## Ajustes respecto al original
- Las referencias de tiktok-skills van en `.claude/references/tiktok/` (son distintas a las de Facebook) y sus rutas se ajustaron. Tampoco se copió su `lib/` (Apify y Publora).
- No se copió `lib/` de facebook-skills. Por eso no hay publicación por Publora ni lectura por Apify. Las skills entregan el borrador y la publicación se hace por Windsor, siempre con aprobación. Para analizar comentarios, pégalos.
- `.claude/references/voice-profile.md` y `story-bank.md` están vacíos. Para llenarlos con la voz de Red Vecinal, pide: "fb-humanizer --mode profile" con 3 a 5 publicaciones reales de la página.

## Diseño: orden sugerido
1. Corre `brand-intake` una vez con la paleta de marca (TEAL `#0F7C86`, TEAL_D `#0B4F57`, INK `#0B2A30`, AMBER `#F4B740`, OFF `#F2F6F5`) y 3 a 5 imágenes vigentes.
2. Para una imagen fija, usa `canvas-design` o el flujo HTML → PNG de siempre, a 1080×1350.
3. Para un Reel, escribe el brief con `motion-brief-writer`, constrúyelo con HyperFrames o `motionmaxxing` y termínalo con `reel-export`.

## Cómo actualizar
Vuelve a copiar la carpeta de la skill desde el repo de origen y cambia el commit en esta tabla.
