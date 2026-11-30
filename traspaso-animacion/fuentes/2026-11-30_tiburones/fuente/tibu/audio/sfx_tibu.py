"""SFX y música del Reel "Los tiburones existen desde antes que los árboles". Cuadros a 30 fps, iguales a tibu.html."""
import sys; sys.path.insert(0, '../../lib')
import numpy as np
import sfxlib as S
S.set_duration(895)
B = S.Bus(); f = S.sec
# gancho: golpe en el cuadro 0 y burbujas
B.add(S.thump(150, 60, .16), 0, -9); B.add(S.whoosh(.5, 300, 2400), 0, -16)
for fr in (10, 26, 44, 61): B.add(S.plip(), f(fr), -20, pan=(fr % 3 - 1) * .4)
# el contador rueda (tics) y cambia de era
for fr in (72, 75, 93, 96, 150, 153, 200, 203, 498, 501, 520, 524, 535, 539):
    B.add(S.blip(1200, .04), f(fr), -19)
for fr in (78, 99, 156, 206):
    B.add(S.pop(), f(fr), -12); B.add(S.blip(880, .07), f(fr) + .02, -16)
# cortes de escena
for fr in (92, 149, 199, 257): B.add(S.whoosh(.28, 500, 3200), f(fr) - .12, -15)
B.add(S.pop(), f(80), -11)                       # brota el árbol
for fr in (104, 116, 128): B.add(S.thump(70, 35, .3), f(fr), -6)   # pasos del dinosaurio
B.add(S.pop(), f(178), -14)                      # el vecino saluda
B.add(S.horn(), f(214), -20, pan=.4)            # Ixtapaluca
B.add(S.splash(), f(229), -20)
# suspenso: latidos que se aceleran
fr = 262.0; gap = 18.0
while fr < 336:
    B.add(S.thump(62, 40, .16), f(fr), -8); B.add(S.thump(55, 38, .12), f(fr + 5), -12)
    fr += gap; gap = max(9.0, gap - 2.2)
for fr in (262, 276, 300, 306): B.add(S.rattle(.12), f(fr), -18)
# revelación del bache antiguo
B.add(S.boom(), f(342), -7); B.add(S.splash(), f(344), -12); B.add(S.whoosh(.4, 3000, 400, False), f(342), -16)
for fr in range(388, 895, 92): B.add(S.splash(), f(fr), -24, pan=.3)
B.add(S.pop(), f(392), -12); B.add(S.quack(), f(402), -14)
# premios
B.add(S.whoosh(.5, 400, 3000), f(441), -13)
for fr in (504, 527, 543): B.add(S.coin(), f(fr), -9); B.add(S.thump(120, 60, .14), f(fr), -11)
for i in range(9): B.add(S.coin(), f(504 + (i % 3) * 20 + (i // 3) * 4 + 18), -20, pan=(i % 3 - 1) * .5)
B.add(S.ding(), f(545), -12)
for k, fr in enumerate((566, 572, 578)): B.add(S.thump(140 - k * 15, 60, .18), f(fr), -10); B.add(S.blip(880 + k * 220, .06), f(fr) + .03, -16)
# la vecina: pasos, globo, cinta y cono
for fr in range(604, 628, 7): B.add(S.tap(1.4), f(fr), -20, pan=.4)
B.add(S.pop(), f(614), -12); B.add(S.ratchet(.6), f(632), -11, pan=.2); B.add(S.ratchet(.4), f(646), -13, pan=.2); B.add(S.pop(), f(668), -14)
# cierre
B.add(S.whoosh(.6, 2400, 300, False), f(754), -12)
B.add(S.pop(), f(760), -12)
for k, fr in enumerate((772, 777, 782)): B.add(S.thump(140 - k * 15, 60, .18), f(fr), -10); B.add(S.blip(880 + k * 220, .06), f(fr) + .03, -16)
B.add(S.pop(), f(794), -11); B.add(S.chime(), f(796), -12)
sfx = B.out()
mus = S.music_bed([(0, 257, 'run'), (257, 342, 'soft'), (342, 444, 'level'), (444, 612, 'run'), (612, 756, 'level'), (756, 895, 'soft')], final_chord_at=796)
S.write(sfx, mus)
print('ok')
