"""SFX y música del Reel "Tipos de vecinos frente a un bache". Cuadros a 30 fps, iguales a tipos.html."""
import sys; sys.path.insert(0, '../../lib')
import sfxlib as S
S.set_duration(690)
B = S.Bus(); f = S.sec
B.add(S.thump(160, 70, .12), 0, -11); B.add(S.pop(), f(1), -14)   # título completo desde el cuadro 0
B.add(S.pop(), f(4), -13); B.add(S.blip(880, .06), f(6), -16)   # franja del Bachetón
B.add(S.pop(), f(408), -12); B.add(S.whoosh(.2, 900, 2600), f(410), -18)   # el vecino echa aguas + aviso de seguridad
# etiquetas de cada tipo
for fr in (8, 102, 202, 302): B.add(S.blip(660, .07), f(fr), -13); B.add(S.blip(990, .07), f(fr) + .07, -15)
for fr in (100, 200, 300, 400): B.add(S.whoosh(.28, 400, 3200), f(fr) - .12, -14)
# 1. piloto de F1
B.add(S.whoosh(.9, 200, 2600), f(2), -13)
for fr in range(8, 52, 4): B.add(S.tap(1.25), f(fr), -15, pan=-.6 + (fr - 8) / 44 * 1.2)
B.add(S.whoosh(.35, 600, 3500), f(30), -12, pan=-.1)
B.add(S.skid(), f(52), -9, pan=.4)
B.add(S.pop(), f(66), -12); B.add(S.ding(1760), f(68), -16)
# 2. la llanta
B.add(S.whoosh(.3, 300, 1800), f(104), -15)
for fr in range(106, 128, 5): B.add(S.thump(90, 50, .09), f(fr), -16, pan=-.4 + (fr - 106) / 22 * .4)
B.add(S.bounce_thud(), f(131), -8); B.add(S.plip(), f(132), -12); B.add(S.thump(70, 40, .12), f(138), -14)
B.add(S.whoosh(.2, 700, 3000), f(140), -14); B.add(S.jump_bloop(), f(148), -15)
B.add(S.pop(), f(150), -12)
# 3. Bachito
B.add(S.pop(), f(220), -12)
B.add(S.bloop(420, 900, .14), f(234), -12); B.add(S.bloop(460, 980, .14), f(237), -14)
B.add(S.click(), f(267), -10)
B.add(S.chime(1318.5), f(258), -16)
# 4. el que siempre cae
for fr in range(308, 340, 8): B.add(S.tap(1.0), f(fr), -15, pan=-.4 + (fr - 308) / 32 * .4)
B.add(S.blip(1200, .05), f(318), -24); B.add(S.blip(1400, .05), f(330), -24)   # el teléfono
B.add(S.whoosh(.45, 2400, 250, False), f(343), -11)
B.add(S.splash(), f(352), -6); B.add(S.sink(), f(355), -10)
for fr in (362, 371, 380): B.add(S.bloop(300, 620, .1), f(fr), -15)
B.add(S.bloop(500, 1200, .16), f(370), -12); B.add(S.pop(), f(374), -12)
# 5. el que lo mide y lo registra
B.add(S.chime(), f(402), -15)
B.add(S.ratchet(.62), f(412), -8, pan=-.2); B.add(S.pop(), f(430), -13)
B.add(S.ratchet(.42), f(436), -9, pan=.25); B.add(S.pop(), f(448), -13)
B.add(S.shutter(), f(459), -6)
B.add(S.success(), f(474), -9); B.add(S.coin(), f(476), -14)
# cierre
B.add(S.whoosh(.6, 2400, 300, False), f(518), -12)
B.add(S.pop(), f(524), -12); B.add(S.whoosh(.25, 600, 2800), f(528), -17)
for k, fr in enumerate((546, 552, 558)): B.add(S.thump(140 - k * 15, 60, .18), f(fr), -10); B.add(S.blip(880 + k * 220, .06), f(fr) + .03, -16)
B.add(S.blip(700, .07), f(568), -15)
B.add(S.pop(), f(588), -12); B.add(S.pop(), f(576), -11); B.add(S.chime(), f(578), -12)
B.add(S.blip(600, .06), f(590), -18); B.add(S.pop(), f(598), -14)
B.add(S.tap(1.6), f(642), -18); B.add(S.tap(1.8), f(648), -18)
sfx = B.out()
mus = S.music_bed([(0, 100, 'run'), (100, 400, 'level'), (400, 520, 'run'), (520, 690, 'soft')], final_chord_at=576)
S.write(sfx, mus)
print('ok')
