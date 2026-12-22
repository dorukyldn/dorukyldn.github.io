"""P7-50 şekilleri: NAND'ın gecikmesi hangi girişin değiştiğine bağlıdır; dalları permütasyonla simetrik kurma. Karesel transistör, VDD 1,8 V, Vt 0,45 V, tek dalda NMOS beta 1 mA/V^2, iç düğüm 2 fF, çıkış 10 fF, giriş rampası 20 ps."""
import itertools
from ortak import *
from p4_24 import gnd
from p6_36 import nmos, pmos
VDD, VT, B, CI, CO, TRS = 1.8, .45, 1e-3, 2e-15, 10e-15, 20e-12


def ids(vg, vd, vs, b):
    """Yönsüz karesel NMOS akımı, vd'den vs'ye."""
    lo, hi = np.minimum(vd, vs), np.maximum(vd, vs); ov = np.maximum(vg - lo - VT, 0); d = np.minimum(hi - lo, ov); return np.sign(vd - vs)*b*(ov*d - d*d/2)*(1 + .1*(hi - lo))


def nandgec(dallar, g, dt=2e-14, son=260e-12, iz=False):
    """dallar: yukarıdan aşağı giriş sıraları. g girişi 0'dan VDD'ye yükselir, ötekiler VDD. Düşme gecikmesi (VDD/2'den VDD/2'ye), s. Dal başına genişlik ve iç sığaç dal sayısına bölünür."""
    n, m = len(dallar[0]), len(dallar); P = np.array(dallar); V = np.zeros((m, n + 1)); V[:, 0] = VDD
    for k in range(m): p = dallar[k].index(g); V[k, 1:n] = [VDD - VT if j <= p else 0. for j in range(1, n)]
    t, on, Y = 0., VDD, []
    while t < son:
        vg = np.full(n, VDD); vg[g] = min(t/TRS, 1.)*VDD; I = ids(vg[P], V[:, :-1], V[:, 1:], B/m); vp = V[0, 0]; ip = sum(ids(VDD - vg[i] + 0., VDD - 0., vp, 0) + (.5*B/1 if 1 else 0)*0 for i in range(n)); ov = max(VDD - vg[g] - VT, 0); d = min(VDD - vp, ov); ip = B/2*(ov*d - d*d/2)
        y = vp + dt*(ip - I[:, 0].sum())/(CO + .3e-15*0); V[:, 1:n] += dt*(I[:, :-1] - I[:, 1:])/(CI/m); V[:, 0] = y; t += dt; Y.append(y)
        if y < VDD/2 <= vp and not iz: return t - TRS/2
    return np.arange(len(Y))*dt, np.array(Y)


if __name__ == '__main__':
    fig, a = canvas(9.2, 4.6, 104, 52); L = lambda *p, c=BK: arr(a, *p, ok=False, c=c)
    for x0, sim in ((8, 0), (62, 1)):
        L((x0, 48), (x0 + 28, 48)); txt(a, x0 + 14, 50.3, '$V_{DD}$')
        for i, (n, c) in enumerate((('A', COB), ('B', ACC))): x = x0 + 5 + 16*i; L((x, 48), (x, 45)); pmos(a, x, 41); txt(a, x - 6.5, 41, n, c); L((x, 37), (x, 34))
        L((x0 + 5, 34), (x0 + 30, 34)); txt(a, x0 + 32, 34, 'Y')
        for i, d in enumerate((('AB',) if not sim else ('AB', 'BA'))):
            x = x0 + 13 + (16*i - 8)*sim; dot(a, x, 34); L((x, 34), (x, 28)); nmos(a, x, 24); nmos(a, x, 14); L((x, 20), (x, 18)); L((x, 10), (x, 6)); gnd(a, x, 6); [txt(a, x - 6.5, y, q, COB if q == 'A' else ACC) for q, y in zip(d, (24, 14))]
            if not sim: dot(a, x, 19, GR); L((x, 19), (x + 7, 19), (x + 7, 17), c=GR); [a.plot([x + 4.6, x + 9.4], [y, y], color=GR, lw=1.8) for y in (17, 15.8)]; L((x + 7, 15.8), (x + 7, 13.5), c=GR); [a.plot([x + 7 - w, x + 7 + w], [13.5 - k*.8]*2, color=GR, lw=1.4) for k, w in enumerate((2, 1.2, .5))]; txt(a, x + 11, 16.4, T('iç sığaç', 'internal capacitance'), GR, ha='left')
        txt(a, x0 + 14, 0, T(('alışılmış', 'simetrik')[sim], ('usual', 'symmetric')[sim]))
    out(fig, 'p7-50-devre', False)
    K = {2: ([(0, 1)], [(0, 1), (1, 0)]), 3: ([(0, 1, 2)], [(0, 1, 2), (1, 2, 0), (2, 0, 1)], list(itertools.permutations(range(3)))), 4: ([(0, 1, 2, 3)], [tuple(np.roll(range(4), -k)) for k in range(4)], list(itertools.permutations(range(4))))}
    fig, ax = plt.subplots(1, 2, figsize=(9.2, 3.7)); G = {}
    for j, k in enumerate((0, 1)):
        for g, c, st in ((0, COB, '-'), (1, ACC, '--')): t, y = nandgec(K[2][k], g, iz=True, son=100e-12); ax[0].plot(t*1e12, y, color=c, ls='-' if k == 0 else ':', lw=2, label=T(('alışılmış, ', 'simetrik, ')[k], ('usual, ', 'symmetric, ')[k]) + 'AB'[g])
    ax[0].plot([0, 20, 100], [0, 1.8, 1.8], color=GR, lw=1.2); ax[0].axhline(.9, color=GR, ls='--', lw=.8); ax[0].set_xlabel(T('zaman (ps)', 'time (ps)')); ax[0].set_ylabel(T('çıkış (V)', 'output (V)')); ax[0].legend(frameon=False, fontsize=9)
    for n, l in K.items():
        for k, d in enumerate(l): D = [nandgec([tuple(int(q) for q in r) for r in d], g)*1e12 for g in range(n)]; G[n, k] = max(D) - min(D); print(n, 'giris', len(d), 'dal', np.round(D, 2), 'yayilim', round(G[n, k], 3), 'ps')
    for k, c in ((0, GR), (1, COB)): ax[1].bar(np.array([2, 3, 4]) + (k - .5)*.36, [G[n, k] for n in (2, 3, 4)], .34, color=c, label=T(('tek dal', 'her giriş her konumda bir kez')[k], ('single branch', 'each input once in each position')[k]))
    ax[1].set_xticks([2, 3, 4]); ax[1].set_xlabel(T('giriş sayısı', 'number of inputs')); ax[1].set_ylabel(T('girişler arası fark (ps)', 'spread between inputs (ps)')); ax[1].legend(frameon=False, fontsize=9); fmt(ax[0]); ax[1].yaxis.set_major_formatter(FMT); ax[1].spines[['top', 'right']].set_visible(False); out(fig, 'p7-50-gecikme')
