"""T3-17 şekilleri: MESFET yapısının dört kuşağı, kendi hizalanan kapı adımları, kaynak direnci."""
from t3_16 import *


def kat(a, x0, x1, y0, y1, c, al=1., z=2):
    a.fill_between([x0, x1], y0, y1, color=c, alpha=al, lw=0, zorder=z)


if __name__ == '__main__':
    fig, ax = plt.subplots(2, 2, figsize=(9.6, 5.6)); A = ax.flat; N = [T('1. kuşak: kanal doğrudan tabanda', '1st: channel right on the substrate'), T('2. kuşak: tampon katman', '2nd: buffer layer'), T('3. kuşak: temas altında n⁺', '3rd: n⁺ under the contacts'), T('4. kuşak: çukur (recess) kapı', '4th: recessed gate')]
    for i, a in enumerate(A):
        kat(a, 0, 100, 0, 14, GR, .3); a.text(50, 7, T('yarı yalıtkan taban', 'semi-insulating substrate'), ha='center', va='center', fontsize=10, color=GR)
        if i: kat(a, 0, 100, 14, 22, MOR, .25); a.text(50, 18, T('tampon', 'buffer'), ha='center', va='center', fontsize=10, color=MOR)
        else: kat(a, 0, 100, 14, 22, GR, .3)
        kat(a, 0, 100, 22, 32, COB, .3); a.text(12 if i == 3 else 50, 27, T('n kanal', 'n channel'), ha='center', va='center', fontsize=10, color=COB); u = 32; g0 = 32
        if i > 1: kat(a, 0, 30, 32, 38, COB, .75); kat(a, 70, 100, 32, 38, COB, .75); a.text(26, 35, 'n⁺', color='#ffffff', ha='center', zorder=5, va='center', fontsize=10); u = 38
        if i == 3: a.fill([40, 60, 57, 43], [32.2, 32.2, 27, 27], color='#ffffff', lw=0, zorder=3); g0 = 27
        for x0, x1, n in ((2, 22, 'S'), (78, 98, 'D')): kat(a, x0, x1, u, u + 6, BK); a.text((x0 + x1)/2, u + 8, n, ha='center', color=BK)
        kat(a, 45, 55, g0, g0 + 10, ACC, z=4); a.text(50, g0 + 12, 'G', ha='center', color=ACC); a.set_title(N[i], fontsize=11); a.set_ylim(0, 55); a.set_xlim(0, 100); a.axis('off')
    out(fig, 't3-17-kusak'); fig, ax = plt.subplots(1, 4, figsize=(9.8, 2.9)); N = [T('1. metal + resist', '1. metal + resist'), T('2. aşındırma', '2. etching'), T('3. metal kaplama', '3. metal deposition'), T('4. resist sökülür', '4. lift-off')]
    for i, a in enumerate(ax):
        kat(a, 0, 100, 0, 18, GR, .3); kat(a, 0, 100, 18, 30, COB, .3); w = (0, 100) if i == 0 else (38, 62); kat(a, *w, 30, 40, ACC)
        if i < 3: kat(a, 28, 72, 40, 60, MOR, .45); a.text(50, 50, T('resist', 'resist'), ha='center', va='center', fontsize=9.5, color=MOR)
        if i > 1: kat(a, 0, 28, 30, 37, BK); kat(a, 72, 100, 30, 37, BK)
        if i == 2: kat(a, 28, 72, 60, 67, BK)
        if i == 3: [a.text(x, 42, n, ha='center', color=c) for x, n, c in ((14, 'S', BK), (50, 'G', ACC), (86, 'D', BK))]
        a.set_title(N[i], fontsize=10.5); a.set_ylim(0, 74); a.set_xlim(0, 100); a.axis('off')
    out(fig, 't3-17-hiza'); Rk = 1/(q0*ND*MU*(H - float(wd(.7)))); Rn = 1/(q0*1e18*2500*150e-7); print('Rk', Rk, 'Rn', Rn); c = lambda r, R: np.sqrt(r*R)*10
    r1 = c(1e-5, Rk) + Rk*1e-3; r3 = c(1e-6, Rn) + .7e-3*Rn + .3e-3*Rk; print('Rs', c(1e-5, Rk), r1, c(1e-6, Rn), r3); print('gm', [(g, g/(1 + g*1e-3*r1), g/(1 + g*1e-3*r3)) for g in (120, 250, 500)], 'kayma .3um', [Rk*x*1e-3 for x in (.2, .5, .8)])
