"""K3-25 şekilleri: tuzakta kalma süresi (Poole–Frenkel), çarpma iyonlaşması."""
from k3_24 import *
YIL = 3.156e7


def pf(F): return np.sqrt(q*F*100/(np.pi*eS))          # engel inişi, V; F: V/cm
def ltau(T, F=0., Ed=.045): return ((Ed - pf(F))/(k*T/q) - Ed/(k*25/q))/np.log(10)   # log10 s; 25 K'de 1 s'ye oturtuldu
def alfa(F, T):
    g = np.tanh(.063/(2*k*300/q))/np.tanh(.063/(2*k*T/q)); return g*7.03e5*np.exp(-g*1.231e6/F)


if __name__ == '__main__':
    fig, ax = plt.subplots(1, 2, figsize=(9.8, 4.1)); a = ax[0]; t = np.linspace(6, 60, 400)
    for F, c, l in ((0, ACC, '0'), (1e3, MOR, '10^3'), (3.3e3, COB, T('3{,}3\\times10^3', '3.3\\times10^3')), (1e4, GR, '10^4')): a.plot(t, ltau(t, F), color=c, lw=2.2, label=f'${l}$ V/cm'); print(F, 'iniş mV', pf(F)*1e3, 'log tau 4.2,10,25,40,77', [round(float(ltau(x, F)), 1) for x in (4.2, 10, 25, 40, 77)])
    a.axhline(np.log10(YIL), color=GR, lw=.9, ls=':'); a.text(44, 8.4, T('1 yıl', '1 year'), fontsize=10); a.axhline(0, color=GR, lw=.9, ls=':'); a.text(44, .9, '1 s', fontsize=10); a.set_ylim(-12, 30); a.set_xlabel(T('sıcaklık (K)', 'temperature (K)')); a.set_ylabel(T('$\\log_{10}$ bekleme süresi (s)', '$\\log_{10}$ dwell time (s)')); a.legend(frameon=False); fmt(a); a = ax[1]; F = np.linspace(1.2e5, 6e5, 300)
    for x, c in ((300, ACC), (4.2, COB)): a.semilogy(1e6/F, alfa(F, x), color=c, lw=2.3, label=dec(x) + ' K')
    a.set_xlabel(T('1/alan (10$^{-6}$ cm/V)', '1/field (10$^{-6}$ cm/V)')); a.set_ylabel(T('$\\alpha$ (çift/cm)', '$\\alpha$ (pairs/cm)')); a.legend(frameon=False); fmt(a); out(fig, 'k3-25-bekleme')
    for F in (1.5e5, 3e5, 5e5): print(F, alfa(F, 300), alfa(F, 4.2), alfa(F, 4.2)/alfa(F, 300))
    print('engel biten alan V/cm', .045**2*np.pi*eS/q/100, '10K yıl', 10**ltau(10)/YIL, '1.1V*?', .045)
