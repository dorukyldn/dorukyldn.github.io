"""A3-17 şekilleri: beş elemanlı dizide genlik dağılımı; kaide yüksekliğinin yan hüzme ve yönlülüğe etkisi; ızgara hüzmesi."""
from math import comb
from ortak import *
from dizi import dog, olc

if __name__ == '__main__':
    fig, ax = plt.subplots(1, 2, figsize=(10, 3.8)); a, b = ax; K = {}
    for w, c, n in (([1]*5, GR, '1 1 1 1 1'), ([1, 1.6, 1.9, 1.6, 1], COB, '1 1,6 1,9 1,6 1'), ([1, 4, 6, 4, 1], ACC, '1 4 6 4 1')): P, D = dog(w, .5); print(n, olc(P, D)); a.plot(P - 90, np.maximum(10*np.log10(D/D.max() + 1e-9), -45), color=c, lw=2, label=n if LANG == 'tr' else n.replace(',', '.'))
    a.set_ylim(-40, 1); a.set_xlim(-90, 90); a.set_xticks(range(-90, 91, 30)); a.set_xlabel(T('dikten açı (°)', 'angle from broadside (°)')); a.set_ylabel('dB'); a.legend(frameon=False, fontsize=9, loc='upper left', bbox_to_anchor=(-.02, 1.2), ncol=3)
    n = np.arange(-8, 9); k = np.linspace(0, 1, 41); c = np.cos(np.pi*n/2/8); D0 = olc(*dog(np.ones(17), .5))[1]; Q = [olc(*dog(q + (1 - q)*c, .5)) for q in k]; b.plot(k, [q[3] for q in Q], color=COB, lw=2.3); b.set_ylabel(T('en yüksek yan hüzme (dB)', 'highest sidelobe (dB)'), color=COB); e = b.twinx(); e.plot(k, [10*np.log10(q[1]/D0) for q in Q], color=ACC, lw=2.3); e.set_ylabel(T('yönlülük kaybı (dB)', 'directivity loss (dB)'), color=ACC); b.set_xlabel(T('kaide (uç genliği / orta genlik)', 'pedestal (edge / centre amplitude)'))
    for i in (0, 4, 8, 12, 16, 20, 40): print('kaide', k[i], Q[i], 10*np.log10(Q[i][1]/D0))
    fmt(a, b, e); e.spines['right'].set_visible(True); fig.subplots_adjust(wspace=.25); out(fig, 'a3-17-dagilim')
    fig, ax = plt.subplots(1, 3, figsize=(10.4, 3.1), sharey=True)
    for a, (d, s) in zip(ax, ((.5, 90), (.67, 60), (.9, 60))): P, D = dog(np.ones(10), d, -2*np.pi*d*np.cos(np.radians(s))); print(d, s, olc(P, D)); a.plot(P, np.maximum(10*np.log10(D/D.max() + 1e-9), -40), color=COB, lw=1.9); a.set_ylim(-35, 1); a.set_xticks(range(0, 181, 45)); a.axvline(s, color=ACC, lw=1.1, ls='--'); a.set_title((f'd = {d:g}λ,  φ₀ = {s}°'.replace('.', ',') if LANG == 'tr' else f'd = {d:g}λ,  φ₀ = {s}°'), fontsize=11); a.set_xlabel(T('eksenden φ (°)', 'φ from axis (°)'))
    ax[0].set_ylabel('dB'); fmt(*ax); out(fig, 'a3-17-izgara')
    for w in ([1]*5, [1, 0, 1, 1, 1], [1, 1, 0, 1, 1], [1, 1, 1, 1, 0]): print('eksik', w, olc(*dog(w, .5)))
    for N in (10, 20): print('17 el binom', olc(*dog([float(comb(N, i)) for i in range(N + 1)], .5))[1:], 'eşit', olc(*dog(np.ones(N + 1), .5))[1:])
