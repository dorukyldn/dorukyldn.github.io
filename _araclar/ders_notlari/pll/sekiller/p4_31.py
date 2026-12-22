"""P4-31 şekilleri: örneklenmiş döngü (z-düzlemi) ile sürekli modelin karşılaştırması. En düz tasarım, fu = 1."""
from ortak import *


def sis(PM, r):
    """r = fR/fu. Ad, B, C, T, wz, wp, k. L(s) = k (1+s/wz)/(s^2 (1+s/wp))."""
    x = np.tan(np.radians(PM)); x = x + np.sqrt(1 + x*x); wu = 2*np.pi; wz, wp = wu/x, wu*x; k = wu*wz; T_ = 1/r; c = 1/wp - 1/wz
    return np.array([[1, T_, 0], [0, 1, 0], [0, 0, np.exp(-wp*T_)]]), np.array([-c, 1., 1.]), k*np.array([1., 0, c]), T_, wz, wp, k


def kutup(PM, r): A, B, C, T_, *_ = sis(PM, r); return np.linalg.eigvals(A @ (np.eye(3) - T_*np.outer(B, C)))


def basamak(PM, r, n): A, B, C, T_, *_ = sis(PM, r); x = np.zeros(3); Y = []; [(Y.append(C @ x), x.__iadd__(T_*B*(1 - C @ x)), x.__setitem__(slice(None), A @ x)) for _ in range(n)]; return np.arange(n)*T_, np.array(Y)


def pay(PM, r):
    """Örneklenmiş döngü kazancının birim kazanç frekansı ve faz payı."""
    A, B, C, T_, *_ = sis(PM, r); f = np.linspace(.3, min(r/2, 4)*.9999, 6000); h = np.array([T_*C @ np.linalg.solve(np.exp(2j*np.pi*v*T_)*np.eye(3) - A, A @ B) for v in f]); i = np.where(abs(h) < 1)[0]
    return (np.nan, np.nan) if not len(i) else (f[i[0]], 180 + (np.degrees(np.angle(h[i[0]])) - 360*(np.angle(h[i[0]]) > 0)))


def sinir(PM):
    lo, hi = 1.5, 30.
    for _ in range(50): m = (lo + hi)/2; lo, hi = (lo, m) if abs(kutup(PM, m)).max() < 1 else (m, hi)
    return hi


if __name__ == '__main__':
    from p4_29 import atla
    fig, ax = plt.subplots(1, 3, figsize=(9.8, 3.6), sharey=True); t = np.linspace(0, 4, 801)
    for a, r in zip(ax, (20, 10, 5)): a.plot(t, atla(60, 1., t), color=GR, lw=1.8, label=T('sürekli model', 'continuous model')); a.plot(*basamak(60, r, int(4*r) + 1), 'o-', color=COB, ms=3.5, lw=1, label=T('örneklenmiş', 'sampled')); a.set_title('$f_R/f_u$ = ' + dec(r), fontsize=11); a.set_xlabel('$f_u\\,t$'); print(r, 'asim', basamak(60, r, 200)[1].max() - 1, atla(60, 1., t).max() - 1)
    ax[0].set_ylabel(T('faz basamağı yanıtı', 'phase step response')); ax[0].legend(frameon=False, loc='lower right', fontsize=9.5); fmt(*ax); out(fig, 'p4-31-basamak')
    R = np.linspace(2.2, 25, 160); fig, ax = plt.subplots(1, 2, figsize=(9.2, 3.8))
    for P, c in ((45, ACC), (60, COB), (70, GR)):
        ax[0].plot(R, [abs(kutup(P, r)).max() for r in R], color=c, lw=2, label=dec(P) + '°'); q = [pay(P, r)[1] for r in R]; ax[1].plot(R, q, color=c, lw=2); print(P, 'sinir fR/fu', sinir(P), {r: tuple(round(float(v), 2) for v in pay(P, r)) for r in (50, 20, 10, 8, 5)}, 'P-180/r', [P - 180/r for r in (50, 20, 10, 8, 5)])
    ax[0].axhline(1, color=BK, lw=.8, ls='--'); ax[0].set_ylim(.6, 1.6); ax[0].set_ylabel(T('en büyük kutup yarıçapı', 'largest pole radius')); ax[0].legend(frameon=False, title=T('tasarım faz payı', 'design phase margin'), fontsize=10); ax[1].set_ylim(0, 75); ax[1].set_ylabel(T('gerçek faz payı (°)', 'actual phase margin (°)'))
    for a in ax: a.set_xlabel('$f_R/f_u$'); a.axvline(10, color=GR, ls=':', lw=1.2)
    fmt(*ax); out(fig, 'p4-31-sinir')
