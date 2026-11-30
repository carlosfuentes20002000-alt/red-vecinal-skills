# Camino al trabajo en coche · v2 (29 nov)
- `reel_camino_en_coche_v2_voz_1080x1920.mp4`: 22.2 s (antes 29 s), con voz Kokoro más rápida. Falta la aprobación de Carlos.
- Cambios: arranca con el coche ya en marcha (el gancho y la franja de premios desde el cuadro 0, primer bache a 1.3 s); tramos lentos acelerados; música sin silencios largos y a 143 BPM; coche guinda en lugar de amarillo.
- Cómo se hizo: `fuente/reel_auto.html` es la escena original con un "reloj deformado" (`WARP` en `warp.json`, generado por `warp.py`): cada tramo de la escena corre a otra velocidad y la boca se sincroniza con la duración real de cada voz. Sonido: `python audio/synth.py` desde `fuente/` (usa `warp.py`).
- Para render: copiar `personaje.js` y `runtime/` de `../fuente/auto/` junto al HTML.
