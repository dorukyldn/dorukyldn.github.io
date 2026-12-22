"""P2-14 şekilleri: aktif süzgeç, ideal/ideal olmayan integral alıcı Bode'si, çekme aralığı benzetimi ile K√(2 LF(0) LF(∞)) kestirimi."""
from ortak import *


def pull(A, wz=.1, D=None, h=.05):
    """LF = A(1+s/wz)/(1+sA/wz) (LF(inf)=1, KPD KVCO=1). En büyük çekilen hata (sıfırdan)."""
    D = np.linspace(.6, 1.15, 45)*np.sqrt(2*A) if D is None else D; D = np.minimum(D, A*.999); p = np.zeros(len(D)); u = p.copy(); wp = wz/A; T_ = 14*A/wz + 400; n = int(T_/h); q = p
    def f(p, u): s = np.sin(p); return D - s - (A - 1)*u, wp*(s - u)
    for i in range(n):
        if i == int(n*.97): q = p
        a = f(p, u); b = f(p + h/2*a[0], u + h/2*a[1]); c = f(p + h/2*b[0], u + h/2*b[1]); e = f(p + h*c[0], u + h*c[1]); p = p + h/6*(a[0] + 2*b[0] + 2*c[0] + e[0]); u = u + h/6*(a[1] + 2*b[1] + 2*c[1] + e[1])
    ok = abs(p - q) < .1; return D[max(np.argmin(ok) - 1, 0)] if not ok.all() else D[-1]


if __name__ == '__main__':
    fig, a = canvas(7.4, 3.6, 100, 48); R = lambda x, y, t: (a.add_patch(plt.Rectangle((x - 6, y - 2.2), 12, 4.4, fc='none', ec=BK, lw=1.6)), txt(a, x, y + 5.2, t, fs=13))
    L = lambda *p: arr(a, *p, ok=False); L((8, 24), (17, 24)); R(23, 24, '$R_1$'); L((29, 24), (52, 24)); a.add_patch(plt.Polygon([(52, 29), (52, 9), (72, 19)], fc='none', ec=BK, lw=1.7)); txt(a, 55, 24, '−', fs=14); txt(a, 55, 14, '+', fs=14); txt(a, 62, 19, '$A$', fs=13); L((52, 14), (45, 14), (45, 9)); [a.plot([45 - w, 45 + w], [9 - k, 9 - k], color=BK, lw=1.5) for k, w in enumerate((3, 2, 1))]
    L((38, 24), (38, 39), (44, 39)); R(50, 39, '$R_2$'); L((56, 39), (64, 39)); [a.plot([x, x], [35, 43], color=BK, lw=2) for x in (64, 66)]; txt(a, 65, 45.6, '$C$', fs=13); L((66, 39), (80, 39), (80, 19)); L((72, 19), (90, 19)); dot(a, 38, 24); dot(a, 80, 19); txt(a, 4, 24, '$V_e$', c=ACC, fs=13); txt(a, 95, 19, '$V_c$', c=ACC, fs=13); out(fig, 'p2-14-aktif')
    w = np.logspace(-5, 2, 600); s = 1j*w; fig, a = plt.subplots(figsize=(7.8, 3.9)); a.loglog(w, abs((1 + s)/s), color=GR, lw=2, ls='--', label=T('ideal', 'ideal')); [a.loglog(w, abs(A*(1 + s)/(1 + s*(1 + A))), color=c, lw=2.3, label=f'$A={A}$') for A, c in ((100, COB), (1000, ACC))]
    a.set_xlabel(r'$\omega\,\tau_p$'); a.set_ylabel('$|LF|$'); a.legend(frameon=False); a.set_ylim(.5, 1e4); fmt(a); out(fig, 'p2-14-bode')
    from concurrent.futures import ThreadPoolExecutor
    As = [2, 5, 10, 20, 50, 100]; P = np.array(list(map(pull, As))); print(np.c_[As, P, np.sqrt(2*np.array(As)), P/np.sqrt(2*np.array(As))]); x = np.logspace(np.log10(2), 2, 100)
    fig, a = plt.subplots(figsize=(7.8, 4)); a.loglog(x, x, color=GR, lw=2.2, label=T('tutma', 'hold-in')); a.loglog(x, np.sqrt(2*x), color=COB, lw=2.2, label=T('çekme (formül)', 'pull-in (formula)')); a.loglog(As, P, 'o', color=ACC, ms=8, label=T('çekme (benzetim)', 'pull-in (simulation)')); a.loglog(x, 0*x + 1, color=BK, lw=1.6, label=T('kilitleme (oransal)', 'lock-in (proportional)'))
    a.set_xlabel(T('DC kazancı / oransal kazanç', 'DC gain / proportional gain')); a.set_ylabel(T('aralık / oransal döngü kazancı', 'range / proportional loop gain')); a.legend(frameon=False); fmt(a)
    for q, v in ((a.xaxis, [2, 5, 10, 20, 50, 100]), (a.yaxis, [1, 2, 5, 10, 20, 50, 100])): q.set_ticks(v); q.set_ticklabels([str(k) for k in v]); q.set_minor_locator(plt.NullLocator())
    out(fig, 'p2-14-cekme')
