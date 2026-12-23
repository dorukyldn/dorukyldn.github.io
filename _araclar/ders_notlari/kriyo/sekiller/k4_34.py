"""K4-34 şekilleri: sıcaklıkla kapalı akım, uzun ve kısa kanalda akım oranı."""
from k4_33 import *


if __name__ == '__main__':
    fig, ax = plt.subplots(1, 2, figsize=(9.8, 4.2)); a = ax[0]; t = np.linspace(4.2, 300, 300); n = 1.3; vt = .35 + 4.5e-4*(300 - np.maximum(t, 50)); U = k*t/q
    y0 = -(vt/(n*U*np.log(10))); W = 3.5e-3; y1 = -(vt/(n*W*(1 + (U/W)**3)**(1/3)*np.log(10))); a.plot(t, y0 - 7, color=GR, lw=1.8, ls='--', label=T('ideal eğim', 'ideal slope')); a.plot(t, y1 - 7, color=COB, lw=2.4, label=T('10 mV/ondalık taban', '10 mV/decade floor')); a.axhline(np.log10(1.6e-19), color=ACC, lw=1.4, ls=':'); a.text(165, np.log10(1.6e-19) - 3.4, T('saniyede bir elektron', 'one electron per second'), color=ACC, ha='left'); a.set_ylim(-60, 0); a.set_xlabel(T('sıcaklık (K)', 'temperature (K)')); a.set_ylabel(T('$V_{GS}=0$ akımı, $\\log_{10}$ (A)', 'current at $V_{GS}=0$, $\\log_{10}$ (A)')); a.legend(frameon=False, loc='lower right'); fmt(a); print('log Ioff', [(x, float(np.interp(x, t, y0 - 7)), float(np.interp(x, t, y1 - 7))) for x in (4.2, 77, 150, 200, 300)], '1e/s sıcaklığı', t[np.argmin(abs(y1 - 7 - np.log10(1.6e-19)))])
    a = ax[1]; v = np.linspace(.3, 1.6, 500)
    def ids(v, vt, mu, vs, L, U, vd=1.): ov = np.maximum(2*n*U*np.logaddexp(0, (v - vt)/(2*n*U)), 1e-30); Ec = 2*vs/mu; vds = ov*Ec*L/(ov + Ec*L); vds = np.minimum(vds, vd); return mu/(1 + vds/(Ec*L))*(ov*vds - vds**2/2)/L
    for L, c, l in ((1e-6, COB, T('uzun kanal, 1 µm', 'long channel, 1 µm')), (3e-8, ACC, T('kısa kanal, 30 nm', 'short channel, 30 nm'))): s = (4., 1.25) if L > 1e-7 else (2., 1.25); r = ids(v, .47, .03*s[0], 1e5*s[1], L, 3.5e-3)/ids(v, .35, .03, 1e5, L, .0259); a.plot(v, r, color=c, lw=2.4, label=l); i = np.where(np.diff(np.sign(r - 1)))[0]; print(l, 'kesişme', v[i], 'oran 1V,1.5V', np.interp([1, 1.5], v, r))
    a.axhline(1, color=BK, lw=.9, ls=':'); a.set_xlabel('$V_{GS}$ (V)'); a.set_ylabel(T('doyma akımı oranı, 4,2 K / 300 K', 'saturation current ratio, 4.2 K / 300 K')); a.legend(frameon=False); fmt(a); out(fig, 'k4-34-akim')
    for x in (300, 77, 10, 4.2): print(x, 'exp(-0.1/U) log10', -.1/(k*x/q)/np.log(10))
