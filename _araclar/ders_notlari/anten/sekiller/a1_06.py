"""A1-06 şekilleri: foton enerjisi ölçeği, SAR'ın dokuda yaptığı ısınma (kan akışıyla ve kan akışı olmadan)."""
from ortak import *

H, QE, KB = 6.626e-34, 1.602e-19, 1.381e-23


def isinma(sar, t, w, c=3600., cb=3600.):
    """Tek noktalı ısı dengesi: w kg/s/kg kan akışı. t saniye."""
    return sar*t/c if w == 0 else sar/(w*cb)*(1 - np.exp(-w*cb*t/c))


if __name__ == '__main__':
    fig, ax = plt.subplots(1, 2, figsize=(10, 3.9), gridspec_kw={'width_ratios': [1.25, 1]})
    P = [(.9e9, T('0,9 GHz', '0.9 GHz')), (2.45e9, T('2,45 GHz', '2.45 GHz')), (30e9, '30 GHz'), (5.45e14, T('görünür ışık', 'visible light')), (3e18, T('X ışını', 'X-ray'))]; a = ax[0]
    for k, (f, n) in enumerate(P): E = H*f/QE; c = ACC if E > 10 else COB; a.plot([-7, np.log10(E)], [-k, -k], color=c, lw=1, alpha=.45); a.plot(np.log10(E), -k, 'o', color=c, ms=9); print(n, E, 'eV'); a.text(np.log10(E), -k + .2, n, fontsize=9.5, va='bottom', ha='right' if 1 < E < 10 else 'center')
    for E, n, c in ((KB*310/QE, T('ısıl enerji (37 °C)', 'thermal energy (37 °C)'), GR), (10, T('iyonlaşma ~10 eV', 'ionisation ~10 eV'), BK)): a.axvline(np.log10(E), color=c, ls='--', lw=1.4); a.text(np.log10(E) + (.12 if E > 1 else -.12), .85, n, fontsize=9, color=c, ha='left' if E > 1 else 'right'); print(n, E)
    a.set_ylim(-4.6, 1.2); a.set_xlim(-7, 6.6); a.set_yticks([]); a.set_xticks(range(-6, 7, 2)); a.set_xticklabels([rf'$10^{{{k}}}$' for k in range(-6, 7, 2)]); a.set_xlabel(T('foton enerjisi (eV)', 'photon energy (eV)'))
    t = np.linspace(0, 1800, 200)
    for w, c, n in ((0, ACC, T('kan akışı yok', 'no blood flow')), (50/60/100, COB, T('beyindeki kan akışıyla', 'with brain blood flow'))): ax[1].plot(t/60, isinma(2, t, w), color=c, lw=2.3); ax[1].text(17, isinma(2, 1020, w) + .06, n, color=c, fontsize=10, ha='right' if w == 0 else 'center'); print(n, '20 dk', isinma(2, 1200, w), '6 dk', isinma(2, 360, w))
    ax[1].set_ylim(0, 1.1); ax[1].set_xlabel(T('süre (dakika)', 'time (minutes)')); ax[1].set_ylabel(T('sıcaklık artışı (°C)', 'temperature rise (°C)')); ax[1].set_title(T('SAR = 2 W/kg', 'SAR = 2 W/kg'), fontsize=10.5); fmt(ax[1]); out(fig, 'a1-06-enerji')
    print('fırın 500 W 250 g', 500/.25, 'W/kg, 80 derece süre', .25*4186*80/500, 'kaynar', 'GSM ort', 1/8, 2/8, '10 mW', 'alan V/m SAR2', (2*1040/.94)**.5)
