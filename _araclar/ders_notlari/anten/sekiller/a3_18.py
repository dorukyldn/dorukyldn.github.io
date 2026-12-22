"""A3-18 şekilleri: kare ve üçgen ızgara, yön kosinüsü düzleminde ızgara hüzmeleri; 5×5 ve altıgen dizilerin kesitleri."""
from ortak import *
from dizi import yon, olc


def kare(n, d): k = (np.arange(n) - (n - 1)/2)*d; x, y = np.meshgrid(k, k); return np.c_[x.ravel(), y.ravel(), 0*x.ravel()]


def alti(h, d): return np.array([(d*(i + j/2), d*j*3**.5/2, 0) for j in range(-h, h + 1) for i in range(-h, h + 1) if abs(i + j) <= h])


def kes(r, phi, t=np.linspace(-90, 90, 3601)): s = np.sin(np.radians(t)); return t, yon(r, np.ones(len(r)), np.stack([s*np.cos(phi), s*np.sin(phi), np.cos(np.radians(t))], -1))


if __name__ == '__main__':
    fig, ax = plt.subplots(1, 4, figsize=(11.2, 3)); q = np.linspace(0, 2*np.pi, 200)
    for a, r, n in ((ax[0], kare(5, .7), T('kare ızgara', 'square lattice')), (ax[2], alti(2, .7), T('üçgen ızgara', 'triangular lattice'))): a.plot(r[:, 0], r[:, 1], 'o', color=COB, ms=8); a.set_xlim(-1.8, 1.8); a.set_ylim(-1.8, 1.8); a.set_title(n, fontsize=11); a.axis('off')
    g = 1/.7; S = [(i*g, j*g) for i in range(-2, 3) for j in range(-2, 3)]; h = g*2/3**.5; H = [(h*3**.5/2*i, h*(j + i/2)) for i in range(-2, 3) for j in range(-3, 4)]
    for a, L in ((ax[1], S), (ax[3], H)):
        a.plot(np.cos(q), np.sin(q), color=BK, lw=1.5); a.fill(np.cos(q), np.sin(q), color=COB, alpha=.1)
        for x, y in L: a.plot([x], [y], 'o', color=COB if abs(x) + abs(y) < 1e-9 else ACC, ms=7)
        a.set_xlim(-2, 2); a.set_ylim(-2, 2); a.set_title(T('hüzmeler (u, v)', 'beams (u, v)'), fontsize=11); a.set_xticks([-1, 0, 1]); a.set_yticks([-1, 0, 1])
    for a in ax: a.set_aspect('equal')
    fmt(ax[1], ax[3]); out(fig, 'a3-18-izgara')
    fig, ax = plt.subplots(1, 2, figsize=(10, 3.6), sharey=True); L = '5 × 5, λ/4', '5 × 5, λ/2'
    for d, c, n in ((.25, GR, L[0]), (.5, COB, L[1])): t, D = kes(kare(5, d), 0); print('5x5', d, olc(t[t > -89.99], D[t > -89.99]), 'tek yan dB', 10*np.log10(2*D.max())); ax[0].plot(t, np.maximum(10*np.log10(D/D.max() + 1e-9), -40), color=c, lw=2, label=n)
    for r, c, n in ((kare(5, .5), COB, T('5 × 5 kare, köşegen', '5 × 5 square, diagonal')), (alti(2, .5), ACC, T('19 elemanlı altıgen', '19-element hexagon'))): t, D = kes(r, np.pi/4 if len(r) == 25 else 0); print(n, len(r), olc(t, D)); ax[1].plot(t, np.maximum(10*np.log10(D/D.max() + 1e-9), -40), color=c, lw=2, label=n)
    for a in ax: a.set_ylim(-35, 1); a.set_xticks(range(-90, 91, 30)); a.set_xlabel('θ (°)'); a.legend(frameon=False, fontsize=9.5, loc='upper left', bbox_to_anchor=(0, 1.2), ncol=2)
    ax[0].set_ylabel('dB'); fmt(*ax); out(fig, 'a3-18-kesit')
    for d in (.5, .7, .9): print('kare 8x8 yan/köşegen', d, [olc(*kes(kare(8, d), p))[3] for p in (0, np.pi/4)], 'D', 10*np.log10(2*kes(kare(8, d), 0)[1].max()), '4piA', 10*np.log10(4*np.pi*64*d*d))
    for h in (1, 2): r = alti(h, .5); print('altıgen', len(r), [olc(*kes(r, p))[1:] for p in (0, np.pi/6, np.pi/2)], 'tek yan', 10*np.log10(2*kes(r, 0)[1].max()))
    s = np.sin(np.radians(10)); print('faz', -180*s*np.cos(np.radians(20)), -180*s*np.sin(np.radians(20)))
    r = alti(1, .5); u = np.linspace(-1, 1, 5); g1 = lambda u: 1 + 2*np.cos(np.pi*u); f = lambda u: (1 + 2*np.cos(np.pi*u))/3 + np.cos(np.pi*u/2); print('ağırlıksız toplam yan', [(x, (g1(x) + 4*np.cos(np.pi*x/2))/7, f(x)/2) for x in (.3, .5, .7, 1)])
    print('tasarım 30x20', 50.8/30, 50.8/20)
