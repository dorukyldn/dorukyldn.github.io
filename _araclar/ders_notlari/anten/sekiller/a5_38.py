"""A5-38 şekilleri: uçtan ve ortadan beslemede hüzme yönü; paralel beslemede hat kaybı yüzünden doyan kazanç."""
from ortak import *
from a5_37 import seri, huzme

if __name__ == '__main__':
    th = np.linspace(-40, 40, 8001); fig, ax = plt.subplots(1, 2, figsize=(10.4, 3.7)); X = np.linspace(.98, 1.02, 41); N = 7
    for bes, c, ad in ((3, COB, T('ortadan', 'centre feed')), (0, ACC, T('uçtan', 'end feed'))):
        t = []
        for x in X: p, V, z = seri(N, x, bes); t.append(th[huzme(p, V, x, th).argmax()])
        ax[0].plot((X - 1)*100, t, color=c, lw=2.4, label=ad); print(ad, np.round(t[::5], 2))
    ax[0].set_xlabel(T('frekans sapması (%)', 'frequency offset (%)')); ax[0].set_ylabel(T('hüzme yönü (°)', 'beam direction (°)')); ax[0].legend(frameon=False, fontsize=10)
    n = 2**np.arange(1, 8); d = .67; b = ax[1]
    for al, c in ((0, GR), (.1, COB), (.2, BK), (.4, ACC)):
        g = 10*np.log10(4*np.pi*(n*d)**2) - al*(n - 1)*d; b.plot(np.log2(n), g, 'o-', color=c, lw=2.1, ms=5, label=(f'{al}' if LANG == 'en' else f'{al}'.replace('.', ',')) + ' dB/λ₀'); print(al, dict(zip(n, g.round(1))), 'en iyi n', 8.686/al/d if al else None)
    b.set_xticks(np.log2(n), [f'{k}×{k}' for k in n], fontsize=9); b.set_ylabel(T('kazanç üst sınırı (dB)', 'upper bound on gain (dB)')); b.legend(frameon=False, fontsize=10); fmt(ax[0]); 
    for s in ('top', 'right'): b.spines[s].set_visible(False)
    fig.subplots_adjust(wspace=.25); out(fig, 'a5-38-besleme')
    z = 50.; fig, a = canvas(6.6, 3.3, 6.6, 3.3)
    for x in (.4,):
        for y in (.2, 2.): a.fill([x, x + 1.1, x + 1.1, x], [y, y, y + 1.1, y + 1.1], color=COB, alpha=.25, lw=0); a.plot([x, x + 1.1, x + 1.1, x, x], [y, y, y + 1.1, y + 1.1, y], color=COB, lw=1.8); a.plot([x + 1.1, x + 1.9], [y + .55]*2, color=BK, lw=4); a.plot([x + 1.9]*2, [y + .55, 1.65], color=BK, lw=1.6)
        txt(a, x + 1.5, 2.85, T('çeyrek\ndalga', 'quarter\nwave'), fs=10); txt(a, x + 2.35, 2.2, '100 Ω', fs=10.5)
    a.plot([2.3, 3.2], [1.65]*2, color=BK, lw=5); a.plot([3.2, 6.], [1.65]*2, color=BK, lw=1.6); a.plot([6., 6.9], [1.65]*2, color=BK, lw=5); dot(a, 4.6, 1.65, ACC); txt(a, 2.75, 1.3, '70,7 Ω' if LANG == 'tr' else '70.7 Ω', fs=10.5); txt(a, 4.6, 1.95, '50 Ω', ACC, fs=11.5); txt(a, 4., 1.35, '100 Ω', fs=10.5); out(fig, 'a5-38-ikiiki', False)
