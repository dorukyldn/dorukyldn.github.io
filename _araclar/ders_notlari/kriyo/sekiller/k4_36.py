"""K4-36 şekilleri: iki kapasitörlü bölücü ve eğimin oksit kalınlığına bağlılığı."""
from k4_35 import *


def cd(NA, T, vsb=0.): return np.sqrt(eS*q*NA*1e6/(2*(1.5*pF(NA, T) + vsb)))      # zayıf evirtim ortası, F/m²


if __name__ == '__main__':
    eox = 3.9*8.854e-12; x = np.linspace(.5, 20, 300); fig, ax = plt.subplots(1, 2, figsize=(9.8, 4.1)); a = ax[0]; S0 = np.log(10)*k*300/q*1e3
    for N, c, l in ((1e16, GR, '10^{16}'), (1e17, COB, '10^{17}'), (1e18, ACC, '10^{18}')): y = S0*(1 + cd(N, 300)/(eox/(x*1e-9))); a.plot(x, y, color=c, lw=2.3, label=f'$N_A={l}$'); print(N, 'Cd mF', cd(N, 300)*1e3, 'S 2nm,10nm', np.interp([2, 10], x, y))
    a.axhline(S0, color=BK, lw=1, ls=':'); a.set_ylim(50, 200); a.set_xlabel(T('oksit kalınlığı (nm)', 'oxide thickness (nm)')); a.set_ylabel(T('eşik altı eğim, 300 K (mV/ondalık)', 'subthreshold slope, 300 K (mV/decade)')); a.legend(frameon=False); fmt(a); a = ax[1]; vb = np.linspace(-.4, 2, 200); cox = eox/5e-9
    for N, c, l in ((1e17, COB, '10^{17}'), (1e18, ACC, '10^{18}')): y = S0*(1 + cd(N, 300, vb)/cox); a.plot(vb, y, color=c, lw=2.3, label=f'$N_A={l}$'); print('vsb', N, np.interp([-.4, 0, 2], vb, y))
    a.axvline(0, color=BK, lw=.8, ls=':'); a.set_xlabel(T('gövde ters gerilimi $V_{SB}$ (V)', 'reverse body voltage $V_{SB}$ (V)')); a.set_ylabel(T('eşik altı eğim (mV/ondalık)', 'subthreshold slope (mV/decade)')); a.legend(frameon=False); fmt(a); out(fig, 'k4-36-egim')
    fig, a = canvas(6.4, 3.9, 74, 45)
    def cap(y, l): a.plot([24, 40], [y + 1.2]*2, color=BK, lw=2); a.plot([24, 40], [y - 1.2]*2, color=BK, lw=2); txt(a, 47, y, l, fs=12)
    a.plot([32, 32], [42, 34.2], color=BK, lw=1.6); cap(33, '$C_{ox}$'); a.plot([32, 32], [31.8, 15.2], color=BK, lw=1.6); cap(14, '$C_d$'); a.plot([32, 32], [12.8, 4], color=BK, lw=1.6); a.plot([25, 39], [4, 4], color=BK, lw=2); dot(a, 32, 23); txt(a, 23, 23, '$\\psi_S$', ACC, 13); txt(a, 23, 41, '$V_{GS}$', COB, 13); a.plot([32, 60, 60], [23, 23, 15.2], color=GR, lw=1.4, ls='--'); a.plot([54, 66], [15.2]*2, color=GR, lw=2); a.plot([54, 66], [12.8]*2, color=GR, lw=2); a.plot([60, 60, 32], [12.8, 6.5, 6.5], color=GR, lw=1.4, ls='--'); txt(a, 70, 14, '$C_{it}$', GR, 12); out(fig, 'k4-36-bolucu')
    for D in (1e10, 1e11, 1e12): print('Dit', D, 'Cit mF', q*D*1e4*1e3)
