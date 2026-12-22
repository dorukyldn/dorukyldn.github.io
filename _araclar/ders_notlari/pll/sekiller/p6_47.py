"""P6-47 şekilleri: evirici halkada ısıl gürültü benzetimi (titremenin birikmesi) ve kırpışma köşesinin PLL çıkışına etkisi."""
from ortak import *
from p6_39 import idm, B, VT, C0
KT = 1.380649e-23*300


def sn(vgs, vds):
    """Uzun kanallı MOS ısıl gürültüsü (A^2/Hz, tek yanlı): doyumda gamma 2/3, vds=0'da 1."""
    vo = np.maximum(vgs - VT, 1e-9); e = np.clip(vds, 0, vo)/vo; return 4*KT*B*np.where(vgs > VT, vo, 0)*(1 - e + e*e/3)/(1 - e/2)


def halka(n, C, vdd, m=64, Ts=16e-9, dt=2e-13, seed=4):
    """m bağımsız halka; düğüm 0'ın yükselen geçiş anları (m, çevrim)."""
    g = np.random.default_rng(seed); x = np.zeros((m, n)); x[:, 1::2] = vdd; Z = [[] for _ in range(m)]; y0 = x[:, 0].copy(); h = vdd/2; amp = np.sqrt(1/(2*dt)); I = 0; K = int(Ts/dt)
    for k in range(K):
        vi = np.roll(x, 1, 1); ip = idm(vdd - vi, vdd - x); s = np.sqrt(sn(vdd - vi, vdd - x) + sn(vi, x))*amp; x = x + dt/C*(ip - idm(vi, x) + s*g.standard_normal((m, n))); I += ip.sum()/m/K
        for i in np.nonzero((y0 < h) & (x[:, 0] >= h))[0]: t = (k + (h - y0[i])/(x[i, 0] - y0[i]))*dt; Z[i].append(t) if not Z[i] or t - Z[i][-1] > 5e-11 else None
        y0 = x[:, 0].copy()
    q = min(map(len, Z)); return np.array([z[:q] for z in Z]), I


def kappa(Z):
    """sigma^2(t) = c t uydurması; döner c, f0, t, sigma."""
    D = Z[:, 5:] - Z[:, 5:6]; t = D.mean(0)[1:]; T0 = t[-1]/len(t); v = []
    for k in range(1, len(t) + 1): w = D[:, k:] - D[:, :-k]; v.append(((w - k*T0)**2).mean())
    v = np.array(v); u = len(t)//2; return (v[:u]*t[:u]).sum()/(t[:u]**2).sum(), 1/T0, t, np.sqrt(v)


def formul(I, vdd, f0, f, gn=2/3, gp=2/3): return 2*KT/I*((gn + gp)/(vdd - VT) + 1/vdd)*(f0/f)**2


if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    A = [(3, C0, 1.8), (3, C0*1.689, 1.8), (5, C0, 1.8), (3, C0, 1.2)]
    with ProcessPoolExecutor(4) as ex: R = list(ex.map(halka, *zip(*A)))
    S = []
    for q, (Z, I) in zip(A, R): c, f0, t, s = kappa(Z); S.append((t, s, c)); print(q, 'f0', f0/1e9, 'I uA', I*1e6, 'c', c, 'L(1M) benz', 10*np.log10(c*f0**2/1e12), 'formul', 10*np.log10(formul(I, q[2], f0, 1e6)), 'cevrim titremesi fs', s[0]*1e15)
    fig, ax = plt.subplots(1, 2, figsize=(9.4, 3.8)); Z = R[0][0]; D = (Z[:, 5:] - Z[:, 5:6]); D = D - D.mean(0); n = np.arange(D.shape[1])/4.9; [ax[0].plot(n, D[i]*1e12, lw=.9, color=COB, alpha=.5) for i in range(20)]; ax[0].set_xlabel(T('zaman (ns)', 'time (ns)')); ax[0].set_ylabel(T('kenar hatası (ps)', 'edge error (ps)')); t, s, c = S[0]; u = len(t)//2; ax[1].loglog(t[:u]*1e9, s[:u]*1e15, 'o', color=COB, ms=4, label=T('benzetim', 'simulation')); ax[1].loglog(t[:u]*1e9, np.sqrt(c*t[:u])*1e15, color=ACC, lw=1.8, label=r'$\propto\sqrt{t}$'); ax[1].set_xlabel(T('gözlem süresi (ns)', 'observation time (ns)')); ax[1].set_ylabel(T('birikmiş titreme (fs)', 'accumulated jitter (fs)')); ax[1].legend(frameon=False); fmt(*ax); from matplotlib.ticker import FixedLocator, NullLocator; ax[1].xaxis.set_major_locator(FixedLocator([.2, .5, 1, 2, 5])); ax[1].yaxis.set_major_locator(FixedLocator([100, 200, 400])); [(q.set_minor_locator(NullLocator()), q.set_major_formatter(FMT)) for q in (ax[1].xaxis, ax[1].yaxis)]; out(fig, 'p6-47-birikme')
    from p5_33 import PLL, FO
    p = PLL(); f = np.logspace(3, np.log10(20e6), 3000); H = abs(p.ntf(f)['vco'])**2; fig, ax = plt.subplots(1, 2, figsize=(9.4, 3.9)); w = lambda v: np.sqrt(((v[1:] + v[:-1])/2*np.diff(f)).sum())/2/np.pi/FO
    for fc, col in ((1e5, COB), (1e6, '#2a9d5c'), (1e7, ACC)): S = 2*10**-10.5*(1e6/f)**2*(1 + fc/f); l = {1e5: '100 kHz', 1e6: '1 MHz', 1e7: '10 MHz'}[fc]; ax[0].semilogx(f, 10*np.log10(S/2), color=col, lw=2, label=l); ax[1].semilogx(f, 10*np.log10(S*H/2), color=col, lw=2); print('kose', fc, 'fs', w(S*H)*1e15)
    print('yalniz isil', w(2*10**-10.5*(1e6/f)**2*H)*1e15); ax[0].legend(frameon=False, title=T('kırpışma köşesi', 'flicker corner')); ax[0].set_ylabel(T('VCO faz gürültüsü (dBc/Hz)', 'VCO phase noise (dBc/Hz)')); ax[1].set_ylabel(T('PLL çıkışında (dBc/Hz)', 'at the PLL output (dBc/Hz)')); [q.set_xlabel(T('kayma frekansı (Hz)', 'offset frequency (Hz)')) for q in ax]; ax[1].axvline(1e6, color=GR, ls='--', lw=1); fmt(*ax); out(fig, 'p6-47-kose')
