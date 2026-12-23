from k7_67 import *

if __name__ == '__main__':
    fig, ax = plt.subplots(1, 2, figsize=(9.4, 4), sharey=True)
    for a, t in zip(ax, (300, 77)):
        for Eb, c in ((.35, COB), (.2, MOR), (.05, ACC)): E, j, _ = tayf(6, Eb, t); a.plot(E, j/j.max(), color=c, lw=2.3, label=f'{dec(Eb)} eV'); a.plot(Eb, .03, 'v', color=c, ms=7); print(t, Eb, 'tepe', E[np.argmax(j)], 'ustten pay', np.sum(j[E > Eb])/np.sum(j))
        fmt(a); a.set_xlim(-.12, .5); a.set_ylim(0, 1.12); a.set_title(f'{t} K', fontsize=12); a.set_xlabel(T('elektron enerjisi (eV)', 'electron energy (eV)'))
    ax[0].set_ylabel(T('akım tayfı (tepeye oran)', 'current spectrum (relative to peak)')); ax[1].legend(frameon=False, fontsize=10, title=T('engel tepesi', 'barrier top')); fig.tight_layout(); out(fig, 'k7-68-tayf')
    t = np.linspace(5, 300, 60); fig, a = plt.subplots(figsize=(8, 4))
    for L, c in ((4, ACC), (6, MOR), (9, COB), (14, BK)): a.plot(t, [ssf(L, .3, x) for x in t], color=c, lw=2.4, label=f'{L} nm'); print(L, [(x, round(float(ssf(L, .3, x)), 1)) for x in (300, 77, 5)])
    a.plot(t, np.log(10)*kb*t/q0*1e3, color=GR, lw=1.4, ls='--', label=T('ısıl sınır', 'thermal limit')); fmt(a); a.set_ylim(0, None); a.set_xlabel(T('sıcaklık (K)', 'temperature (K)')); a.set_ylabel(T('eşik altı eğim (mV/ondalık)', 'subthreshold slope (mV/decade)')); a.legend(frameon=False, fontsize=10, ncol=2, loc='lower right'); out(fig, 'k7-68-egim')
