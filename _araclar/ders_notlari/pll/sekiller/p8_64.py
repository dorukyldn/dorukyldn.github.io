"""P8-64 şekilleri: PDAC'in akımı ve gürültü biçimlendirme."""
from ortak import *
from p6_36 import pmos
from p4_24 import gnd, cap
from p8_hesap import *
if __name__ == '__main__':
    fig, a = canvas(9.2, 4.4, 112, 54); L = lambda *p, c=BK, ok=False: arr(a, *p, c=c, ok=ok); L((12, 50), (62, 50)); txt(a, 68, 50, '$V_{DD}$')
    for x, g in ((20, r'$\overline{UP}$'), (40, 'DN')): L((x, 50), (x, 48)); pmos(a, x, 44, c=BK); txt(a, x - 5.8, 44, '$V_{bp}$', ha='right'); L((x, 40), (x, 38)); pmos(a, x, 34, c=ACC); txt(a, x - 5.8, 34, g, ACC, ha='right'); L((x, 30), (x, 25)); dot(a, x, 25); txt(a, x + 3.2, 39, '$I_{BW}$', ha='left', fs=9.5)
    L((58, 50), (58, 45)); a.add_patch(plt.Circle((58, 41.5), 3.5, fc='none', ec=COB, lw=1.6)); L((58, 44), (58, 39), c=COB, ok=True); L((58, 38), (58, 25)); dot(a, 58, 25); txt(a, 63, 41.5, 'IDAC', COB, ha='left'); L((20, 25), (90, 25)); box(a, 58, 12, 34, 9, T('halka osilatör', 'ring oscillator')); L((58, 25), (58, 16.5), ok=True); L((58, 7.5), (58, 5)); gnd(a, 58, 5); dot(a, 90, 25); L((90, 25), (90, 19)); a.plot([86, 94], [19, 19], color=BK, lw=1.8); a.plot([86, 94], [17, 17], color=BK, lw=1.8); L((90, 17), (90, 9)); gnd(a, 90, 9); txt(a, 96, 18, '$C_P$', ha='left'); txt(a, 100, 25, '$V_{DD,osc}$', fs=10); out(fig, 'p8-64-pdac', False)
    t = np.linspace(0, 6, 3001); up = ((t > .8) & (t < 1.5)) | ((t > 3.4) & (t < 3.6)); dn = ((t > 1.3) & (t < 1.5)) | ((t > 2.9) & (t < 3.6)); up |= (t > 5) & (t < 5.2); dn |= (t > 5) & (t < 5.2); I = (up*1.) + (1 - dn); fig, ax = plt.subplots(1, 2, figsize=(9.6, 3.8))
    for y, k, n, c in ((up*.7, 3.6, 'UP', BK), (dn*.7, 2.6, 'DN', BK), (I*.9, 0, '$I_P$', ACC)): ax[0].plot(t, y + k, color=c, lw=1.8); ax[0].text(-.15, k + .2, n, ha='right', color=c, fontsize=11)
    for v, n in ((0, '0'), (.9, '$I_{BW}$'), (1.8, '$2I_{BW}$')): ax[0].plot([0, 6], [v, v], color=GR, lw=.6, ls=':'); ax[0].text(6.1, v, n, va='center', fontsize=9.5, color=GR)
    ax[0].axis('off'); ax[0].set_xlim(-.8, 7.1); f = np.logspace(5, np.log10(FO/4), 500)
    for fs, o, c, n in ((FR, 0, GR, T('düz atma, 40 MHz', 'plain truncation, 40 MHz')), (FO/2, 1, COB, T('1. derece ΔΣ, 640 MHz', '1st-order ΔΣ, 640 MHz')), (FO/2, 2, ACC, T('2. derece ΔΣ, 640 MHz', '2nd-order ΔΣ, 640 MHz'))): g = f[f < fs/2]; ax[1].semilogx(g, 10*np.log10(16e6**2/12/fs*(2*np.sin(np.pi*g/fs))**(2*o)), color=c, lw=2.2, label=n)
    ax[1].axhline(10*np.log10(5e5**2/12/FR), color=BK, lw=1.2, ls='--', label=T('10 bit DAC, 40 MHz', '10-bit DAC, 40 MHz')); ax[1].set_ylim(-20, 75); ax[1].set_xlabel(T('frekans (Hz)', 'frequency (Hz)')); ax[1].set_ylabel(T('frekans gürültüsü (dB Hz²/Hz)', 'frequency noise (dB Hz²/Hz)')); ax[1].legend(frameon=False, fontsize=8.5, loc='lower right'); ax[1].xaxis.set_minor_formatter(plt.NullFormatter()); fmt(ax[1]); out(fig, 'p8-64-gurultu')
