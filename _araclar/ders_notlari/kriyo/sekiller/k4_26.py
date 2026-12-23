"""K4-26 şekilleri: Fermi düzeyi (FD, tam ve eksik iyonlaşma), Poisson çözümü 300/4,2 K."""
from k3_25 import *


def eta_fd(u):
    """F1/2 tersini sayısal bulur: p/Nv = u -> (EV-EF)/kT."""
    lo, hi = -80., 4000.
    for _ in range(60):
        m = (lo + hi)/2; x = np.linspace(0, np.sqrt(max(m, 0) + 40), 3000); f = 2*x*x/(1 + np.exp(np.clip(x*x - m, -500, 500))); v = 2/np.sqrt(np.pi)*((f[1:] + f[:-1])/2*np.diff(x)).sum(); lo, hi = (m, hi) if v < u else (lo, m)
    return lo


def poisson(NA, T, ps, Ed=.045, g=4, n=6000):
    """Gövdeden yüzeye: psi, derinlik (nm), iyonlaşan ve serbest delik oranı."""
    U = k*T/q; psi = np.geomspace(1e-6, ps, n); f0 = np.exp(lnfr(NA, T)); fi = fbuk(psi, NA, T); p = f0*np.exp(-psi/U); r = q*NA*1e6*(fi - p); E2 = 2/eS*np.concatenate(([0], np.cumsum((r[1:] + r[:-1])/2*np.diff(psi)))); E = np.sqrt(np.maximum(E2, 1e-30)); i = E > 1e2; psi, E, fi, p = psi[i], E[i], fi[i], p[i]; dy = np.diff(psi)*(1/E[1:] + 1/E[:-1])/2; y = np.concatenate((np.cumsum(dy[::-1])[::-1], [0])); return psi, y*1e9, fi, p, E


if __name__ == '__main__':
    fig, a = plt.subplots(figsize=(8.6, 4.4)); t = np.geomspace(.1, 300, 90)
    for N, c, l in ((1e12, GR, '10^{12}'), (1e15, MOR, '10^{15}'), (4e18, ACC, '4\\times10^{18}')):
        y = [-(k*x/q)*eta_fd(N/nler(x)[1]) for x in t]; z = [aralik(x)/2 - pFs(N, x) + .75*0 for x in t]; m = np.array([abs(v) < 1 for v in y]); a.semilogx(t[m], np.array(y)[m]*1e3, color=c, lw=1.4, ls='--'); z = [(k*x/q)*(np.log(nler(x)[1]/N) - lnfr(N, x)) for x in t]; a.semilogx(t, np.array(z)*1e3, color=c, lw=2.4, label=f'$N_A={l}$'); print(N, 'eksik', [(x, round(float((k*x/q)*(np.log(nler(x)[1]/N) - lnfr(N, x)))*1e3, 2)) for x in (.1, 4.2, 77, 120, 300)], 'tam FD', [(x, round(-(k*x/q)*eta_fd(N/nler(x)[1])*1e3, 2)) for x in (.1, 4.2, 77, 120, 300)])
    a.semilogx(t, 3*k*t/q*1e3, color=COB, lw=1.4, ls=':', label='$3kT$'); a.axhline(0, color=BK, lw=.9); a.text(.12, -14, '$E_V$', fontsize=10.5); a.set_ylim(-60, 200); a.set_xticks([.1, 1, 10, 100]); a.set_xticklabels([dec(v) for v in (.1, 1, 10, 100)]); a.set_xlabel(T('sıcaklık (K)', 'temperature (K)')); a.set_ylabel('$E_F-E_V$ (meV)'); a.legend(frameon=False, loc='upper left'); fmt(a); out(fig, 'k4-26-fermi')
    fig, ax = plt.subplots(1, 2, figsize=(9.8, 4), sharey=True)
    for a, x in zip(ax, (300, 4.2)): psi, y, fi, p, E = poisson(1e17, x, .5); a.plot(y, 100*fi, color=ACC, lw=2.3, label=T('iyonlaşmış alıcı', 'ionised acceptors')); a.plot(y, 100*p, color=COB, lw=2.3, ls='--', label=T('serbest delik', 'free holes')); a.set_xlim(0, 140); a.set_title(dec(x) + ' K', fontsize=11.5); a.set_xlabel(T('yüzeyden derinlik (nm)', 'depth from surface (nm)')); fmt(a); print(x, 'alan yüzey V/cm', E[-1]/100, 'geçiş', np.interp([10, 90], (100*(fi - p))[::1], y))
    ax[0].set_ylabel(T('$N_A$’nın yüzdesi', 'percent of $N_A$')); ax[1].legend(frameon=False, loc='center left', bbox_to_anchor=(0, .5)); out(fig, 'k4-26-poisson'); print('W', np.sqrt(2*eS*.5/(q*1e23))*1e9, '22.5meV/kT 0.1K', .0225/(k*.1/q), 'hf')
