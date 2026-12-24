"""T7-43 şekilleri: Kirk etkisinde kolektör alanı; akımla gecikme; baz geçiş süresi."""
from t7_42 import *


def jkirk(NC, WC, V, v=1e7):
    """Kirk akım yoğunluğu (A/cm²): alan baz ucunda sıfırlanır; WC cm."""
    return Q*v*(NC + 2*ES*V/(Q*WC**2))


def tauB(W, D=10.):
    return W*W/2/D


if __name__ == '__main__':
    NC, WC, V, v = 2e16, 3e-5, 2.7, 1e7; fig, a = plt.subplots(figsize=(7.8, 3.8)); JK = jkirk(NC, WC, V); J0 = Q*v*NC; print('J0 mA/um2', J0/1e5, 'JK', JK/1e5, 'yalniz katki', J0/1e5)
    x = np.linspace(0, WC, 300)
    for f, c in ((0, COB), (J0, MOR), (JK, ACC)):
        s = Q*(NC - f/(Q*v))/ES; E0 = V/WC + s*WC/2; E = E0 - s*x
        if s > 0 and E[-1] < 0: E0 = np.sqrt(2*s*V); E = np.clip(E0 - s*x, 0, None)
        a.plot(x*1e4*1e3, E/1e4, color=c, lw=2.4, label=(T('düşük akım', 'low current') if f == 0 else f'{dec(round(f/1e5, 1))} mA/µm²')); print(f/1e5, E[0]/1e4, E[-1]/1e4)
    a.legend(frameon=False); a.set_ylim(0, 24); a.set_xlim(0, 300); a.set_xlabel(T('bazdan uzaklık (nm)', 'distance from the base (nm)')); a.set_ylabel(T('alan (V/µm)', 'field (V/µm)')); fmt(a); out(fig, 't7-43-kirk')
    J = np.logspace(3.5, 6, 200); fig, a = plt.subplots(figsize=(7.8, 3.8)); C = 8e-7
    for n, c in ((2e16, COB), (1e17, ACC)):
        k = jkirk(n, WC, V); wb = 4e-6 + WC*np.clip(1 - np.sqrt(np.clip((k - J0*0)/np.maximum(J, k), 0, 1)), 0, 1); t = VT*C/J + tauB(wb) + WC/2/v*0 + 1e-12; g = 1/(2*np.pi*t)/1e9; a.semilogx(J/1e5, g, color=c, lw=2.4, label=T('kolektör ', 'collector ') + ('2·10¹⁶' if n == 2e16 else '10¹⁷')); print(n, 'JK', k/1e5, 'tepe', g.max(), J[g.argmax()]/1e5)
    a.legend(frameon=False); a.set_ylim(0, None); a.set_xticks([.05, .1, .5, 1, 5, 10]); a.set_xticklabels([dec(q) for q in (.05, .1, .5, 1, 5, 10)]); a.set_xlabel(T('akım yoğunluğu (mA/µm²)', 'current density (mA/µm²)')); a.set_ylabel(T('kesim frekansı (GHz)', 'cut-off frequency (GHz)')); a.yaxis.set_major_formatter(lambda q, p: dec(round(q))); out(fig, 't7-43-ft')
    for W in (1000, 300, 100, 50, 20): t = tauB(W*1e-7); print(W, 'nm tau ps', t*1e12, 'f GHz', 1/2/np.pi/t/1e9, 'Cd 1mA fF', t/VT*1e-3*1e15, 'beta tau_n=1ns', 1e-9/t)
