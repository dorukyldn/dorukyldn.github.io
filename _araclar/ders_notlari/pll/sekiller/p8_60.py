"""P8-60 şekilleri: gecikme hattı TDC, nicemleme eğrisi ve hücre uyumsuzluğunun birikmesi."""
from ortak import *
if __name__ == '__main__':
    fig, a = canvas(9.2, 4.3, 112, 52); L = lambda *p, c=BK, ok=False: arr(a, *p, c=c, ok=ok); xs = [22, 42, 62, 90]; L((4, 42), (12, 42)); txt(a, 5, 45, 'V', COB)
    for i, x in enumerate(xs):
        a.add_patch(plt.Polygon([(x - 9, 46), (x - 9, 38), (x - 1, 42)], fill=False, ec=COB, lw=1.7)); L((x - 1, 42), (x + 5, 42) if i != 2 else (x + 7, 42)); dot(a, x + 3, 42); L((x + 3, 42), (x + 3, 28), ok=True); box(a, x + 3, 23.5, 9, 9, 'D  Q'); L((x + 3, 19), (x + 3, 11.5), ok=True); L((x, 15), (x, 15)); txt(a, x - 5.6, 49, r'$\tau$', COB)
        a.plot([x - 5, x - 5], [23.5, 33], color=ACC, lw=1.5); a.plot([x - 5, x - 1.5], [23.5, 23.5], color=ACC, lw=1.5)
        if i: L((xs[i - 1] + 5, 42), (x - 9, 42)) if i != 3 else L((x - 14, 42), (x - 9, 42))
    txt(a, 73, 42, '…', fs=16); txt(a, 78, 23.5, '…', fs=16); L((4, 33), (85, 33), c=ACC); txt(a, 5, 36, 'R', ACC); box(a, 56, 8, 84, 7, T('birleri say: $D_{TDC}$', 'count the ones: $D_{TDC}$')); L((98, 8), (107, 8), ok=True); out(fig, 'p8-60-tdc', False)
    fig, ax = plt.subplots(1, 2, figsize=(9.2, 3.8)); x = np.linspace(-4.5, 4.5, 1801); q = np.round(x); ax[0].plot(x, x, color=GR, lw=1.2, ls='--'); ax[0].plot(x, q, color=COB, lw=2, label='$D_{TDC}$'); ax[0].plot(x, q - x, color=ACC, lw=1.6, label=T('niceleme hatası', 'quantisation error')); ax[0].set_xlabel(T(r'$\Delta t/\tau$', r'$\Delta t/\tau$')); ax[0].set_ylabel('LSB'); ax[0].legend(frameon=False, fontsize=9.5)
    r = np.random.default_rng(3); M = 256; k = np.arange(M + 1); h = np.cumsum(np.c_[np.zeros(4000), .05*r.standard_normal((4000, M))], 1); inl = h - h[:, -1:]*k/M; s = inl.std(0)
    for j in range(6): ax[1].plot(k, inl[j], color=GR, lw=.9)
    ax[1].plot(k, s, color=ACC, lw=2.2, label=T('standart sapma', 'standard deviation')); ax[1].plot(k, -s, color=ACC, lw=2.2); ax[1].set_xlabel(T('hücre', 'cell')); ax[1].set_ylabel(T('uçları ayarlanmış hatta hata (LSB)', 'error of the end-tuned line (LSB)')); ax[1].legend(frameon=False, fontsize=9.5); fmt(*ax); out(fig, 'p8-60-egri')
    print('orta sapma', s.max(), 'formül', .05*M**.5/2, 'M=2500', .05*50/2, 'en kötü ortanca', np.median(abs(inl).max(1)), 'hücre 40MHz 20ps', 25e-9/20e-12, np.log2(50e-9/20e-12), 'KTDC', 2**10/4/np.pi, 25e-9/2/np.pi/20e-12)
