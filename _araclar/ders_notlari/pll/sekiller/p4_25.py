"""P4-25 şekilleri: yük pompalı döngünün dalgaları, Bode, faz payı, örnekleme sınırı. cp(): PFD + yük pompası + RC1 olay benzetimi (kesin)."""
from ortak import *


def cp(K, wz, n, fe=0., ph0=0., fR=1., dn=1.):
    """K = ICP KVCO R/(2 pi N) (rad/s), wz = 1/RC1. fe: başlangıç frekans hatası (Hz, fR-fV), ph0: V'nin geç kalması (periyot). Frekans birimi Hz.
    Döner: S = [(t, q, u, f)] olaylar (q: pompa -1/0/1, u: integral yolu frekansı Hz), E = her R kenarında faz hatası (periyot)."""
    T_ = 1/fR; Kp = K; q = [0, 0]; t = 0.; th = 1 - ph0*1.; u = fR - fe; S = []; E = []; k = 0; tV = None; nR = 0; nV = 0
    while nR < n:
        s = q[0] - dn*q[1]; f = u + Kp*s; a = Kp*wz*s; tr = nR*T_ - t; d = 1 - th     # V'nin bir sonraki kenarına kalan faz
        if abs(a) < 1e-15: tv = d/f if f > 0 else np.inf
        else: D = f*f + 2*a*d; tv = 2*d/(f + np.sqrt(D)) if D >= 0 and f + np.sqrt(max(D, 0)) > 0 else np.inf
        S.append((t, s, u, f)); h = min(tr, tv); th += f*h + a*h*h/2; u += a*h; t += h; S.append((t, s, u, u + Kp*s))
        if tr <= tv: E.append(1 - th + nR - nV); nR += 1; q[0] = 1
        else: th = 0.; nV += 1; q[1] = 1
        if q[0] and q[1]: q = [0, 0]
    return np.array(S), np.array(E)


def tam(k): """wu/wz (kesin), k = K/wz."""; return np.sqrt((k*k + np.sqrt(k**4 + 4*k*k))/2)


if __name__ == '__main__':
    K, wz = 2*np.pi*.045, 2*np.pi*.012; S, E = cp(K, wz, 9, 0., .32); fig, ax = plt.subplots(4, 1, figsize=(8.4, 5.4), sharex=True, gridspec_kw=dict(height_ratios=[1, 1, 1, 1.5]))
    t = np.linspace(-.05, 8, 9000); R = (t % 1 < .5) & (t >= 0); TH = np.interp(t, S[:, 0], np.r_[0, np.cumsum(np.diff(S[:, 0])*(S[1:, 3] + S[:-1, 3])/2)]) + 1 - .32; V = (TH % 1 < .5) & (TH >= 1); i = np.clip(np.searchsorted(S[:, 0], t, 'right') - 1, 0, None)
    for a, y, c, l in zip(ax, (R, V, S[i, 1]*(t >= 0)), (COB, ACC, BK), ('R', 'V', '$i_{cp}/I_{CP}$')): a.plot(t, y*1., color=c, lw=1.9); a.set_ylabel(l, rotation=0, labelpad=24, va='center'); a.set_ylim(-1.2 if a is ax[2] else -.2, 1.25)
    ax[3].plot(np.r_[-.05, S[:, 0]], (np.r_[S[0, 2], S[:, 3]] - S[0, 2])/K, color=COB, lw=1.9); ax[3].plot(np.r_[-.05, S[:, 0]], (np.r_[S[0, 2], S[:, 2]] - S[0, 2])/K, '--', color=GR, lw=1.4); ax[3].set_ylabel(r'$\Delta V_c/(I_{CP}R)$'); ax[3].set_xlabel(T('zaman / $T_R$', 'time / $T_R$')); ax[3].set_xlim(-.05, 8); fmt(*ax); out(fig, 'p4-25-dalga')
    w = np.logspace(-2, 3, 500); k = 6.; L = lambda x: k*np.sqrt(1 + x*x)/x**2; fig, ax = plt.subplots(2, 1, figsize=(8.2, 5.2), sharex=True); ax[0].semilogx(w, 20*np.log10(L(w)), color=COB, lw=2.2); ax[0].axhline(0, color=BK, lw=.8); ax[1].semilogx(w, -180 + np.degrees(np.arctan(w)), color=ACC, lw=2.2); wu = tam(k); print('k=6 wu', wu, np.degrees(np.arctan(wu)))
    for a in ax: a.axvline(1, color=GR, ls=':'); a.axvline(wu, color=GR, ls='--')
    ax[0].text(1.1, 95, r'$\omega_z$'); ax[0].text(wu*1.1, 95, r'$\omega_u$'); ax[0].set_ylim(-60, 115); ax[0].text(.075, 75, T('−40 dB/on kat', '−40 dB/dec'), fontsize=10); ax[0].text(60, 6, T('−20 dB/on kat', '−20 dB/dec'), fontsize=10); ax[0].set_ylabel(T('$|L|$ (dB)', '$|L|$ (dB)')); ax[1].set_ylabel(T('faz (°)', 'phase (°)')); ax[1].set_yticks([-180, -135, -90]); ax[1].set_xlabel(r'$\omega/\omega_z$')
    ax[1].annotate('', (wu, -180), (wu, -180 + np.degrees(np.arctan(wu))), arrowprops=dict(arrowstyle='<->', color=COB)); ax[1].text(wu*1.15, -150, T('faz payı', 'phase margin'), color=COB, fontsize=10); fmt(*ax); out(fig, 'p4-25-bode')
    for k in (.25, 1, 2, 4, 10, 16): x = tam(k); print('k', k, 'zeta', np.sqrt(k)/2, 'wu/K', x/k, 'PM', np.degrees(np.arctan(x)), 'yaklasik', np.degrees(np.arctan(k)))
    fig, a = plt.subplots(figsize=(8.2, 4))
    for r, c in ((.25, ACC), (2, COB), (16, GR)):
        K = 2*np.pi*.02; _, E = cp(K, K/r, 61, 0., .05); tt = np.linspace(0, 60, 1201); p = np.roots([1, K, K*K/r]).astype(complex); p = p + np.array([0, 1e-9]); y = (p[0]*np.exp(p[0]*tt) - p[1]*np.exp(p[1]*tt))/(p[0] - p[1])
        a.plot(np.arange(61), E/.05, 'o', color=c, ms=3.4); a.plot(tt, y.real, color=c, lw=1.7, label=r'$\omega_K/\omega_z$ = ' + dec(r)); print(r, 'en buyuk fark', abs(E/.05 - y.real[::20]).max(), 'dip', E.min()/.05, y.real.min())
    a.axhline(0, color=BK, lw=.8); a.set_xlabel(T('referans çevrimi', 'reference cycle')); a.set_ylabel(T('faz hatası / basamak', 'phase error / step')); a.legend(frameon=False); fmt(a); out(fig, 'p4-25-basamak')
