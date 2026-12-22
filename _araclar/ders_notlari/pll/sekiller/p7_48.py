"""P7-48 şekilleri: gecikmeli D-FF PFD'nin zamanlaması, sıfırlama süresinin karakteristiğe ve yakalama süresine etkisi. Gecikmeler: CK-Q 100 ps, RST-Q 80 ps, VE 40 ps, eklenen 130 ps. Döngü: fR 25 MHz, N 40, ICP 100 uA, R 2 kohm, C1 400 pF, KVCO 300 MHz/V."""
from ortak import *
CQ, RQ, ND, TD = 100., 80., 40., 130.


def kilit(tr, f0=700e6, fR=25e6, N=40, I=100e-6, R=2e3, C=400e-12, K=300e6, tson=60e-6):
    """Olay benzetimi; dalgalanma kutbu yok. Sıfırlama tr sürer, o sırada gelen kenar kaybolur. Döner: bölünmüş frekansın hedefe %0,5 içinde kaldığı ilk an ve (t, f) izi."""
    v, ph, t, up, dn, rst, nR, iz = 0., .3, 0., 0, 0, None, 1, []
    while t < tson:
        i = I*(up - dn); f = (f0 + K*(v + i*R))/N; s = K*i/C/N; k = 1 - ph; d = f*f + 2*s*k
        tV = (2*k/(f + np.sqrt(d))) if d >= 0 and f + np.sqrt(max(d, 0)) > 0 else 1e9; tR = nR/fR - t; tS = rst - t if rst is not None else 1e9; h = min(tV, tR, tS)
        v += i*h/C; ph += f*h + s*h*h/2; t += h
        if h == tS: up = dn = 0; rst = None
        elif h == tV: ph = 0.; dn = 1 if rst is None else dn
        else: nR += 1; up = 1 if rst is None else up
        if up and dn and rst is None: rst = t + tr
        iz.append((t, f0 + K*v))
    z = np.array(iz); kotu = np.nonzero(abs(z[:, 1]/(N*fR) - 1) > .005)[0]; return (z[kotu[-1] + 1, 0] if kotu[-1] + 1 < len(z) else np.inf), z


if __name__ == '__main__':
    fig, ax = plt.subplots(5, 1, figsize=(8.4, 5.2), sharex=True); r, v = 100., 500.; u, d = r + CQ, v + CQ; s = d + ND + TD; e = s + RQ; q = e + ND + TD; t = np.linspace(0, 1500, 3001); k = lambda a, b: 1.*((t >= a) & (t < b))
    for x, y, c, n in zip(ax, (k(r, r + 700), k(v, v + 700), k(u, e), k(d, e), k(s, q)), (COB, ACC, COB, ACC, BK), ('R', 'V', 'UP', 'DN', 'RST')): x.plot(t, y, color=c, lw=2); x.set_ylabel(n, rotation=0, labelpad=24, va='center'); x.set_yticks([]); x.set_ylim(-.2, 1.35); x.spines[['top', 'right']].set_visible(False)
    def ok(x, a, b, y, m, ha='center', dx=0): x.annotate('', (b, y), (a, y), arrowprops=dict(arrowstyle='<->', color=GR, lw=1.2, shrinkA=0, shrinkB=0)); x.text((a + b)/2 + dx, y + .12, m, ha=ha, fontsize=9.5, color=GR)
    ok(ax[2], r, u, .4, '$t_{CK-Q}$'); ok(ax[3], v, d, .4, '$t_{CK-Q}$'); ok(ax[3], d, e, .4, '$T_{\\mathrm{%s}}$' % T('ortusme', 'overlap').replace('ortusme', 'örtüşme')); ok(ax[4], d, s, .4, '$t_{VE}+t_d$' if LANG == 'tr' else '$t_{AND}+t_d$'); ok(ax[4], s, q, .4, '$T_{RST}$'); ax[4].set_xlabel(T('zaman (ps)', 'time (ps)')); fmt(ax[4]); ax[4].set_yticks([]); out(fig, 'p7-48-zaman'); print('ortusme', e - d, 'reset', q - s)
    x = np.linspace(-1, 1, 2001); fig, a = plt.subplots(1, 2, figsize=(9.2, 3.7))
    for tr, c in ((0, GR), (.1, COB), (.5, ACC)): m = abs(x); y = np.sign(x)*np.where(m < 1 - tr, m, m - 1); y[:-1][abs(np.diff(y)) > .5] = np.nan; a[0].plot(x*360, y, '--' if tr == .5 else '-', color=c, lw=2, label=dec(tr) + ' $T_R$')
    a[0].axhline(0, color=BK, lw=.7); a[0].set_xticks(range(-360, 361, 180)); a[0].set_xlabel(r'$\phi_e$ (°)'); a[0].set_ylabel(T('ortalama UP − DN', 'average UP − DN')); a[0].legend(frameon=False, title='$T_{RST}$', loc='upper left', fontsize=9)
    for tr, c in ((0, GR), (.1, COB), (.3, ACC)): h, z = kilit(tr/25e6); a[1].plot(z[:, 0]*1e6, z[:, 1]/1e9, color=c, lw=1.7, label=dec(tr) + ' $T_R$')
    a[1].set_xlabel(T('zaman (µs)', 'time (µs)')); a[1].set_ylabel(T('VCO frekansı (GHz)', 'VCO frequency (GHz)')); a[1].legend(frameon=False, title='$T_{RST}$', loc='lower right', fontsize=9); a[1].set_xlim(0, 25); fmt(*a); out(fig, 'p7-48-etki')
    for tr in (0, .05, .1, .2, .3, .4, .45, .5, .55): print(tr, kilit(tr/25e6)[0]*1e6)
