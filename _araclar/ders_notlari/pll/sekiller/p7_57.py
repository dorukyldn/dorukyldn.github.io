"""P7-57 şekilleri: TSPC flip-flop, 2/3 bölücü hücresi, iki hücreli 4-7 bölücünün dalgaları. Mandallar ideal; hücreler olay sırasıyla benzetilir."""
from ortak import *
from p4_24 import gnd
from p6_36 import nmos, pmos


class Hucre:
    """2/3 hücresi: QP1, QP2 yükselen; QN1, QN2 düşen kenarda. MIN: üst hücreden izin, P: 3'e bölme isteği. Bölünmüş saat ve MOUT = QP2 mandalından."""
    def __init__(s): s.p1, s.p2, s.n1, s.n2 = 1, 0, 0, 0
    def kenar(s, yuk, P, MIN):
        if yuk: s.p1, s.p2 = int(not s.n1 and not s.n2), int(s.n1 and MIN)
        else: s.n1, s.n2 = s.p1, int(s.p2 and P)


def zincir(P, n=400):
    """P[0] ilk hücre. Döner: giriş saati ve her hücrenin çıkışı (QN1), yarım çevrim örnekli."""
    H = [Hucre() for _ in P]; iz = []
    for k in range(n):
        yuk = k % 2 == 1; i = 0
        while i < len(H):
            q0 = H[i].n1; H[i].kenar(yuk, P[i], H[i + 1].p2 if i + 1 < len(H) else 1)
            if H[i].n1 == q0: break
            yuk = H[i].n1 > q0; i += 1
        iz.append([int(k % 2 == 1)] + [h.n1 for h in H] + [h.p2 for h in H])
    return np.array(iz)


def oran(P):
    z = zincir(P, 1200)[400:, len(P)]; k = np.nonzero(np.diff(z) > 0)[0]; d = np.diff(k)/2; return d.mean(), d.min(), d.max(), z[k[0] + 1:k[-1] + 1].mean()


if __name__ == '__main__':
    import itertools
    print('tek', [(P, oran((P,))) for P in (0, 1)])
    for n in (2, 3): print(n, [(P, oran(P)) for P in itertools.product((0, 1), repeat=n)])
    fig, a = canvas(8.8, 4.2, 100, 48); L = lambda *p, c=BK: arr(a, *p, ok=False, c=c); L((10, 44), (90, 44)); txt(a, 94, 44, '$V_{DD}$')
    for x, D in ((20, ((pmos, 'D', BK), (pmos, 'CK', ACC), None, (nmos, 'D', BK))), (48, ((pmos, 'CK', ACC), None, (nmos, 'B', COB), (nmos, 'CK', ACC))), (76, ((pmos, 'A', COB), None, (nmos, 'CK', ACC), (nmos, 'A', COB)))):
        Y = (39, 30, 18, 9); L((x, 44), (x, 43))
        for d, y in zip(D, Y):
            if d: d[0](a, x, y, c=d[2]); txt(a, x - 5.8, y, d[1], d[2], ha='right')
            else: L((x, y + 5), (x, y - 5)) if y != 18 else L((x, y + 4), (x, y - 5))
        if D[1]: L((x, 35), (x, 34)); L((x, 26), (x, 22))
        else: L((x, 25), (x, 22)); L((x, 14), (x, 13))
        L((x, 5), (x, 4)); gnd(a, x, 4); yo = 24; dot(a, x, yo, COB); L((x, yo), (x + 6, yo), c=COB); txt(a, x + 9, yo, {20: 'B', 48: 'A', 76: r'$\overline{Q}$'}[x], COB)
    out(fig, 'p7-57-tspc', False)
    fig, a = canvas(9, 4.6, 106, 54); L = lambda *p, c=BK, ok=False: arr(a, *p, ok=ok, c=c)
    def mandal(x, y, n, c): box(a, x, y, 15, 10, n, c)
    mandal(38, 42, '$L_{P1}$', COB); mandal(72, 42, '$L_{N1}$', ACC); mandal(72, 14, '$L_{P2}$', COB); mandal(38, 14, '$L_{N2}$', ACC); box(a, 14, 42, 13, 9, T('VEDEĞİL', 'NOR'), fs=9.5); L((20.5, 42), (30.5, 42), ok=True); L((45.5, 42), (64.5, 42), ok=True); dot(a, 90, 42); L((79.5, 42), (98, 42), ok=True); txt(a, 102, 42, T('çıkış', 'out')); L((90, 42), (90, 51), (3, 51), (3, 44), (7.5, 44), ok=True); box(a, 90, 14, 8, 8, T('VE', 'AND'), fs=9.5); L((90, 42), (90, 18), ok=True); L((103, 14), (94, 14), ok=True); txt(a, 103, 18, 'MIN'); L((86, 14), (79.5, 14), ok=True); L((64.5, 14), (59, 14), ok=True); box(a, 55, 14, 8, 8, T('VE', 'AND'), fs=9.5); L((51, 14), (45.5, 14), ok=True); L((55, 4), (55, 10), ok=True); txt(a, 55, 1.8, 'P'); L((30.5, 14), (3, 14), (3, 40), (7.5, 40), ok=True); dot(a, 62, 14); L((62, 14), (62, 27), ok=True); txt(a, 62, 29.5, 'MOUT'); txt(a, 38, 34.5, T('yükselen', 'rising'), COB, fs=9); txt(a, 74, 34.5, T('düşen', 'falling'), ACC, fs=9); txt(a, 74, 6.5, T('yükselen', 'rising'), COB, fs=9); txt(a, 38, 6.5, T('düşen', 'falling'), ACC, fs=9); out(fig, 'p7-57-hucre', False)
    fig, ax = plt.subplots(5, 1, figsize=(8.8, 4.8), sharex=True); n = 57; t = np.arange(n + 1)/2; z = zincir((0, 0), 200)[100:]; ax[0].step(t, np.r_[z[:n, 0], z[n - 1, 0]], where='post', color=BK, lw=1.5); ax[0].set_ylabel('$f_{in}$', rotation=0, labelpad=22, va='center')
    for x, P in zip(ax[1:], ((0, 0), (1, 0), (0, 1), (1, 1))):
        z = zincir(P, 400); s = z[:, 2]; k = np.nonzero(np.diff(s) > 0)[0]; k = k[k > 100]; k = k[(k + 1) % 2 == (k[0] + 1) % 2][0] + 1; q = s[k:k + n]; x.step(t, np.r_[q, q[-1]], where='post', color=COB, lw=2); x.set_ylabel(f'÷{int(oran(P)[0])}', rotation=0, labelpad=22, va='center')
    for x in ax: x.set_yticks([]); x.set_ylim(-.2, 1.25); x.spines[['top', 'right']].set_visible(False)
    ax[4].set_xlabel(T('giriş çevrimi', 'input cycles')); ax[4].xaxis.set_major_formatter(FMT); out(fig, 'p7-57-dalga')
    print('TSPC en dusuk f: C 5 fF, dV 0.3 V, sizinti 0.1/1/10 nA MHz', [i/(2*5e-15*.3)/1e6 for i in (.1e-9, 1e-9, 1e-8)])
