from k6_57 import *
from math import erfc

if __name__ == '__main__':
    tau = np.geomspace(1e-8, 1e-3, 300); dI, R, T1 = .3e-9, 5e4, 5e-3; fig, a = plt.subplots(figsize=(8, 4.1))
    for te, c, l in ((4, COB, T('soğuk LNA, 4 K', 'cold LNA, 4 K')), (300, ACC, T('oda sıcaklığı, 300 K', 'room temperature, 300 K'))):
        sg = np.sqrt(4*kb*te/R/(2*tau)); e = np.array([.5*erfc(dI/(2*np.sqrt(2)*s)) for s in sg]) + tau/(2*T1); a.loglog(tau, e, color=c, lw=2.4, label=l); i = e.argmin(); print(l, 'en iyi', tau[i], e[i], 'ilk %1', tau[np.argmax(e < .01)])
    a.loglog(tau, tau/(2*T1), color=GR, lw=1.3, ls='--', label=T('spin gevşemesi, $T_1$ = 5 ms', 'spin relaxation, $T_1$ = 5 ms')); fmt(a); a.set_ylim(1e-5, 60); a.set_xticks([1e-8, 1e-6, 1e-4]); a.set_xticklabels(['10 ns', '1 µs', '100 µs']); a.set_yticks([1e-4, 1e-2, 1]); a.set_yticklabels(['10⁻⁴', '10⁻²', '1']); a.set_xlabel(T('okuma süresi', 'readout time')); a.set_ylabel(T('okuma hatası', 'readout error')); a.legend(frameon=False, fontsize=10.5, loc='upper right'); out(fig, 'k6-58-hata')
    v = np.linspace(.03, .5, 200); ip = lambda v, th: np.sqrt(4/3*v*(2 + th*v)*(1 + th*v)**2/th); dbm = lambda A: 10*np.log10(A**2/2/50/1e-3); fig, a = plt.subplots(figsize=(8, 3.9))
    for th, c, l, v0 in ((.6, ACC, '300 K', .25), (1.5, COB, '4 K', .12)): a.plot(v, dbm(ip(v, th)), color=c, lw=2.4, label=l); a.plot(v0, dbm(ip(v0, th)), 'o', color=c, ms=8); print(l, v0, dbm(ip(v0, th)))
    fmt(a); a.set_xlabel(T('aşma gerilimi $V_{GS}-V_T$ (V)', 'overdrive $V_{GS}-V_T$ (V)')); a.set_ylabel('IIP3 (dBm)'); a.legend(frameon=False, fontsize=10.5); out(fig, 'k6-58-iip3')
