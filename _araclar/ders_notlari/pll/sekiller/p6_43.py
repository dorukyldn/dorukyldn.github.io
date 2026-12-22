"""P6-43 şekilleri: sahte diferansiyel halka: çapraz bağlı evirici ya da ileri besleme direnci. 2N düğümlü halka, k ile k+N eşlenik."""
from ortak import *
from p6_39 import evir, frek, C0, VDD


def pd(y, g, N=4, uy=0., T=3e-9, dt=2e-13, seed=3):
    """y: çapraz evirici/ana evirici boyu, g: ileri besleme iletkenliği (S), uy: 0. düğümün sığaç fazlası (oran)."""
    y, g = np.broadcast_arrays(np.atleast_1d(np.asarray(y, float)), np.atleast_1d(np.asarray(g, float))); m = len(y); n = 2*N; C = np.full(n, C0); C[0] *= 1 + uy; x = .9 + np.random.default_rng(seed).normal(0, .01, (1, n)).repeat(m, 0); K = int(T/dt); X = np.zeros((K, m, n)); Y, G = y[:, None], g[:, None]
    for k in range(K): i = evir(np.roll(x, 1, 1), x, VDD) + Y*evir(np.roll(x, N, 1), x, VDD) + G*(np.roll(x, N + 1, 1) - x) + G*(np.roll(x, -(N + 1), 1) - x); x = np.clip(x + dt*i/C, 0, VDD); X[k] = x
    return np.arange(K)*dt, X


def olc(t, X, N):
    """frekans (GHz) ya da 0, A ile A' arasındaki faz (derece)."""
    a, b = X[:, 0] - .9, X[:, N] - .9; h = len(t)*6//10
    if np.ptp(a[h:]) < .5: return 0., np.nan
    f = frek(t, a, 0); gec = lambda u: (lambda k: t[k] - u[k]*(t[1] - t[0])/(u[k + 1] - u[k]))(np.nonzero((u[:-1] < 0) & (u[1:] >= 0))[0]); p, q = gec(a), gec(b); p = p[p > t[h]][0]; q = q[q > p][0]; return f/1e9, (q - p)*f*360


if __name__ == '__main__':
    y = np.array([0, .02, .05, .1, .2, .3, .5, .7, .9, 1.1]); t, X = pd(y, 0); R = np.array([olc(t, X[:, i], 4) for i in range(len(y))]); t, Z = pd(y, 0, uy=.3); Q = np.array([olc(t, Z[:, i], 4) for i in range(len(y))]); I = lambda X, i: 1
    for i, v in enumerate(y): print('y', v, 'f', R[i], 'uyumsuz', Q[i])
    rf = np.array([.5, 1, 2, 3, 5, 10, 20, 50, 100])*1e3; t, W = pd(0, 1/rf); P = np.array([olc(t, W[:, i], 4) for i in range(len(rf))]); t, W2 = pd(0, 1/rf, uy=.3); P2 = np.array([olc(t, W2[:, i], 4) for i in range(len(rf))])
    for i, v in enumerate(rf): print('Rf', v, P[i], P2[i])
    t, U = pd(y, 0, N=2); print('N=2 capraz', [(float(v), olc(t, U[:, i], 2)) for i, v in enumerate(y)]); t, U = pd(0, 1/rf, N=2); print('N=2 direnc', [(float(v), olc(t, U[:, i], 2)) for i, v in enumerate(rf)])
    fig, a = plt.subplots(figsize=(8.4, 3.6)); s = slice(len(t) - 3500, None); j = 5
    for k, c, l in ((0, COB, 'A'), (2, '#2a9d5c', 'C'), (4, ACC, "A'"), (6, '#a06cd5', "C'")): a.plot((t[s] - t[s][0])*1e12, X[s, j, k], color=c, lw=1.9, label=l)
    a.legend(frameon=False, loc='center left', bbox_to_anchor=(1, .5)); a.set_xlabel(T('zaman (ps)', 'time (ps)')); a.set_ylabel(T('gerilim (V)', 'voltage (V)')); fmt(a); out(fig, 'p6-43-dort')
    fig, ax = plt.subplots(1, 2, figsize=(9.2, 3.7)); ax[0].plot(y, R[:, 0], 'o-', color=COB, lw=2, ms=5); ax[0].set_xlabel(T('çapraz evirici / ana evirici', 'cross-coupled / main inverter')); ax[0].set_ylabel(T('frekans (GHz)', 'frequency (GHz)')); ax[1].semilogx(rf/1e3, P[:, 0], 'o-', color=ACC, lw=2, ms=5); ax[1].set_xlabel('$R_f$ (kΩ)'); [q.set_ylim(0, 5.6) for q in ax]; fmt(*ax); out(fig, 'p6-43-boy')
    fig, a = canvas(9, 4.2, 100, 47); L = lambda *p, c=BK: arr(a, *p, ok=False, c=c)
    def ev(x, y, c=BK, k=1.): a.plot([x, x, x + 6*k, x], [y - 3*k, y + 3*k, y, y - 3*k], color=c, lw=1.6); a.add_patch(plt.Circle((x + 6*k + .8, y), .8, fc='none', ec=c, lw=1.3))
    yu, yl = 34, 14
    for i in range(4):
        x = 16 + 20*i; [ev(x, v) for v in (yu, yl)]; [L((x + 7.6, v), (x + 20, v)) for v in (yu, yl)]; xc = x + 14
        a.plot([xc - 4, xc, xc - 2 - .0, xc - 4], [26.5, 26.5, 22, 26.5], color=ACC, lw=1.4); a.add_patch(plt.Circle((xc - 2, 21.3), .7, fc='none', ec=ACC, lw=1.2)); L((xc - 2, 26.5), (xc - 2, yu), c=ACC); L((xc - 2, 20.6), (xc - 2, yl), c=ACC); a.plot([xc + 1, xc + 5, xc + 3, xc + 1], [21.5, 21.5, 26, 21.5], color=ACC, lw=1.4); a.add_patch(plt.Circle((xc + 3, 26.7), .7, fc='none', ec=ACC, lw=1.2)); L((xc + 3, 27.4), (xc + 3, yu), c=ACC); L((xc + 3, 21.5), (xc + 3, yl), c=ACC); [dot(a, q, v, ACC) for q in (xc - 2, xc + 3) for v in (yu, yl)]
    for v in (yu, yl): L((8, v), (16, v))
    [txt(a, 11 + 20*i, yu + 3.5, s, COB) for i, s in enumerate('ABCD')]; [txt(a, 11 + 20*i, yl - 3.5, s + "'", COB) for i, s in enumerate('ABCD')]
    L((96, yu), (99, yu), (99, 4), (4, 4), (4, yl), (8, yl)); L((96, yl), (97.3, yl), (97.3, 43), (4, 43), (4, yu), (8, yu)); out(fig, 'p6-43-devre', False)
