"""A9-59 şekilleri: önden, çift ve ofset besleme; yüzey pürüzü ile kazanç, ortadaki gölgenin etkisi."""
from ortak import *
from reflektor import orun, t0, _i

if __name__ == '__main__':
    fig, a = canvas(10.4, 4., 10.4, 4.)
    def par(x, y1, y2, f, c=COB): y = np.linspace(y1, y2, 100); a.plot(x + y*y/4/f, 2 + y, color=c, lw=3.4)
    par(.2, -1.5, 1.5, 1.5); F = (1.7, 2.); a.plot(*F, 'o', color=ACC, ms=10)
    for v in (.8, 1.4, -.8, -1.4): p = (.2 + v*v/6, 2 + v); a.plot([F[0], p[0]], [F[1], p[1]], color=BK, lw=1.1); arr(a, p, (3., p[1]), lw=1.1)
    txt(a, 1.7, .15, T('önden besleme', 'prime focus'), fs=11.5)
    x0 = 3.9; par(x0, -1.5, -.12, 2.2); par(x0, .12, 1.5, 2.2); f, xs, xf = 2.2, 1.35, 0.; c = (f - xf)/2; A = xs - xf - c; B = np.sqrt(c*c - A*A); y = np.linspace(-.62, .62, 60); X = x0 + xf + c + A*np.sqrt(1 + y*y/B/B); a.plot(X, 2 + y, color=ACC, lw=3.2); a.plot(x0 + .02, 2, 'o', color=ACC, ms=10)
    for v in (.8, 1.4, -.8, -1.4):
        p = np.array([v*v/4/f, v]); o = np.array([f, 0.]); t = np.linspace(0, 1, 2000); q = p + (o - p)*t[:, None]; g = q[:, 0] - (xf + c + A*np.sqrt(1 + q[:, 1]**2/B/B)); j = np.argmax(g > 0); s = q[j]; a.plot([x0, x0 + s[0], x0 + p[0]], [2, 2 + s[1], 2 + p[1]], color=BK, lw=1.1); arr(a, (x0 + p[0], 2 + v), (x0 + 2.8, 2 + v), lw=1.1)
    txt(a, x0 + 1.4, .15, T('çift reflektör (Cassegrain)', 'dual reflector (Cassegrain)'), fs=11.5)
    x0, f = 7.6, 1.5; y = np.linspace(.35, 2.6, 100); a.plot(x0 + y*y/4/f, .9 + y, color=COB, lw=3.4); F = (x0 + f, .9); a.plot(*F, 'o', color=ACC, ms=10)
    for v in (.6, 1.5, 2.45): p = (x0 + v*v/4/f, .9 + v); a.plot([F[0], p[0]], [F[1], p[1]], color=BK, lw=1.1); arr(a, p, (10.2, p[1]), lw=1.1)
    txt(a, 9., .15, T('ofset besleme', 'offset feed'), fs=11.5); out(fig, 'a9-59-turler', False)
    fig, ax = plt.subplots(1, 2, figsize=(10.4, 3.9)); a, b = ax; g = np.geomspace(2, 100, 300); l = 299.79/g; K = 10*np.log10(.65*(np.pi*2000/l)**2)
    for e, c, s in ((0, GR, T('kusursuz', 'perfect')), (.3, COB, dec(.3) + ' mm'), (1, ACC, '1 mm')): a.semilogx(g, K - 4.343*(4*np.pi*e/l)**2, color=c, lw=2.3, ls='--' if e == 0 else '-', label=s)
    a.set_ylim(28, 68); a.set_xlim(2, 100); a.set_xticks([2, 5, 10, 20, 50, 100]); a.set_xticklabels(['2', '5', '10', '20', '50', '100']); a.minorticks_off(); a.set_xlabel(T('frekans (GHz)', 'frequency (GHz)')); a.set_ylabel(T('2 m çapın kazancı (dB)', 'gain of a 2 m dish (dB)')); a.legend(frameon=False, fontsize=10, loc='upper left', title=T('yüzey hatası (rms)', 'surface error (rms)'), title_fontsize=10)
    q = np.radians(np.linspace(0, 6, 801))
    for d, c, s in ((0, GR, '0'), (.1, COB, dec(.1)), (.2, ACC, dec(.2))): b.plot(np.degrees(q), orun(5.4, t0(.5), 38, q, d), color=c, lw=2, label=s)
    b.set_xlim(0, 6); b.set_ylim(-50, 0); b.set_xlabel(T('açı (derece)', 'angle (degrees)')); b.set_ylabel(T('örüntü (dB)', 'pattern (dB)')); b.legend(frameon=False, fontsize=10, title=T('gölge çapı / D', 'blockage diameter / D'), title_fontsize=10); fmt(b); a.spines['top'].set_visible(False); a.spines['right'].set_visible(False); fig.subplots_adjust(wspace=.27); out(fig, 'a9-59-kayip')
