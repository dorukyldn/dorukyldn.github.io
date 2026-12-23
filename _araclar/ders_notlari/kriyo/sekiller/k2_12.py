"""K2-12 şekilleri: gövde etkisi, eşiğin VSB ile kayması, kaynak izleyici."""
from k2_11 import *


def vth(vsb, g=.4, v0=.3, f2=.7): return v0 + g*(np.sqrt(np.maximum(f2 + vsb, 0)) - np.sqrt(f2))


if __name__ == '__main__':
    # 1) tükenim
    fig, ax = plt.subplots(1, 2, figsize=(9.8, 3.6))
    for a, d, l in zip(ax, (6, 13), ('$V_B=0$', '$V_B<0$')):
        a.axis('off'); a.set_xlim(0, 100); a.set_ylim(0, 48); a.set_aspect('equal'); a.add_patch(plt.Rectangle((4, 2), 92, 28, fc=COB, alpha=.13, ec=GR)); x = np.array([10 - 0, 10, 32 + d*.5, 32 + d*.6, 68 - d*.6, 68 - d*.5, 90, 90]); a.fill([6, 6, 34 + d*.35, 36 + d*.35, 64 - d*.35, 66 - d*.35, 94, 94], [30, 20 - d, 20 - d, 30 - d, 30 - d, 20 - d, 20 - d, 30], color=GR, alpha=.35, lw=0)
        for x0 in (10, 66): a.add_patch(plt.Rectangle((x0, 20), 24, 10, fc=ACC, alpha=.6, lw=0)); txt(a, x0 + 12, 25, 'n+', fs=10.5)
        a.add_patch(plt.Rectangle((34, 30), 32, 2, fc=GR, alpha=.7, lw=0)); a.add_patch(plt.Rectangle((34, 32), 32, 4.5, fc=BK, alpha=.5, lw=0)); txt(a, 50, 43, l, fs=12); r = np.random.default_rng(3)
        for i in range(int(3.2*d)): txt(a, 38 + 24*r.random(), 29 - (d - 1.5)*r.random(), '−', c=COB, fs=11)
        txt(a, 50, 5, T('p tipi gövde', 'p-type body'), fs=10)
    out(fig, 'k2-12-tukenim')
    # 2) eşik ve akım
    fig, ax = plt.subplots(1, 2, figsize=(9.8, 3.9)); s = np.linspace(-.65, 3, 300)
    for g, c in ((.2, COB), (.4, ACC)): ax[0].plot(s, vth(s, g), color=c, lw=2.3, label=r'$\gamma$ = ' + dec(g) + ' V$^{1/2}$')
    ax[0].axvline(0, color=GR, lw=.8, ls=':'); ax[0].set_xlabel('$V_{SB}$ (V)'); ax[0].set_ylabel('$V_{TN}$ (V)'); ax[0].legend(frameon=False, fontsize=10); vx = np.linspace(-10, 0, 300); ax[1].plot(vx, .5e3*np.maximum(1.2 - vth(-vx), 0)**2, color=ACC, lw=2.3); X = .7 - (.9/.4 + np.sqrt(.7))**2; print('Vx1', X, 'Imax', .5e3*.81); ax[1].plot([X], [0], 'o', color=BK, ms=6); ax[1].text(X + .1, 28, dec(round(X, 2)) + ' V', fontsize=10.5); ax[1].set_xlabel('$V_X$ (V)'); ax[1].set_ylabel(r'$I_D$ (µA)'); fmt(*ax); out(fig, 'k2-12-esik')
    # 3) kaynak izleyici
    vi = np.linspace(.5, 3, 400); K, I1 = 2e-3, 1e-4; ov = np.sqrt(2*I1/K); yo = np.maximum(vi - .3 - ov, 0); yb = []
    for u in vi:
        lo, hi = 0, 3
        for _ in range(50): m = (lo + hi)/2; lo, hi = (m, hi) if u - m - vth(m) - ov > 0 else (lo, m)
        yb.append(m)
    yb = np.array(yb); fig, ax = plt.subplots(1, 2, figsize=(9.8, 3.9), gridspec_kw=dict(width_ratios=[1, 1.25])); a = ax[0]; a.axis('off'); a.set_xlim(0, 60); a.set_ylim(0, 60); a.set_aspect('equal'); a.plot([28, 28], [52, 42], color=BK, lw=1.6); a.plot([28, 28], [30, 22], color=BK, lw=1.6); a.plot([22, 22], [30, 42], color=BK, lw=2.4); a.plot([19, 19], [31, 41], color=BK, lw=2); a.plot([22, 28], [40, 40], color=BK, lw=1.6); a.plot([28, 28], [40, 42], color=BK, lw=1.6); a.plot([22, 28], [32, 32], color=BK, lw=1.6); a.plot([28, 28], [32, 30], color=BK, lw=1.6); arr(a, (23, 32), (27.6, 32)); a.plot([8, 19], [36, 36], color=BK, lw=1.6); txt(a, 5, 36, '$V_{in}$', fs=12); a.plot([22, 24], [52, 52], color=BK, lw=0); a.plot([24, 32], [52, 52], color=BK, lw=1.8); txt(a, 28, 55, '$V_{DD}$', fs=11.5); a.plot([28, 42], [25, 25], color=BK, lw=1.6); dot(a, 28, 25); txt(a, 47, 25, '$V_{out}$', fs=12); a.add_patch(plt.Circle((28, 18), 4, fc='none', ec=BK, lw=1.6)); arr(a, (28, 20.8), (28, 15.2)); txt(a, 36, 17, '$I_1$', fs=12); a.plot([28, 28], [14, 8], color=BK, lw=1.6); a.plot([24, 32], [8, 8], color=BK, lw=1.8); a.plot([22, 38], [36, 36], color=COB, lw=1.4); a.plot([38, 38], [36, 8], color=COB, lw=1.4, ls='--'); a.plot([35, 41], [8, 8], color=COB, lw=1.8); txt(a, 46, 36, T('gövde', 'body'), c=COB, fs=11)
    a = ax[1]; a.plot(vi, vi, color=GR, lw=1, ls=':', label='$V_{in}$'); a.plot(vi, yo, color=COB, lw=2, label=T('gövde etkisi yok', 'no body effect')); a.plot(vi, yb, color=ACC, lw=2.3, label=T('gövde etkisi var', 'with body effect')); a.set_xlabel('$V_{in}$ (V)'); a.set_ylabel('$V_{out}$ (V)'); a.legend(frameon=False, fontsize=10); fmt(a); out(fig, 'k2-12-izleyici'); gn = np.gradient(yb, vi); print('kazanç', gn[60], gn[200], gn[-5], 'fark', yo[-1] - yb[-1])
    f2 = 2*phif(1e18, 300), 2*phif(1e18, 4.2); g = np.sqrt(2*q*eS*1e24)/(eO/2e-9); print('gamma', g, [(round(float(g*(np.sqrt(f - v) - np.sqrt(f))), 3)) for f, v in ((f2[0], .4), (f2[1], .9))])
