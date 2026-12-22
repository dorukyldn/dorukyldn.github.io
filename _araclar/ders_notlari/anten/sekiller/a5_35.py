"""A5-35 şekilleri: tek beslemeli dairesel polarizasyon biçimleri; köşe kesiği ve dört yarığın iki kipi ayırması."""
from ortak import *
from oyuk import *
import yama as Ym
d = 1/40


def kare(kes=0., lx=0., ly=0., w=.05):
    """Birim kare; kes: köşe kesiği kenarı, lx/ly: dört kenarın ortasından içeri yarık boyu (x ve y yönünde)."""
    X, Y = izgara(1, 1, d); M = np.ones(X.shape, bool)
    if kes: M &= abs(X + Y) < 1 - kes
    M &= ~((abs(Y) < w/2) & (abs(X) > .5 - lx)); M &= ~((abs(X) < w/2) & (abs(Y) > .5 - ly)); k, V = coz(M, np.zeros(M.shape, bool), d, 2); return k/np.pi, M.mean()


if __name__ == '__main__':
    r0 = kare()[0].mean(); K = np.arange(0, .31, .05); A = []
    for q in K: k, a = kare(q); A.append((1 - a, (k[1] - k[0])/k.mean(), *k/r0)); print('kesik', round(q, 2), 'alan', round(1 - a, 4), 'ayrılma', round(A[-1][1], 4), k/r0)
    A = np.array(A); print('eğim', (A[1:, 1]/A[1:, 0]).round(2)); ls = np.arange(0, .41, .05); B = np.array([kare(0, l, l)[0].mean()/r0 for l in ls]); print('dört yarık', B.round(3))
    for l in (.2, .3, .35): k = kare(0, l + .025, l - 0.)[0]; print('yarık farkı .025 @', l, (k[1] - k[0])/k.mean())
    for er in (2.55, 6., 10.):
        for h in np.arange(.001, .012, .00025):
            L = Ym.boy(er, .03, h, 1.575e9); L = Ym.boy(er, L, h, 1.575e9); q = Ym.Q(er, L, L, h, 1.575e9, .002)
            if .35/q[0] > .0127: print('er', er, 'h', h*1e3, 'L', L*1e3, 'Q', q[0], 'eta', q[1]); break
    fig, a = canvas(10.4, 2.35, 10.4, 2.35); t = np.linspace(0, 2*np.pi, 100); ad = T(['neredeyse kare', 'saplama', 'kesik köşe', 'köşegen yarık', 'elips', 'çentikli daire'], ['nearly square', 'stub', 'cut corners', 'diagonal slot', 'ellipse', 'notched circle'])
    P = [[(-.6, -.52), (.6, -.52), (.6, .52), (-.6, .52)], [(-.55, -.55), (.55, -.55), (.55, -.12), (.7, -.12), (.7, .12), (.55, .12), (.55, .55), (-.55, .55), (-.55, .12), (-.7, .12), (-.7, -.12), (-.55, -.12)], [(-.55, -.55), (.35, -.55), (.55, -.35), (.55, .55), (-.35, .55), (-.55, .35)], [(-.55, -.55), (.55, -.55), (.55, .55), (-.55, .55)], np.c_[.66*np.cos(t), .56*np.sin(t)], None]
    c = .62*np.exp(1j*t); c = np.where((abs(c.imag) < .11), np.sign(c.real)*.45 + 1j*c.imag, c); P[5] = np.c_[c.real, c.imag]
    for i, p in enumerate(P):
        x0 = .95 + 1.7*i; y0 = 1.55; p = np.array(p); a.fill(p[:, 0] + x0, p[:, 1] + y0, color=COB, alpha=.25, lw=0); a.plot(*(np.r_[p, p[:1]] + [x0, y0]).T, color=COB, lw=1.8); txt(a, x0, .45, ad[i], fs=11)
        if i == 3: s = np.array([(-.3, .22), (-.22, .3), (.3, -.22), (.22, -.3)]) + [x0, y0]; a.fill(s[:, 0], s[:, 1], color='#fefefe', ec=COB, lw=1.4)
        q = (0, -.3) if i in (2, 3) else (-.22, -.22); dot(a, x0 + q[0], y0 + q[1], ACC)
    out(fig, 'a5-35-bicimler', False)
    fig, ax = plt.subplots(1, 2, figsize=(10.4, 3.6)); a = ax[0]; a.plot(A[:, 0]*100, A[:, 2], color=COB, lw=2.4, label=T('kesik köşegeni izleyen kip', 'mode along the cut diagonal') if A[-1, 2] > 1.05 else T('uzun köşegen kipi', 'long-diagonal mode')); a.plot(A[:, 0]*100, A[:, 3], color=ACC, lw=2.4, label=T('kısa köşegen kipi', 'short-diagonal mode')); a.set_xlabel(T('kesilen toplam alan (%)', 'total area cut (%)')); a.set_ylabel('f / f₀'); a.legend(frameon=False, fontsize=10)
    b = ax[1]; b.plot(ls, B, color=COB, lw=2.4); b.set_ylim(0, 1.05); b.set_xlabel(T('yarık boyu / L', 'slit length / L')); b.set_ylabel('f / f₀'); fmt(*ax); fig.subplots_adjust(wspace=.25); out(fig, 'a5-35-kip')
