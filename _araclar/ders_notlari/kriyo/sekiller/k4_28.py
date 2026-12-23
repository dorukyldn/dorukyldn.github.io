"""K4-28 şekilleri: yük tabanlı transfer eğrisi ve eşik altı salınımı."""
from k4_27 import *


def transfer(T, mu, NA=1e18, cox=.02, wl=3., vds=.02, phm=4.05, tam=False):
    """(V_GB, I_DS): küçük V_DS'de I = mu (W/L) Q_m V_DS; mu cm²/Vs."""
    p = np.linspace(.02, 1.45, 60000); Qt, Qf, Qm = yuk(p, NA, T, tam); v = phm - 4.05 - aralik(T)/2 - (pF(NA, T) if tam else pFs(NA, T)) + p + Qt/cox; m = Qm < .06; return v[m], mu*1e-4*wl*Qm[m]*vds


if __name__ == '__main__':
    fig, ax = plt.subplots(1, 2, figsize=(9.8, 4.2))
    for x, mu, c in ((300, 300, ACC), (4.2, 750, COB)):
        v, i = transfer(x, mu); ax[0].semilogy(v, i, color=c, lw=2.3, label=f'{dec(x)} K'); ax[1].plot(v, i*1e6, color=c, lw=2.3); L = np.log10(i); w = np.interp([-9, -8], L, v); print(x, 'SS mV/dek', (w[1] - w[0])*1e3, 'V(1e-7)', np.interp(-7, L, v), 'I(1.6V)', np.interp(1.6, v, i)); X = (v, i) if x == 300 else X
    g = np.linspace(.2, 1.9, 4000); e = np.interp(g, v, i) - np.interp(g, *X); s = [float(g[j]) for j in np.where(np.diff(np.sign(e)) != 0)[0]]; print('kesişme', s)
    ax[0].set_ylim(1e-13, 1e-4); ax[0].set_ylabel(T('akım (A), logaritmik', 'current (A), logarithmic')); ax[1].set_ylabel(T('akım (µA)', 'current (µA)').replace('µ', '10⁻⁶ ')); ax[0].legend(frameon=False, loc='lower right')
    for a in ax: a.set_xlim(.0, 1.8); a.set_xlabel(T('kapı–gövde gerilimi (V)', 'gate-to-body voltage (V)')); fmt(a)
    ax[1].set_ylim(0, 60); out(fig, 'k4-28-transfer')
    t = np.geomspace(1, 300, 300); n = 1.3; fig, a = plt.subplots(figsize=(8.4, 4.2)); y0 = np.log(10)*n*k*t/q*1e3; W = 3.5e-3; y1 = np.log(10)*n*W*(1 + (k*t/q/W)**3)**(1/3)*1e3
    a.loglog(t, y0, color=GR, lw=1.8, ls='--', label=r'$n\,(kT/q)\ln 10$'); a.loglog(t, y1, color=COB, lw=2.4, label=T('ölçümlerdeki doyma (temsilî)', 'saturation in measurements (typical)')); y2 = y0 + 2.303*q*5e15/(4*.05)*1e3; a.loglog(t, y2, color=ACC, lw=1.8, label=T('tek düzeyli tuzak terimi, $5\\times10^{11}$ cm⁻²', 'single-level trap term, $5\\times10^{11}$ cm⁻²')); a.set_xlabel(T('sıcaklık (K)', 'temperature (K)')); a.set_ylabel(T('eşik altı eğim (mV/ondalık)', 'subthreshold swing (mV/decade)')); a.legend(frameon=False); fmt(a); a.set_xticks([1, 4.2, 10, 77, 300]); a.set_xticklabels(['1', dec(4.2), '10', '77', '300']); a.minorticks_off(); out(fig, 'k4-28-salinim')
    for x in (4.2, 77, 300): print(x, np.interp(x, t, y0), np.interp(x, t, y1), np.interp(x, t, y2))
    for D in (1e13, 5e11): print('Nit', D, 'terim mV', 2.303*q*D*1e4/(4*.05)*1e3, 'cox .02', 2.303*q*D*1e4/(4*.02)*1e3)
    print('Dit gerek', (10/(2.303*k*4.2/q*1e3) - 1.3)*.05/q/1e4)
