"""A4-25 şekilleri: iki bağlı yamanın Smith halkası ve VSWR'si; bir ve iki parazitik yamada hüzme eğilmesi."""
from ortak import *
from bagli import *
from yama import C0, D as yonluluk


def smith(a, S=2.):
    p = np.linspace(0, 2*np.pi, 200); c = lambda x0, r, **k: a.plot(x0 + r*np.cos(p), r*np.sin(p), **k); c(0, 1, color=BK, lw=1.4)
    for r in (.5, 1, 2): c(r/(1 + r), 1/(1 + r), color=GR, lw=.6)
    a.plot([-1, 1], [0, 0], color=GR, lw=.6); c(0, (S - 1)/(S + 1), color=BK, lw=1.3, ls='--'); a.set_aspect('equal'); a.axis('off')


def oruntu(f, par, d, k0=2*np.pi, L=.29, W=.4):
    """E düzlemi genliği ve yönlülük: beslenen yama ortada, parazitikler d (λ) konumlarında. par: (fₙ, Qₙ, κₙ)."""
    a = np.array([1.] + [gerilim(f, *q) for q in par]); x_ = np.array([0.] + list(d)); g = lambda s, c: (np.exp(1j*k0*(s*c)[..., None]*x_)*a).sum(-1)*np.cos(k0*L/2*s*c)
    t = (np.arange(120) + .5)*np.pi/240; p = (np.arange(240) + .5)*np.pi/120; T_, F = np.meshgrid(t, p); s = np.sin(T_); U = abs(g(s, np.cos(F))*np.sinc(W*s*np.sin(F)))**2*(np.cos(F)**2 + (np.cos(T_)*np.sin(F))**2)
    th = np.radians(np.linspace(-90, 90, 721)); e = abs(g(np.sin(th), 1.)); return th, e, 4*np.pi*e.max()**2/((U*s).sum()*np.pi/240*np.pi/120)


Q0 = 34.3
if __name__ == '__main__':
    f = np.linspace(.9, 1.1, 1201); F = 3*f; fig, ax = plt.subplots(1, 2, figsize=(10.4, 4), gridspec_kw={'width_ratios': [1, 1.35]}); smith(ax[0])
    b0, p0 = eniyi(Q0, 0); s0 = vswr(zgir(f, p0[0], 1, Q0, (), 1.)); print('tek', b0*3000)
    b1, p1 = eniyi(Q0, 1, N=3000); print('çift', b1*3000, b1/b0, p1, 'x1.5', eniyi(Q0, 1, 1.5)[0]*3000, eniyi(Q0, 0, 1.5)[0]*3000)
    for kp, c, n in ((3.6, ACC, T('dar aralık', 'small gap')), (p1[2], COB, T('en iyi', 'optimum')), (1.4, GR, T('geniş aralık', 'large gap'))):
        z = zgir(f, p1[0], 1, Q0, [(1 + p1[1]/Q0, Q0, kp)], 1.); g = (z - 1)/(z + 1); s = vswr(z); B = band(f, s); print(n, kp, 'band', (B[1] - B[0])*3000, 'en büyük iç VSWR', s[abs(f - 1) < .02].max()); ax[0].plot(g.real, g.imag, color=c, lw=2.2); ax[1].plot(F, s, color=c, lw=2.2, label=n)
    ax[1].plot(F, s0, color=BK, lw=1.4, ls=':', label=T('tek yama', 'single patch')); ax[1].axhline(2, color=BK, lw=1.1, ls='--'); ax[1].set_ylim(1, 5); ax[1].set_xlim(2.8, 3.2); ax[1].set_xlabel('f (GHz)'); ax[1].set_ylabel('VSWR'); ax[1].legend(frameon=False, fontsize=10, loc='lower center', bbox_to_anchor=(.5, 1), ncol=4, columnspacing=1.2, handlelength=1.5); fmt(ax[1]); out(fig, 'a4-25-halka')
    fig, ax = plt.subplots(1, 2, figsize=(9.6, 3.4), subplot_kw={'projection': 'polar'})
    for a, n in zip(ax, (1, 2)):
        kp = p1[2]/np.sqrt(n)
        for v, c in ((-.5, BK), (0, COB), (.5, ACC)):
            q = 1 + v*b1; t, e, D_ = oruntu(q, [(1 + p1[1]/Q0, Q0, kp)]*n, [.305, -.305][:n]); a.plot(t, np.maximum(20*np.log10(e/e.max() + 1e-9), -30) + 30, color=c, lw=2.2, label=(f'{3*q:.2f}'.replace('.', ',') if LANG == 'tr' else f'{3*q:.2f}') + ' GHz'); w = np.degrees(t[e > e.max()*.7071]); print(n, 3*q, 'tepe', np.degrees(t[e.argmax()]), 'D', 10*np.log10(D_), '3dB', w.min(), w.max(), 'dikte', 20*np.log10(e[360]/e.max()), 'a', gerilim(q, 1 + p1[1]/Q0, Q0, kp))
        a.set_theta_zero_location('N'); a.set_theta_direction(-1); a.set_thetamin(-90); a.set_thetamax(90); a.set_rlim(0, 31); a.set_rticks([10, 20, 30]); a.set_yticklabels(['−20', '−10', '0 dB'], fontsize=8.5); a.tick_params(labelsize=9); a.set_title((T('bir parazitik yama', 'one parasitic patch'), T('iki parazitik yama', 'two parasitic patches'))[n - 1], fontsize=12, pad=0)
    ax[0].legend(frameon=False, fontsize=10, loc='upper center', bbox_to_anchor=(1.1, .12), ncol=3); out(fig, 'a4-25-huzme'); print('tek yama D', 10*np.log10(yonluluk(.03, .04, 3e9)))
