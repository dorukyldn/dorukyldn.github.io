"""K3-22 şekilleri: enerjiye göre elektron dağılımı, ni ve sayı sınırı, ni'yi değiştiren üç etken."""
from k3_21 import *

if __name__ == '__main__':
    fig, ax = plt.subplots(1, 2, figsize=(9.8, 4.1)); a = ax[0]; e = np.linspace(.0005, .25, 600)
    for x, c in ((300, ACC), (200, MOR), (110, COB)): a.plot(e*1e3, (np.log(g3(e, MN)) - (e + aralik(x)/2)/(k*x/q))/np.log(10), color=c, lw=2.2, label=dec(x) + ' K')
    a.set_xlabel('$E-E_C$ (meV)'); a.set_ylabel(r'$\log_{10}(g_C f)$ (cm$^{-3}$eV$^{-1}$)'); a.legend(frameon=False); fmt(a); a = ax[1]; t = np.geomspace(4.2, 400, 500); y = np.array([ln_ni(x)/np.log(10) for x in t]); a.semilogx(t, y, color=ACC, lw=2.4); a.axhline(-308, color=COB, lw=1.4, ls='--'); a.text(26, -300, T('çift duyarlıklı sayı sınırı', 'double-precision limit'), color=COB, fontsize=10); a.set_xticks([4.2, 10, 30, 77, 300]); a.set_xticklabels([dec(v) for v in (4.2, 10, 30, 77, 300)]); a.set_xlabel(T('sıcaklık (K)', 'temperature (K)')); a.set_ylabel(r'$\log_{10} n_i$ (cm$^{-3}$)'); a.minorticks_off(); a.spines['top'].set_visible(False); a.spines['right'].set_visible(False); out(fig, 'k3-22-dagilim'); print('sınır T', np.interp(-308, y, t))
    for x in (400, 300, 250, 200, 110, 77, 4.2): l = ln_ni(x)/np.log(10); print(x, 'log ni', l, 'küp kenarı m', 10**(-l/3)*1e-2, 'Eg', aralik(x), 'NcNv', '%.3g' % (nler(x)[0]*nler(x)[1]))
    for x in (110, 77): p = 1.5*np.log10(x/300); g = -(aralik(x) - aralik(300))/(2*k*x/q)/np.log(10); b = -aralik(300)/(2*q**0)*(1/(k*x/q) - 1/(k*300/q))/np.log(10); print(x, 'NcNv', p, 'aralık', g, 'kT', b)
    kT = k*300/q; e = np.linspace(0, .4, 8000); w = np.sqrt(e)*np.exp(-e/kT); print('ort enerji/kT', (e*w).sum()/w.sum()/kT, 'tepe', e[w.argmax()]/kT)
