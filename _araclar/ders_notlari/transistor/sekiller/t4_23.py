"""T4-23 şekilleri: AlGaAs/GaAs HEMT katmanları; alan plakasının alan dağılımına etkisi."""
from t4_22 import *


def plaka(Lp, VD=40., s=1000., Vp=14., lam=.35, N=4000, xm=3.):
    """Kapı kenarından savağa alan (kV/cm). Lp µm plaka; s kV/cm/µm eğim; plaka altında V''=(V-Vp)/λ²."""
    x = np.linspace(0, xm, N); dx = x[1] - x[0]; k = x < Lp

    def coz(E0):
        E, V, o = E0, 0., np.zeros(N)
        for i in range(N):
            if E <= 0: break
            o[i] = E; V += E*dx*.1; E += ((V - Vp)/lam**2*10 if k[i] else -s)*dx if True else 0
        return o, V
    lo, hi = 0., 3000.
    for _ in range(40): m = (lo + hi)/2; lo, hi = (m, hi) if coz(m)[1] < VD else (lo, m)
    return x, coz(hi)[0]


if __name__ == '__main__':
    fig, a = plt.subplots(figsize=(8.4, 4.4)); K = [(0, 8, GR, .35, T('yarı yalıtkan GaAs taban', 'semi-insulating GaAs substrate')), (8, 17, COB, .15, T('GaAs tampon', 'GaAs buffer')), (17, 19, COB, .85, ''), (19, 21, ACC, .12, ''), (21, 22, ACC, .9, ''), (22, 29, ACC, .2, T('AlGaAs engel', 'AlGaAs barrier'))]
    for y0, y1, c, al, l in K: kat(a, 0, 100, y0, y1, c, al); a.text(50, (y0 + y1)/2, l, ha='center', va='center', fontsize=10.5, color=BK)
    for x0, x1, n in ((0, 34, 'S'), (66, 100, 'D')): kat(a, x0, x1, 29, 30, MOR, .9); kat(a, x0, x1, 30, 36, COB, .55); a.text((x0 + x1)/2, 33, T('n⁺ GaAs kapak', 'n⁺ GaAs cap'), ha='center', va='center', fontsize=10.5); kat(a, x0 + (2 if x0 == 0 else 10), x1 - (10 if x0 == 0 else 2), 36, 41, BK); a.text((x0 + x1)/2 + (-4 if x0 == 0 else 4), 42.5, n, ha='center', fontsize=12)
    kat(a, 47, 53, 29, 35, GR); kat(a, 42, 58, 35, 40, GR); a.text(50, 42, 'G', ha='center', fontsize=12)
    for y, l, c in ((18, T('elektron gazı', 'electron gas'), COB), (20.1, T('ayırıcı', 'spacer'), GR), (22.6, T('delta katkı', 'delta doping'), ACC), (29.6, T('aşındırma durdurucu', 'etch stop'), MOR)): a.text(102, y, l, va='center', fontsize=10.5, color=c)
    a.set_xlim(0, 132); a.set_ylim(0, 47); a.axis('off'); out(fig, 't4-23-katman')
    fig, a = plt.subplots(figsize=(7.6, 4))
    for Lp, c, l in ((0, GR, T('plakasız', 'no plate')), (.3, MOR, '0,3 µm' if T('a', 'b') == 'a' else '0.3 µm'), (.7, COB, '0,7 µm' if T('a', 'b') == 'a' else '0.7 µm')): x, E = plaka(Lp); a.plot(x, E, color=c, lw=2.3, label=l); print(Lp, 'tepe', E.max(), 'V', np.sum(E)*(x[1] - x[0])*.1)
    a.set_xlim(0, 1.4); a.set_ylim(0, None); a.legend(frameon=False, title=T('plaka uzantısı', 'plate extension')); a.set_xlabel(T('kapı kenarından uzaklık (µm)', 'distance from gate edge (µm)')); a.set_ylabel(T('alan (kV/cm)', 'field (kV/cm)')); fmt(a); out(fig, 't4-23-plaka')
    print([(p, round(plaka(p)[1].max())) for p in (.1, .2, .4, .5, .6, 1.)])
