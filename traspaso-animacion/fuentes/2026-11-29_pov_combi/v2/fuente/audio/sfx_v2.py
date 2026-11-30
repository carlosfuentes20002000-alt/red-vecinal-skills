"""SFX y música del Reel "POV: vas en la combi en Ixtapaluca". Cuadros a 30 fps, iguales a combi.html."""
import sys; sys.path.insert(0, '../../lib')
import numpy as np
import sfxlib as S, json
sys.path.insert(0, '..'); from warp import s2o
S.sec = s2o; S.BEAT = 0.42
W = json.load(open('../warp.json')); S.DUR = W['total']; S.N = int(S.DUR * S.SR)
B = S.Bus(); f = S.sec
B.add(S.thump(160, 70, .12), 0, -11); B.add(S.pop(), f(1), -14)   # título completo desde el cuadro 0
B.add(S.blip(880, .06), f(7), -17)   # franja de premios
# motor: andando hasta que frena (cuadro 232) y luego en ralentí hasta el cierre
run = S.engine_idle(f(236), 62); run = run * np.linspace(1, .5, len(run)) ** 1.5
B.add(run, 0, -13)
B.add(S.engine_idle(S.DUR - f(232), 44), f(232), -21)
B.add(S.horn(), f(1), -16, pan=.4)
B.add(S.pop(), f(2), -12)
for b in (12, 84, 136):
    B.add(S.bounce_thud(), f(b + 2), -5); B.add(S.rattle(.32), f(b + 3), -13, pan=-.3); B.add(S.rattle(.25), f(b + 5), -15, pan=.3)
    B.add(S.pop(), f(b + 3), -13)
# tamal
B.add(S.whoosh(.5, 400, 2600), f(13), -14)
B.add(S.pop(), f(16), -12)   # ¡Mi tamal!
B.add(S.thump(220, 110, .08), f(44), -10); B.add(S.bloop(700, 400, .1), f(45), -15)
for fr in (56, 61, 66, 71): B.add(S.blip(1250 - (fr - 56) * 8, .05), f(fr), -19, pan=-.4)   # risita
B.add(S.pop(), f(92), -12)
# frenón y bache gigante
B.add(S.skid(), f(204), -15, pan=.2)
B.add(S.bloop(500, 1300, .14), f(206), -12); B.add(S.pop(), f(208), -12)
B.add(S.quack(), f(240), -13); B.add(S.quack(), f(292), -15)
B.add(S.pop(), f(266), -12)
# tarjeta del Bachetón
B.add(S.whoosh(.3, 500, 3000), f(300), -15); B.add(S.pop(), f(302), -12)
for k, fr in enumerate((322, 332, 342)): B.add(S.blip(660 + k * 200, .07), f(fr), -14)
B.add(S.whoosh(.3, 2600, 500, False), f(396), -16)
# el vecino saca su cinta sentado
B.add(S.pop(), f(400), -12); B.add(S.ratchet(.4), f(406), -10, pan=.3); B.add(S.ratchet(.3), f(456), -14, pan=.3)
# cierre
B.add(S.whoosh(.6, 2400, 300, False), f(468), -12)
B.add(S.pop(), f(474), -12); B.add(S.whoosh(.25, 600, 2800), f(482), -17)
for k, fr in enumerate((490, 496, 502)): B.add(S.thump(140 - k * 15, 60, .18), f(fr), -10); B.add(S.blip(880 + k * 220, .06), f(fr) + .03, -16)
B.add(S.blip(700, .07), f(514), -15)
B.add(S.pop(), f(524), -11); B.add(S.chime(), f(526), -12)
B.add(S.blip(600, .06), f(538), -18); B.add(S.pop(), f(548), -14); B.add(S.pop(), f(556), -12)
B.add(S.tap(1.6), f(602), -18); B.add(S.tap(1.8), f(608), -18)
sfx = B.out()
mus = S.music_bed([(0, 236, 'run'), (236, 468, 'level'), (468, 700, 'soft')], final_chord_at=None)
S.write(sfx, mus)
print('ok')
