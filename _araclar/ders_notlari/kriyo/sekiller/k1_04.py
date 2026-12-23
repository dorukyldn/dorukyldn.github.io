"""K1-04 şekilleri: bant türleri, düzeylerin bantlara yarılması, Kronig-Penney koşulu ve E-k diyagramı."""
from k1_03 import *
MOR = '#7a4dff'


def zincir(N, a=.6e-9, b=.2e-9, U=5., n=1400):
    """N kuyuluk zincirin bağlı düzeyleri (eV), sonlu fark."""
    L = N*(a + b) + 1.6e-9; x = np.linspace(0, L, n); d = x[1]; V = np.full(n, U)
    for i in range(N): V[(x > .9e-9 + i*(a + b)) & (x < .9e-9 + i*(a + b) + a)] = 0
    t = hb**2/(2*m0*d*d)/q; E = np.linalg.eigvalsh(np.diag(2*t + V) - np.diag(np.full(n - 1, t), 1) - np.diag(np.full(n - 1, t), -1)); return E[E < U]


def f(z, P): return P*np.sinc(z/np.pi) + np.cos(z)


def bantlar(P, zmax=13, n=200001):
    """|f| <= 1 olan alpha*a aralıkları."""
    z = np.linspace(1e-6, zmax, n); g = abs(f(z, P)) <= 1; k_ = np.flatnonzero(np.diff(g.astype(int))); e = z[k_]; return [(e[i], e[i + 1]) for i in range(0, len(e) - 1, 2)]


if __name__ == '__main__':
    # 1) metal, yarı iletken, yalıtkan
    fig, a = canvas(9, 3.7, 100, 41)
    for x, l, g, s in ((14, T('metal', 'metal'), -4, T('bantlar örtüşür', 'bands overlap')), (50, T('yarı iletken', 'semiconductor'), 5, '0,5–1,5 eV' if LANG == 'tr' else '0.5–1.5 eV'), (86, T('yalıtkan', 'insulator'), 13, '> 4–5 eV')):
        y = 20 - g/2; a.add_patch(plt.Rectangle((x - 11, y - 8), 22, 8, fc=COB, alpha=.45, lw=0)); a.add_patch(plt.Rectangle((x - 11, y + g), 22, 8, fc=ACC, alpha=.3, lw=0)); txt(a, x, 38.5, l, fs=11.5)
        if g > 0: a.annotate('', (x, y + g), (x, y), arrowprops=dict(arrowstyle='<->', color=GR)); txt(a, x + 1.5, y + g/2, s, fs=10, ha='left')
        else: txt(a, x, 3, s, fs=10, c=GR)
    txt(a, 50, 3, T('mavi: valans bandı', 'blue: valence band'), fs=10, c=COB); txt(a, 86, 3, T('turuncu: iletim bandı', 'orange: conduction band'), fs=10, c=ACC); out(fig, 'k1-04-turler')
    # 2) yarılma
    fig, a = plt.subplots(figsize=(8.4, 4.2)); Ns = (1, 2, 3, 4, 6, 8, 12)
    for i, N in enumerate(Ns):
        E = zincir(N)
        for e in E: a.plot([i - .33, i + .33], [e, e], color=ACC if e < 1.6 else COB, lw=1.7)
        print(N, np.round(E, 3))
    a.set_xticks(range(len(Ns))); a.set_xticklabels(Ns); a.set_xlabel(T('yan yana getirilen kuyu (atom) sayısı', 'number of wells (atoms) brought together')); a.set_ylabel(T('enerji (eV)', 'energy (eV)')); a.set_ylim(0, 5); a.yaxis.set_major_formatter(FMT); [a.spines[s].set_visible(False) for s in ('top', 'right')]
    out(fig, 'k1-04-yarilma')
    # 3) Kronig-Penney
    P = 3*np.pi/2; z = np.linspace(-13, 13, 4000); fig, a = plt.subplots(figsize=(9, 4)); a.plot(z, f(z, P), color=BK, lw=2); a.axhspan(-1, 1, color=GR, alpha=.13, lw=0); B = bantlar(P); print('bantlar αa/π', [(u/np.pi, v/np.pi) for u, v in B])
    for u, v in B:
        for s in (1, -1): a.plot(np.sort([s*u, s*v]), [0, 0], color=ACC, lw=6, solid_capstyle='butt')
    a.set_xticks(np.arange(-4, 5)*np.pi); a.set_xticklabels([('' if i in (1, -1) else ('−' if i < 0 else '') + str(abs(i)) if i else '') + ('π' if i else '0') if i not in (-1,) else '−π' for i in range(-4, 5)]); a.set_xlim(-13, 13); a.set_ylim(-2, 6)
    a.set_xlabel(r'$\alpha a$'); a.set_ylabel(r'$f(\alpha a)$'); a.text(5.2, 2.5, T('turuncu: izin verilen enerjiler\ngri şerit: −1 ile +1 arası', 'orange: allowed energies\ngrey strip: between −1 and +1'), fontsize=10.5); a.yaxis.set_major_formatter(FMT); [a.spines[s].set_visible(False) for s in ('top', 'right')]; out(fig, 'k1-04-kosul')
    # 4) E-k
    aa = .5e-9; Ez = lambda z: (hb*z/aa)**2/(2*m0)/q; fig, ax = plt.subplots(1, 2, figsize=(9.6, 4.4), sharey=True); kk = np.linspace(-4, 4, 400); ax[0].plot(kk, Ez(kk*np.pi), color=GR, lw=1.2, ls='--', label=T('serbest elektron', 'free electron'))
    for n, (u, v) in enumerate(B[:3]):
        zz = np.linspace(u, v, 600); ka = np.arccos(np.clip(f(zz, P), -1, 1))/np.pi; kx = (n + ka) if n % 2 == 0 else (n + 1 - ka); c = (ACC, COB, MOR)[n]
        for s in (1, -1): ax[0].plot(s*kx, Ez(zz), color=c, lw=2.2); ax[1].plot(s*ka, Ez(zz), color=c, lw=2.2)
        print('bant', n + 1, Ez(u), Ez(v)); ax[1].axhspan(Ez(u), Ez(v), color=c, alpha=.1, lw=0)
    ax[0].set_xlim(-3.2, 3.2); ax[1].set_xlim(-1, 1); ax[0].set_ylim(0, 14.5); ax[0].set_ylabel(T('enerji (eV)', 'energy (eV)')); ax[0].legend(frameon=False, fontsize=10, loc='upper center')
    for a, l in zip(ax, (T('açık gösterim', 'extended zone'), T('ilk bölgeye katlanmış', 'folded into the first zone'))): a.set_xlabel(r'$ka/\pi$'); a.set_title(l, fontsize=11.5)
    fmt(*ax); out(fig, 'k1-04-ek')
    print('ΔE', m0*1e5*.01, m0*1e5*.01/q); eg = lambda z: 1.17 - 4.73e-4*z*z/(z + 636); print('Eg', [(z, eg(z), eg(z)/2/(k*z/q)/np.log(10)) for z in (300, 77, 4.2)])
