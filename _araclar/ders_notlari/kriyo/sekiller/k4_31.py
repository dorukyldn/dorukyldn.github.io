"""K4-31 şekilleri: arayüz tuzaklarının enerji dağılımı ve eşiğe katkısı."""
from k4_30 import *


def ngauss(x): return 1/(1 + np.exp(np.clip(x, -600, 600)))


def dvt_tuzak(NA, T, Du=0., N0=0., sig=.011, cox=.05):
    """Eşikte dolu alıcı tuzakların eşiğe katkısı (V). Du /cm²eV, N0 /cm² (E_C'de yarım Gauss)."""
    a = pF(NA, T); u = max(a, 0)*Du; Ef = -(aralik(T)/2 - a); e = np.linspace(-6*sig, 0, 4000); D = N0/(sig*np.sqrt(np.pi))*np.exp(-(e/sig)**2); g = np.sum(D*ngauss((e - Ef)/(k*T/q)))*(e[1] - e[0]); return q*(u + g)*1e4/cox


if __name__ == '__main__':
    fig, ax = plt.subplots(1, 2, figsize=(9.8, 4.1)); a = ax[0]; e = np.linspace(-.56, 0, 1500); s = .02; a.semilogy(e*1e3, 1e10 + 0*e, color=GR, lw=1.8, ls='--', label=T('düzgün (kopuk bağlar)', 'uniform (dangling bonds)')); a.semilogy(e*1e3, 1e10 + 6e11/(s*np.sqrt(np.pi))*np.exp(-(e/s)**2), color=ACC, lw=2.4, label=T('kenarda Gauss eklenince', 'with a Gaussian at the edge')); a.set_xlim(-560, 0); a.set_ylim(1e9, 1e14); a.set_xlabel(T('$E-E_C$ (meV)', '$E-E_C$ (meV)')); a.set_ylabel(T('tuzak yoğunluğu (cm⁻² eV⁻¹)', 'trap density (cm⁻² eV⁻¹)')); a.legend(frameon=False, loc='upper left'); fmt(a); a = ax[1]; t = np.linspace(4.2, 300, 200); N = 1e18
    v = np.array([sum(vt_kriyo(N, x)) for x in t])*1e3; y1 = np.array([dvt_tuzak(N, x, 1e11) for x in t])*1e3; y2 = np.array([dvt_tuzak(N, x, 1e10, 6e11) for x in t])*1e3
    for y, c, l in ((v, GR, T('tuzaksız', 'no traps')), (v + y2, ACC, T('tuzaklı', 'with traps'))): a.plot(t, y - y[-1], color=c, lw=2.3, label=l); print(l, y[0] - y[-1], np.interp(77, t, y) - y[-1])
    a.set_xlabel(T('sıcaklık (K)', 'temperature (K)')); a.set_ylabel(T('300 K’ye göre eşik artışı (mV)', 'threshold rise from 300 K (mV)')); a.legend(frameon=False); fmt(a); out(fig, 'k4-31-tuzak'); print('düzgün katkı', y1[0], y1[-1], 'kenar', (y2 - y1)[0], (y2 - y1)[-1])
    for x in (300, 77, 4.2):
        A, B, D = 2*pF(N, x), 2*pFs(N, x), pF(N, x) + pFs(N, x); U = k*x/q; print(x, 'psi tam, NA-, NA', A, B, D, 'n oranı (NA- ölçütü) log10', (B - D)/U/np.log(10), 'EC-EF tam', aralik(x)/2 - pF(N, x))
