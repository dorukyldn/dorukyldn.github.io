"""A8-52 şekilleri: 54–216 MHz log-periyodik dizinin yönlülüğü (ek elemansız ve ekli) ve eleman akımları (moment yöntemi + çapraz besleme hattı 100 Ω)."""
from ortak import *
from yagi import *

if __name__ == '__main__':
    fig, ax = plt.subplots(1, 2, figsize=(10.4, 3.8)); a, b = ax; f = np.geomspace(50e6, 230e6, 41); d9, d12 = logper(.822, .149, 54e6, 216e6), logper(.822, .149, 54e6, 216e6, 1, 2)
    for q, c, l in ((d9, GR, T('9 eleman', '9 elements')), (d12, COB, T('1 yansıtıcı + 2 yönlendirici ekli', '1 reflector + 2 directors added'))): D = [10*np.log10(max(lpda(*q, g, n=14)[1], .05)) for g in f]; a.plot(f/1e6, D, color=c, lw=2.3, label=l); print(np.round(D, 1))
    a.axvspan(54, 216, color=GR, alpha=.12, lw=0); a.set_ylim(0, 11); a.set_xlabel(T('frekans (MHz)', 'frequency (MHz)')); a.set_ylabel(T('yönlülük (dB)', 'directivity (dB)')); a.legend(frameon=False, fontsize=10, loc='lower right')
    for g, c in ((60e6, ACC), (110e6, COB), (200e6, BK)): I = abs(lpda(*d9, g)[3]); b.plot(range(1, 10), I/I.max(), 'o-', color=c, lw=2, label=f'{g/1e6:.0f} MHz')
    b.set_ylim(0, 1.3); b.set_xlabel(T('eleman (1 = en uzun)', 'element (1 = longest)')); b.set_ylabel(T('orta nokta akımı (en büyüğe göre)', 'centre current (relative to maximum)')); b.legend(frameon=False, fontsize=10, ncol=3, loc='upper center', columnspacing=1.2, handlelength=1.4); fmt(*ax); fig.subplots_adjust(wspace=.25); out(fig, 'a8-52-lpda')
