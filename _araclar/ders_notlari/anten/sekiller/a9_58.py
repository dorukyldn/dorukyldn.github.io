"""A9-58 şekilleri: parabolün geometrisi; taşma ve dağılım verimi, üç besleme için örüntü."""
from ortak import *
from reflektor import parabol, us, t0, orun

if __name__ == '__main__':
    fig, a = canvas(8.6, 4.6, 8.6, 4.6); f, vx, y0 = 2.6, 1., 2.3; y = np.linspace(-1.95, 1.95, 200); a.plot(vx + y*y/4/f, y0 + y, color=COB, lw=3.6); O = (vx + f, y0); a.plot([vx, 8.3], [y0, y0], color=GR, lw=1, ls='--')
    for v in (1.1, 1.95, -1.1, -1.95): p = (vx + v*v/4/f, y0 + v); arr(a, O, ((O[0] + p[0])/2, (O[1] + p[1])/2), lw=1.3); a.plot([O[0], p[0]], [O[1], p[1]], color=BK, lw=1.3); arr(a, p, (7.2, p[1]), c=ACC, lw=1.3)
    a.plot([O[0]]*2, [y0 - 2.05, y0 + 2.05], color=GR, lw=1.1, ls=':'); a.plot(*O, 'o', color=BK, ms=8); txt(a, O[0] + .22, y0 + .2, 'O', fs=12); p = (vx + 1.95**2/4/f, y0 + 1.95); txt(a, p[0] - .22, p[1] + .1, 'P', fs=12); txt(a, O[0] + .2, p[1] + .19, 'Q', fs=12)
    th = np.linspace(np.pi - 2*np.arctan(1.95/2/f), np.pi, 30); a.plot(O[0] + .75*np.cos(th), O[1] + .75*np.sin(th), color=BK, lw=1.1); txt(a, O[0] - .95, y0 + .27, 'θ₀', fs=12); arr(a, O, (O[0] - 1.5, y0 + 1.72), c=GR, lw=1.3); arr(a, (O[0] - 1.5, y0 + 1.72), (.55 + 1.02, y0 + 2.2), c=GR, lw=1.3, ok=False); txt(a, 2.2, y0 + 2.16, T('taşma', 'spillover'), GR, fs=11)
    a.annotate('', (vx, .2), (O[0], .2), arrowprops=dict(arrowstyle='<->', color=BK, lw=1.2)); txt(a, vx + f/2, .02, 'f', fs=13); a.annotate('', (7.7, y0 - 1.95), (7.7, y0 + 1.95), arrowprops=dict(arrowstyle='<->', color=BK, lw=1.2)); txt(a, 7.95, y0 + .3, 'D', fs=13); out(fig, 'a9-58-geometri', False)
    fig, ax = plt.subplots(1, 2, figsize=(10.4, 3.9)); a, b = ax; n = us(50); d = np.linspace(4, 85, 160); e = np.array([parabol(n, np.radians(x)) for x in d]); a.plot(d, e[:, 0], color=ACC, lw=2, label=T('taşma verimi', 'spillover efficiency')); a.plot(d, e[:, 1], color=GR, lw=2, label=T('dağılım verimi', 'taper efficiency')); a.plot(d, e[:, 0]*e[:, 1], color=COB, lw=2.8, label=T('çarpım', 'product')); a.axvspan(37.2, 49.3, color=GR, alpha=.18, lw=0); a.set_xlim(0, 85); a.set_ylim(0, 1.05); a.set_xlabel(T('kenar açısı θ₀ (derece)', 'edge angle θ₀ (degrees)')); a.set_ylabel(T('verim', 'efficiency')); a.legend(frameon=False, fontsize=10, loc='lower center', bbox_to_anchor=(.5, 0))
    q = np.radians(np.linspace(0, 6, 1201))
    for n, c, s in ((2, ACC, '−6'), (4, COB, '−11'), (8, BK, '−20')): b.plot(np.degrees(q), orun(n, t0(.5), 38, q), color=c, lw=2, label=s + ' dB')
    b.set_xlim(0, 6); b.set_ylim(-50, 0); b.set_xlabel(T('açı (derece)', 'angle (degrees)')); b.set_ylabel(T('örüntü (dB)', 'pattern (dB)')); b.legend(frameon=False, fontsize=10, title=T('kenar seviyesi', 'edge level'), title_fontsize=10); fmt(*ax); fig.subplots_adjust(wspace=.27); out(fig, 'a9-58-verim')
