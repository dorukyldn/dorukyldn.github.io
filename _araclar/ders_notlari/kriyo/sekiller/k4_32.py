"""K4-32 şekli: düzgün ve kenarda yoğunlaşan tuzaklarla eşiğin sıcaklığa bağlılığı."""
from k4_31 import *


if __name__ == '__main__':
    N, cox = 1e18, .022; t = np.linspace(4.2, 300, 200); v = np.array([sum(vt_kriyo(N, x, cox)) for x in t]) + .05; fig, ax = plt.subplots(1, 2, figsize=(9.8, 4.2), sharey=True)
    for D, c, l in ((0, GR, T('tuzak yok', 'no traps')), (1e11, COB, '$D_u=10^{11}$'), (1e12, ACC, '$D_u=10^{12}$')): y = v + [dvt_tuzak(N, x, D, cox=cox) for x in t]; ax[0].plot(t, y, color=c, lw=2.3, label=l); print(D, y[0], y[-1], (y - v)[0]*1e3, (y - v)[-1]*1e3)
    for M, c, l in ((0, GR, T('tuzak yok', 'no traps')), (1e12, COB, '$N_0=10^{12}$'), (3e12, ACC, '$N_0=3\\times10^{12}$')): d = np.array([dvt_tuzak(N, x, 0, M, .01, cox) for x in t]); ax[1].plot(t, v + d, color=c, lw=2.3, label=l); print(M, [(x, round(np.interp(x, t, d)*1e3, 1)) for x in (4.2, 20, 50, 100, 150, 300)])
    ax[0].set_ylabel(T('eşik gerilimi (V)', 'threshold voltage (V)')); ax[0].set_title(T('düzgün tuzaklar (cm⁻² eV⁻¹)', 'uniform traps (cm⁻² eV⁻¹)'), fontsize=11); ax[1].set_title(T('bant kenarındaki tuzaklar (cm⁻²)', 'traps at the band edge (cm⁻²)'), fontsize=11)
    for a in ax: a.set_xlabel(T('sıcaklık (K)', 'temperature (K)')); a.legend(frameon=False, loc='lower left'); fmt(a)
    out(fig, 'k4-32-esik')
    for x in (77, 4.2):   # aralık 300 K değerinde sabit tutulsaydı
        dE = aralik(x) - aralik(300); ps = pF(N, x) + pFs(N, x); print(x, 'dEg meV', dE*1e3, 'gövde terimi farkı mV', (np.sqrt(2*eS*q*N*1e6*ps) - np.sqrt(2*eS*q*N*1e6*(ps - dE)))/cox*1e3, 'yalnız phi_ms', dE/2*1e3, 'yalnız 2phiF', dE*1e3)
