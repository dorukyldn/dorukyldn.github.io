"""P6-45 şekilleri: op-amp ile düzenlenen osilatör beslemesi, dört yapının besleme gürültüsü. Küçük işaret düğüm çözümü (MNA). Op-amp: kuyruk 20 uA, giriş gm 133 uS, yük gm 100 uS; geçiş transistörü 80 uA, gm 0,8 mS, lambda 0,1; halka dV/dI 4,56 kohm."""
from ortak import *
from p4_24 import gnd
from p6_36 import nmos, pmos
from p6_44 import osc
GI, GL, GP, RA, RT, RP, RV = 133e-6, 100e-6, .8e-3, 1e6, 5e5, 125e3, 4557.


class Dev:
    """Düğümler 0 toprak, 1 vdd (birim kaynak); bilinmeyenler 2.. ."""
    def __init__(s, n, w): s.Y = np.zeros((n + 1, n + 1), complex); s.w = w
    def y(s, a, b, g): s.Y[a, a] += g; s.Y[b, b] += g; s.Y[a, b] -= g; s.Y[b, a] -= g
    def c(s, a, b, C): s.y(a, b, 1j*s.w*C)
    def mos(s, d, g, k, gm, r): s.y(d, k, 1/r); s.Y[d, g] += gm; s.Y[d, k] -= gm; s.Y[k, g] -= gm; s.Y[k, k] += gm
    def coz(s, vdd=1., vc=0., kc=None):
        I = -s.Y[2:, 1]*vdd; ek = [] if kc is None else [kc]; q = [i for i in range(2, len(s.Y)) if i not in ek]; b = -s.Y[q, 1]*vdd - sum(s.Y[q, i]*vc for i in ek); return dict(zip(q, np.linalg.solve(s.Y[np.ix_(q, q)], b)))


def yapi(yuk, gec, f=1., Ca=0., Co=0., vdd=1., vc=0.):
    """yuk: 'p' (NMOS girişli, PMOS aynalı) ya da 'n'; gec: 'p'/'n' geçiş transistörü. Düğümler: 2 ayna, 3 op-amp çıkışı, 4 kuyruk, 5 VDDVCO, 6 Vctrl. Döner: (VDDVCO, op-amp çıkışı)."""
    d = Dev(6, 2*np.pi*f); ust, kay = (1, 0) if yuk == 'p' else (0, 1)
    # çıkış, 3. düğüme bağlı girişin evrilmişi; ayna tarafı girişi evirmez
    evir, duz = (6, 5) if gec == 'p' else (5, 6); d.mos(3, evir, 4, GI, RA); d.mos(2, duz, 4, GI, RA); d.mos(2, 2, ust, GL, RA); d.mos(3, 2, ust, GL, RA); d.y(4, kay, 1/RT)
    d.mos(5, 3, 1, GP, RP) if gec == 'p' else d.mos(1, 3, 5, GP, RP); d.y(5, 0, 1/RV); d.c(3, 1 if gec == 'p' else 5, Ca); d.c(5, 0, Co); s = d.coz(vdd, vc, 6); return s[5], s[3]


if __name__ == '__main__':
    db = lambda q: 20*np.log10(abs(q))
    for y in 'pn':
        for g in 'pn': o, x = yapi(y, g); v, _ = yapi(y, g, vdd=0, vc=1); print('yuk', y, 'gecis', g, 'VDDVCO/vdd', db(o), 'cikis/vdd', x.real, 'Vctrl->', v.real)
    print('duzenleyicisiz PMOS', db((1 + GP*RP)/(1 + RP/RV)), 'NMOS', db(1/(1 + GP*RP + RP/RV)), 'dongu', GI*RA/2*GP/(1/RP + 1/RV), GI*RA/2*GP/(1/RP + 1/RV + GP))
    fig, a = canvas(8.8, 4.3, 100, 49); L = lambda *p, c=BK: arr(a, *p, ok=False, c=c); L((10, 45), (88, 45)); txt(a, 92, 45, '$V_{DD}$')
    L((20, 45), (20, 41)); pmos(a, 20, 37, s=-1); L((44, 45), (44, 41)); pmos(a, 44, 37); L((25, 37), (39, 37)); dot(a, 30, 37); L((30, 37), (30, 31), (20, 31)); L((20, 33), (20, 28)); dot(a, 20, 31); L((44, 33), (44, 28)); nmos(a, 20, 24); a.plot([44, 44, 46], [28, 25.8, 25.8], color=BK, lw=1.6); arr(a, (46, 22.2), (44, 22.2), lw=1.3); a.plot([44, 44], [22.2, 20], color=BK, lw=1.6); a.plot([46, 46], [21.4, 26.6], color=BK, lw=2); a.plot([46.9]*2, [21.8, 26.2], color=BK, lw=2); L((46.9, 24), (51, 24)); L((20, 20), (20, 17), (44, 17), (44, 20)); dot(a, 32, 17); nmos(a, 32, 13); L((32, 17), (32, 17)); L((32, 9), (32, 6)); gnd(a, 32, 6); txt(a, 26, 13, '$V_b$', ha='right'); txt(a, 57.5, 24, '$V_{ctrl}$')
    dot(a, 44, 31, ACC); L((44, 31), (64, 31), (64, 37), (69, 37), c=ACC); txt(a, 54, 33.3, '$V_p$', ACC); L((74, 45), (74, 41)); pmos(a, 74, 37); L((74, 33), (74, 16)); dot(a, 74, 24); txt(a, 76, 24, '$V_{DD,VCO}$', ha='left'); osc(a, 74, 12); L((74, 8), (74, 6)); gnd(a, 74, 6); arr(a, (80, 12), (87, 12)); L((74, 20), (64, 20), (64, 2), (8, 2), (8, 24), (15, 24)); dot(a, 74, 20); out(fig, 'p6-45-devre', False)
    fig, a = plt.subplots(figsize=(8, 3.6)); K = [('p', 'p'), ('n', 'n'), ('n', 'p'), ('p', 'n')]; v = [-db(yapi(*k)[0]) for k in K]; A = {'p': 'PMOS', 'n': 'NMOS'}; a.barh(range(4), v, color=[COB, COB, GR, GR], alpha=.85, height=.6); a.set_yticks(range(4)); a.set_yticklabels([T(f'{A[y]} yük, {A[g]} kaynak', f'{A[y]} load, {A[g]} source') for y, g in K]); a.invert_yaxis(); [a.text(q + 1, i, dec(round(q)) + ' dB', va='center', fontsize=10.5) for i, q in enumerate(v)]; a.set_xlabel(T('besleme gürültüsü bastırması (dB)', 'supply-noise rejection (dB)')); a.set_xlim(0, max(v)*1.15); a.spines[['top', 'right']].set_visible(False); a.xaxis.set_major_formatter(FMT); out(fig, 'p6-45-dort')
