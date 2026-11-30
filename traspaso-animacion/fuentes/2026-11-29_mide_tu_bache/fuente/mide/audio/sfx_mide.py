"""SFX y música del Reel "Mide tu bache". Cuadros a 30 fps, iguales a mide.html."""
import sys; sys.path.insert(0, '../../lib')
import sfxlib as S
S.set_duration(735)
B = S.Bus(); f = S.sec
# gancho: palabras que aparecen
B.add(S.thump(160, 70, .14), 0, -10); B.add(S.pop(), 0.01, -11); B.add(S.whoosh(.25, 600, 3000), f(5), -16); B.add(S.pop(), f(8), -13)
# chancla: aparece, 3 vueltas, conteo y se hunde
B.add(S.pop(), f(4), -12)
for fr in (10, 24, 38): B.add(S.flip(), f(fr), -10, pan=-.1)
for fr in (20, 34): B.add(S.tap(1.3), f(fr), -6)
for fr, hz in ((20, 660), (34, 784), (48, 988)): B.add(S.blip(hz, .09), f(fr) + .02, -12, pan=.2)
B.add(S.splash(), f(48), -10); B.add(S.plip(), f(52), -12); B.add(S.sink(), f(54), -8)
B.add(S.jump_bloop(), f(51), -16)            # el vecino se espanta
B.add(S.pop(), f(54), -13)                   # globo "¡Mi chancla!"
# la vecina llega caminando
for fr in range(68, 100, 8): B.add(S.tap(1.0), f(fr), -15, pan=.45)
B.add(S.whoosh(.5, 300, 2400, False), f(74), -16)
B.add(S.pop(), f(106), -12)                  # "¡Así no cuenta!"
# paso 1
B.add(S.whoosh(.3, 500, 3000), f(148), -16); B.add(S.pop(), f(150), -14)
B.add(S.shutter(), f(195), -6); B.add(S.coin(), f(204), -13)
B.add(S.pop(), f(244), -12)   # "¡Yo te echo aguas!"
# paso 2: cinta
B.add(S.whoosh(.3, 500, 3000), f(234), -16); B.add(S.pop(), f(236), -14)
B.add(S.ratchet(.72), f(240), -8, pan=-.2); B.add(S.pop(), f(262), -13)
B.add(S.ratchet(.52), f(276), -9, pan=.2); B.add(S.pop(), f(292), -13)
B.add(S.shutter(), f(325), -6); B.add(S.coin(), f(334), -13)
# paso 3: registro en el teléfono
B.add(S.pop(), f(380), -14); B.add(S.whoosh(.35, 400, 2600), f(382), -13)
B.add(S.ratchet(.3), f(402), -13, pan=-.4)   # el vecino saca su cinta
B.add(S.click(), f(433), -8); B.add(S.success(), f(438), -9); B.add(S.coin(), f(448), -13)
# cierre
B.add(S.whoosh(.6, 2400, 300, False), f(468), -12)
B.add(S.pop(), f(474), -12); B.add(S.whoosh(.25, 600, 2800), f(480), -18)
for k, fr in enumerate((490, 496, 502)): B.add(S.thump(140 - k * 15, 60, .18), f(fr), -10); B.add(S.blip(880 + k * 220, .06), f(fr) + .03, -16)
B.add(S.blip(700, .07), f(512), -15)
B.add(S.pop(), f(522), -11); B.add(S.chime(), f(524), -12)
B.add(S.blip(600, .06), f(536), -18); B.add(S.pop(), f(548), -14)
B.add(S.splash(), f(600), -14); B.add(S.bloop(), f(604), -12); B.add(S.quack(), f(616), -9); B.add(S.quack(), f(654), -11)
B.add(S.tap(1.6), f(640), -18); B.add(S.tap(1.8), f(648), -18)
sfx = B.out()
mus = S.music_bed([(0, 148, 'run'), (148, 468, 'level'), (468, 735, 'soft')], final_chord_at=522)
S.write(sfx, mus)
print('ok')
