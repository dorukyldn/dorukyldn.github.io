"""P2-10 şekilleri: yakalamanın üç evresi ve üç aralık (tutma, çekme, kilitleme). Tip I, kutup-sıfırlı süzgeç (1+s/wz)/(1+s/wp), sinüs PD; K = 2pi 1 MHz."""
from ortak import *
TU = 1/(2*np.pi)


def run(d, wp, g, T_, h=.04, keep=True):
    """phi' = d - v; v = g sin phi + (1-g) u; u' = wp (sin phi - u). g = wp/wz: süzgecin yüksek frekans kazancı. d vektör olabilir."""
    d = np.atleast_1d(np.asarray(d, float)); p = np.zeros(d.shape); u = p.copy(); mx = p.copy(); P, V = [], []; q = p
    def f(p, u): s = np.sin(p); return d - g*s - (1 - g)*u, wp*(s - u)
    n = int(T_/h)
    for i in range(n):
        if keep: P.append(p); V.append(g*np.sin(p) + (1 - g)*u)
        if i == int(.9*n): q = p
        a = f(p, u); b = f(p + h/2*a[0], u + h/2*a[1]); c = f(p + h/2*b[0], u + h/2*b[1]); e = f(p + h*c[0], u + h*c[1])
        p = p + h/6*(a[0] + 2*b[0] + 2*c[0] + e[0]); u = u + h/6*(a[1] + 2*b[1] + 2*c[1] + e[1]); mx = np.maximum(mx, p)
    return np.arange(n)*h, np.array(P), np.array(V), mx, np.abs(p - q) < .1


if __name__ == '__main__':
    wp = .01; D = np.linspace(.01, 1., 100); G = np.array([0, .02, .05, .1, .2, .3, .5, .75, 1]); R = []
    for g in G:
        *_, mx, lock = run(D, wp, g, 2500, .08, False); e = lambda m: D[-1] if m.all() else D[max(np.argmin(m) - 1, 0)]; R.append((e(lock & (mx < 2*np.pi)), e(lock)))
    R = np.array(R); print(np.c_[G, R])
    d = .4; t, P, V, *_ = run([d], wp, .2, 900); print('son', P[-1]/2/np.pi, V[-1]); fig, ax = plt.subplots(2, 1, figsize=(8.4, 5.6), sharex=True)
    ax[0].plot(t*TU, V[:, 0], color=ACC, lw=1.7); ax[0].axhline(d, color=GR, ls='--', lw=1); ax[1].plot(t*TU, P[:, 0]/2/np.pi, color=COB, lw=2); ax[0].set_ylabel(T('VCO sapması (MHz)', 'VCO shift (MHz)')); ax[1].set_ylabel(r'$\phi_e/2\pi$'); ax[1].set_xlabel(T('zaman (µs)', 'time (µs)'))
    ks = t[np.argmax(P[:, 0] > P[-1, 0] - np.pi/2)]*TU; print('son kayma', ks)
    for q in ax: q.axvspan(0, ks, color=ACC, alpha=.08); q.axvspan(ks, ks + 25, color=COB, alpha=.08)
    y = ax[0].get_ylim()[1]; ax[0].text(ks/2, y, T('çevrim kayması', 'cycle slipping'), ha='center', va='bottom', fontsize=10); ax[0].text(ks + 12, y, T('durulma', 'settling'), ha='center', va='bottom', fontsize=10); ax[0].text(ks + 28, y, T('kilit', 'locked'), ha='left', va='bottom', fontsize=10); fmt(*ax); out(fig, 'p2-10-yakalama')
    fig, a = plt.subplots(figsize=(7.8, 4)); a.plot(G, np.ones(len(G)), color=GR, lw=2.3, label=T('tutma', 'hold-in')); a.plot(G, R[:, 1], 'o-', color=COB, lw=2, label=T('çekme', 'pull-in')); a.plot(G, R[:, 0], 's-', color=ACC, lw=2, label=T('kilitleme', 'lock-in')); a.set_ylim(0, 1.1); a.set_xlim(0, 1)
    a.set_xlabel(T('süzgecin yüksek frekans kazancı', 'high-frequency gain of the filter')); a.set_ylabel(T('frekans hatası / K', 'frequency error / K')); a.legend(frameon=False, loc='lower right'); fmt(a); out(fig, 'p2-10-aralik')
