"""Q2-22 şekilleri: Rabi salınımı (sayı ve eşevreli durum), geçirim tepeleri, dağılımlı kayma."""
from q2_21 import *


def gecis(f, D, g=.1, k=.01, y=.01): return abs((k/2)/(1j*(6 - f) + k/2 + g*g/(1j*(6 + D - f) + y/2)))**2


if __name__ == '__main__':
    t = np.linspace(0, 100, 3000); g = 2*np.pi*.01; P = lambda n: .5*(1 + np.cos(2*g*np.sqrt(n)*t)); fig, ax = plt.subplots(3, 1, figsize=(9.2, 5), sharex=True); t = np.linspace(0, 400, 4000)
    m = 9; n = np.arange(60); w = np.exp(-m)*np.cumprod(np.r_[1, m/np.arange(1, 60)]); Y = (P(1), P(9), (w[:, None]*.5*(1 + np.cos(2*g*np.sqrt(n)[:, None]*t))).sum(0))
    for a, y, c, s in zip(ax, Y, (COB, COB, ACC), (T('tek foton', 'one photon'), T('tam dokuz foton', 'exactly nine photons'), T('eşevreli, ortalama dokuz', 'coherent, nine on average'))): a.plot(t, y, color=c, lw=1.7); a.set_ylim(-.05, 1.5); a.margins(x=0); a.text(4, 1.2, s, fontsize=12)
    fmt(*ax); ax[1].set_ylabel(T('kübitin tabanda bulunma olasılığı', 'probability of the qubit in the ground state')); ax[2].set_xlabel(T('süre (ns)', 'time (ns)')); out(fig, 'q2-22-rabi'); print('dirilme zamanı ns', 2*np.pi*3/g, 'sönme ~', 1/g/np.sqrt(2)*1)
    f = np.linspace(5.7, 6.3, 1201); fig, ax = plt.subplots(1, 2, figsize=(10.2, 4))
    for D, c, n in ((0, COB, T('kübit rezonansta', 'qubit on resonance')), (50, GR, T('kübit uzakta', 'qubit far away'))): ax[0].plot(f, gecis(f, D), color=c, lw=2.3, ls='-' if D == 0 else '--', label=n)
    ax[0].legend(frameon=False, fontsize=10, loc='upper center'); ax[0].set_ylim(0, 1.45); ax[0].set_xlabel(T('sürme frekansı (GHz)', 'drive frequency (GHz)')); ax[0].set_ylabel(T('geçirim', 'transmission')); print('tepe', f[gecis(f, 0).argmax()], gecis(f, 0).max())
    x = np.arange(0, 61); D, G = 1., .1; e = lambda n: np.sqrt(G*G*n + D*D/4); kg = 1e3*-(e(x + 1) - e(x)); ke = 1e3*(e(x + 2) - e(x + 1)); b = ax[1]; b.plot(x, ke, color=ACC, lw=2.5, label=T('kübit uyarılmış', 'qubit excited')); b.plot(x, kg, color=COB, lw=2.5, label=T('kübit tabanda', 'qubit in ground')); b.axhline(10, color=GR, ls='--', lw=1.2); b.axhline(-10, color=GR, ls='--', lw=1.2); b.set_ylim(-14, 14); b.margins(x=0); b.set_xlabel(T('rezonatördeki foton sayısı', 'photons in the resonator')); b.set_ylabel(T('rezonatör kayması (MHz)', 'resonator shift (MHz)')); b.legend(frameon=False, fontsize=10, loc='center'); fmt(*ax); out(fig, 'q2-22-gecirim')
    print('kayma n=0', kg[0], ke[0], 'n=25', kg[25], ke[25], 'nkrit', D*D/4/G/G); print('faz farkı k=2 MHz', [2*np.degrees(np.arctan(2*c/2)) for c in (1, 10)])
