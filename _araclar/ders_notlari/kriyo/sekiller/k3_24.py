"""K3-24 şekilleri: bant bükülmesiyle iyonlaşma, donmuş gövde ve tükenim bölgesi."""
from k3_23 import *


def fbuk(psi, NA, T, Ed=.045, g=4):
    """Bantlar psi (V) kadar bükülünce alıcının iyonlaşma olasılığı."""
    d = Ed - (k*T/q)*(np.log(nler(T)[1]/NA) - lnfr(NA, T)); return 1/(1 + g*np.exp(np.clip((d - psi)/(k*T/q), -600, 600)))


if __name__ == '__main__':
    fig, ax = plt.subplots(1, 2, figsize=(9.8, 4)); a = ax[0]; p = np.linspace(0, .15, 1500)
    for x, c in ((300, ACC), (77, MOR), (4.2, COB)): a.plot(p*1e3, 100*fbuk(p, 1e17, x), color=c, lw=2.3, label=dec(x) + ' K'); y = fbuk(p, 1e17, x); print(x, 'f0', y[0], 'psi(%50)', np.interp(.5, y, p) if y[0] < .5 else 0, 'psi(%99)', np.interp(.99, y, p))
    a.set_xlabel(T('yerel bant bükülmesi (mV)', 'local band bending (mV)')); a.set_ylabel(T('iyonlaşan alıcı (%)', 'ionised acceptors (%)')); a.legend(frameon=False, loc='lower right'); fmt(a); a = ax[1]; t = np.linspace(20, 300, 600)
    for N, c, l in ((1e15, GR, '10^{15}'), (1e16, MOR, '10^{16}'), (1e17, COB, '10^{17}'), (1e18, ACC, '10^{18}')): y = np.array([iyon(N, x) for x in t]); a.plot(t, 100*y, color=c, lw=2.1, label=f'${l}$'); print('T(%20)', N, np.interp(.2, y, t))
    a.axhline(20, color=BK, lw=1.1, ls='--'); a.text(230, 12, T('donma sınırı: %20', 'freeze-out line: 20%'), fontsize=10) ; a.set_xlabel(T('sıcaklık (K)', 'temperature (K)')); a.set_ylabel(T('gövdede iyonlaşan (%)', 'ionised in the body (%)')); a.legend(frameon=False, fontsize=9.5, title='$N_A$ (cm$^{-3}$)', title_fontsize=9.5, loc='upper left', bbox_to_anchor=(.74, .9)); a.set_xlim(0, 410); fmt(a); out(fig, 'k3-24-iyon')
    fig, a = canvas(8.8, 4.1, 100, 47); x = np.linspace(20, 92, 300); W = 30; b = np.where(x < 20 + W, 15*(1 - (x - 20)/W)**2, 0); a.add_patch(plt.Rectangle((4, 2), 6, 43, fc=GR, alpha=.25, lw=0)); a.add_patch(plt.Rectangle((10, 2), 10, 43, fc=COB, alpha=.12, lw=0)); a.axvspan(20, 20 + W, color=ACC, alpha=.09, lw=0); txt(a, 7, 42.5, T('kapı', 'gate'), fs=10); txt(a, 15, 42.5, T('oksit', 'oxide'), fs=10); txt(a, 35, 42.5, T('tükenim: hepsi iyonlaşmış', 'depletion: all ionised'), fs=10); txt(a, 72, 42.5, T('gövde: donmuş, nötr', 'body: frozen, neutral'), fs=10)
    a.plot(x, 37 - b, color=ACC, lw=2.2); a.plot(x, 19 - b, color=COB, lw=2.2); a.plot(x, 21.4 - b, color=MOR, lw=1, ls=':'); a.plot([20, 92], [20.2, 20.2], color=BK, lw=1.3, ls='--'); txt(a, 96, 37, '$E_C$', fs=11); txt(a, 96, 17.6, '$E_V$', fs=11); txt(a, 96, 20.4, '$E_F^*$', fs=11); txt(a, 96, 23.8, '$E_A$', fs=11, c=MOR)
    for u in np.arange(23, 92, 5.3): v = 21.4 - np.interp(u, x, b); s = u < 20 + W*.75; a.plot(u, v, 'o', ms=6.5, mfc=MOR if s else 'none', mec=MOR)
    out(fig, 'k3-24-bant')
