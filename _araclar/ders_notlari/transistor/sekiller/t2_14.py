"""T2-14 şekilleri: Gunn domeninin bir boyutlu benzetimi, çalışma kipleri, oyuklu üreteç."""
from t2_13 import *


def gunn(L=10e-4, n0=3e15, Eav=5e3, t_son=200e-12, N=200, dt=1.5e-14):
    """Sabit gerilimde sürüklenme-yayılma + Poisson; döner: x, anlık alanlar, t, akım (q n v ort., göreli)."""
    dx = L/N; x = np.linspace(0, L, N + 1); xc = (x[1:] + x[:-1])/2; nd = np.full(N, n0); nd[8:14] *= .75; n = nd.copy(); ep = 12.9*8.854e-14; D = 200.; g = np.linspace(0, 1e5, 4001); vg = hiz(g)[0]; It, Et, tt = [], [], []
    for s in range(int(t_son/dt)):
        r = np.r_[0, np.cumsum(1.602e-19*(n - nd)*dx/ep)]; E = r + Eav - r.mean(); v = np.interp(abs(E), g, vg)*np.sign(E); up = np.r_[n0, n]; J = up*v; J[1:-1] -= D*np.diff(n)/dx*-1*-1; n = np.maximum(n - dt*np.diff(J)/dx, 1e12)
        if s % 40 == 0: It.append(J[1:-1].mean()); Et.append(E.copy()); tt.append(s*dt)
    return x*1e4, np.array(Et), np.array(tt)*1e12, np.array(It)/n0/1e7


if __name__ == '__main__':
    x, E, t, I = gunn(); fig, ax = plt.subplots(1, 2, figsize=(9.6, 4)); a = ax[0]; k = (t > 60) & (t < 100); i0 = np.argmax(k) + int(np.argmax(I[k]))
    for d, c in zip((12, 30, 45, 60), (GR, MOR, COB, ACC)): j = min(np.searchsorted(t, t[i0] + d), len(t) - 1); a.plot(x, E[j]/1e3, color=c, lw=2, label=f'{d} ps')
    a.axhline(3.2, color=BK, lw=1, ls=':'); a.set_xlabel(T('katottan uzaklık (µm)', 'distance from cathode (µm)')); a.set_ylabel(T('alan (kV/cm)', 'field (kV/cm)')); a.legend(frameon=False, fontsize=10); a = ax[1]; a.plot(t, I, color=COB, lw=2); a.set_xlabel(T('zaman (ps)', 'time (ps)')); a.set_ylabel(T('akım (göreli)', 'current (relative)')); fmt(*ax); out(fig, 't2-14-domen')
    s = I[t > 60] - I[t > 60].mean(); F = np.fft.rfft(s*np.hanning(len(s)), 8192); f = np.fft.rfftfreq(8192, (t[1] - t[0])*1e-12); print('f GHz', f[np.argmax(abs(F))]/1e9, 'I', I[t > 60].min(), I[t > 60].max(), 'Emax', E.max(), 'nL', 3e12)
    for nn in (2e14, 5e14, 1e15, 2e15): x2, E2, t2, I2 = gunn(n0=nn, dt=2e-14, t_son=500e-12); print('nL', nn*1e-3, [round(float(np.ptp(I2[(t2 > u) & (t2 < u + 100)])), 4) for u in (100, 200, 300, 400)])
    fig, a = plt.subplots(figsize=(7.8, 4.2)); lo, hi = 1e11, 1e15
    for y0, y1, x0, c, l in ((1e6, 1e7, 1e12, COB, T('gecikmeli domen', 'delayed domain')), (1.25e7, 1e8, 1e12, MOR, T('sönümlü domen', 'quenched domain'))): a.fill([x0, 1e14, 1e14, x0], [y0, y0, y1, y1], color=c, alpha=.18, lw=0); a.text(1e13, (y0*y1)**.5, l, ha='center', va='center', color=c)
    a.plot([1e12, 1e14], [1.1e7]*2, color=BK, lw=3); a.text(1.15e14, 1.05e7, T('geçiş süresi kipi', 'transit-time mode'), va='center', fontsize=10.5); a.fill([lo, 1e12, 1e12, lo], [1e6, 1e6, 3e8, 3e8], color=GR, alpha=.15, lw=0); a.text(3.2e11, 1.6e7, T('kararlı\nkuvvetlendirme', 'stable\namplification'), ha='center', va='center', color=GR); xs = np.array([4e12, 1e14]); a.fill_between(np.logspace(12.5, 14.6, 50), np.maximum(np.logspace(12.5, 14.6, 50)/2e5, 1.1e8), np.logspace(12.5, 14.6, 50)/2e4, where=np.logspace(12.5, 14.6, 50)/2e4 > 1.1e8, color=ACC, alpha=.2, lw=0); a.text(6e13, 5e8, 'LSA', color=ACC, ha='center'); a.set_xscale('log'); a.set_yscale('log'); a.set_xlim(lo, hi); a.set_ylim(1e6, 3e9); a.set_xlabel(T('katkı × boy (cm⁻²)', 'doping × length (cm⁻²)')); a.set_ylabel(T('frekans × boy (cm/s)', 'frequency × length (cm/s)')); fmt(a); out(fig, 't2-14-kipler')
    fig, a = canvas(9.4, 3.8, 124, 50); a.plot([110, 14, 14, 110], [42, 42, 8, 8], color=BK, lw=2.4); a.plot([24, 24], [9, 41], color=GR, lw=5); a.plot([4, 24], [25, 25], color=GR, lw=3); a.plot([60, 60], [8, 14], color=BK, lw=5); a.add_patch(plt.Rectangle((56.5, 14), 7, 5, fc=ACC, lw=0)); a.plot([60, 60], [19, 48], color=BK, lw=5); a.plot([84, 84], [46, 30], color=COB, lw=4); arr(a, (96, 25), (118, 25), c=ACC)
    for u, w, l, c in ((25, 4, T('kısa devre pistonu', 'sliding short'), GR), (60, 4, T('Gunn diyodu', 'Gunn diode'), ACC), (69, 47, T('besleme', 'bias'), BK), (90, 47, T('ayar vidası', 'tuning screw'), COB), (106, 30, T('RF çıkışı', 'RF output'), ACC), (42, 3.8, '', BK)): txt(a, u, w, l, c, 10.5, ha='left' if u in (69, 90) else 'center')
    a.annotate('', (59, 25), (25, 25), arrowprops=dict(arrowstyle='<|-|>', color=GR)); txt(a, 42, 28.5, '≈ λ/2', GR); out(fig, 't2-14-oyuk')
