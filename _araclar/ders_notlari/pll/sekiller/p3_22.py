"""P3-22 şekilleri: PFD devresi, dalgalar, faz karakteristiği, frekans karakteristiği (sıfırlama gecikmesiyle)."""
from ortak import *


def pfd(tR, tV, td, T_):
    """İki D-FF + VE sıfırlaması; olay benzetimi. (t, UP, DN) basamak listesi ve UP-DN ortalaması. Sıfırlama td sürer; o sırada gelen kenar kaybolur."""
    ev = sorted([(t, 0) for t in tR if t < T_] + [(t, 1) for t in tV if t < T_]); q = [0, 0]; rs = None; S = [(0., 0, 0)]; I = 0.; last = 0.
    def step(t): nonlocal I, last; I += (q[0] - q[1])*(t - last); last = t
    for t, k in ev:
        if rs is not None and rs <= t: step(rs); q[:] = [0, 0]; S.append((rs, 0, 0)); rs = None
        if rs is not None or q[k]: continue
        step(t); q[k] = 1; S.append((t, *q))
        if q[0] and q[1]: rs = t + td
    if rs is not None and rs <= T_: step(rs); q[:] = [0, 0]; S.append((rs, 0, 0))
    step(T_); S.append((T_, *q)); return np.array(S), I/T_


def favg(r, td, n=3000):
    """fR = 1, fV = r: uzun ortalama."""
    T_ = n/max(r, 1.); return pfd(np.arange(0, T_, 1.), np.arange(.137, T_, 1/r), td, T_)[1]


if __name__ == '__main__':
    fig, a = canvas(7.6, 4.0, 76, 40)
    for y, c, n, q in ((31, COB, 'R', 'UP'), (9, ACC, 'V', 'DN')):
        a.add_patch(plt.Rectangle((22, y - 6), 14, 12, fc='none', ec=BK, lw=1.6)); txt(a, 24.5, y + 3.3, 'D'); txt(a, 33.5, y + 3.3, 'Q'); a.plot([22, 24.5, 22], [y - 4.4, y - 3, y - 1.6], color=BK, lw=1.3)
        arr(a, (12, y + 3.3), (22, y + 3.3)); txt(a, 9, y + 3.3, '$V_{DD}$'); arr(a, (12, y - 3), (22, y - 3), c=c); txt(a, 9.5, y - 3, n, c=c, fs=13); arr(a, (36, y + 3.3), (68, y + 3.3), c=c); txt(a, 71.5, y + 3.3, q, c=c, fs=13)
    a.add_patch(plt.Rectangle((44, 16), 11, 8, fc='none', ec=BK, lw=1.6)); txt(a, 49.5, 20, T('VE', 'AND')); dot(a, 60, 34.3, COB); dot(a, 60, 12.3, ACC); arr(a, (60, 34.3), (60, 22), (55, 22), c=COB); arr(a, (60, 12.3), (60, 18), (55, 18), c=ACC)
    dot(a, 29, 20); arr(a, (44, 20), (29, 20), (29, 25)); arr(a, (29, 20), (29, 15)); txt(a, 37, 21.8, T('sıfırla', 'reset')); out(fig, 'p3-22-devre', False)
    td = .07; fig, ax = plt.subplots(5, 1, figsize=(8.4, 5.6), sharex=True); R = np.arange(0, 6.); V = np.array([.3, 1.3, 1.8, 2.8, 3.8, 4.8]) ; t = np.linspace(-.05, 4.6, 9000); S, _ = pfd(R, V, td, 5.)
    sq = lambda e: np.array([any((x >= q) & (x < q + .35) for q in e) for x in t])*1.; k = np.clip(np.searchsorted(S[:, 0], t, 'right') - 1, 0, None); U, D = S[k, 1], S[k, 2]
    for x, y, c, l in zip(ax, (sq(R), sq(V), U, D, U - D), (COB, ACC, COB, ACC, BK), ('R', 'V', 'UP', 'DN', 'UP − DN')): x.plot(t, y, color=c, lw=2); x.set_ylabel(l, rotation=0, labelpad=26, va='center'); x.set_yticks([0, 1] if l != 'UP − DN' else [-1, 0, 1]); x.set_ylim(-.2 if l != 'UP − DN' else -1.25, 1.25); x.spines['top'].set_visible(False); x.spines['right'].set_visible(False)
    for x in ax: x.axvline(1.65, color=GR, ls='--', lw=1)
    ax[4].set_xlabel(T('zaman / T', 'time / T')); ax[4].xaxis.set_major_formatter(FMT); out(fig, 'p3-22-dalga')
    fig, a = plt.subplots(figsize=(8.2, 3.7)); x = np.linspace(-3, 3, 2401); y = np.where(x >= 0, x % 1, -((-x) % 1)); y[:-1][abs(np.diff(y)) > .5] = np.nan; a.plot(x*360, y, color=COB, lw=2.4, label=T('ideal', 'ideal'))
    d = .15; f = lambda p: np.where(p < 1 - d, p, p - 1); y2 = np.where(x >= 0, f(x % 1), -f((-x) % 1)); y2[:-1][abs(np.diff(y2)) > .5] = np.nan; a.plot(x*360, y2, '--', color=ACC, lw=1.9, label=T('sıfırlama 0,15 T', 'reset 0.15 T')); a.axhline(0, color=BK, lw=.8); a.set_xticks(range(-1080, 1081, 360)); a.set_xlabel(r'$\phi_e$ (°)'); a.set_ylabel(T('ortalama UP − DN', 'average UP − DN')); a.legend(frameon=False, loc='upper left'); fmt(a); out(fig, 'p3-22-egri')
    r = np.linspace(.0531, 3.017, 90); fig, a = plt.subplots(figsize=(8.2, 4))
    for d, c in ((0, COB), (.15, ACC), (.3, GR)): a.plot(r, [favg(v, d) for v in r], 'o', color=c, ms=3.5, label=T('sıfırlama ', 'reset ') + dec(d) + ' $T_R$')
    a.plot(r[r < 1], 1 - r[r < 1]/2, color=BK, lw=1); a.plot(r[r > 1], .5/r[r > 1] - 1, color=BK, lw=1); a.axhline(0, color=GR, lw=.8); a.set_xlabel('$f_V/f_R$'); a.set_ylabel(T('ortalama UP − DN', 'average UP − DN')); a.legend(frameon=False); fmt(a); out(fig, 'p3-22-frekans')
    for d in (0, .05, .1, .15, .2, .3, .4, .5, .6): print(d, [round(favg(v, d, 20000), 3) for v in (.5031, .9031, .9937, 1.0071, 1.1031, 2.0171)])
