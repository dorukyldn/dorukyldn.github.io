"""K5-43 şekilleri: örnekleme ve nicemleme; kT/C sınırı ile dönüştürücü gücü."""
from k4_42 import *


if __name__ == '__main__':
    fig, ax = plt.subplots(1, 3, figsize=(10.4, 3.5)); t = np.linspace(0, 1, 800); s = lambda x: .5 + .42*np.sin(2*np.pi*x - .6) + .05*np.sin(6*np.pi*x); n = np.arange(12)/12; h = s(n[np.minimum((t*12).astype(int), 11)]); qz = lambda v: (np.floor(np.clip(v, 0, .999)*8) + .5)/8
    for a in ax: a.plot(t, s(t), color=GR, lw=1.3, ls='--'); a.set_xticks([]); a.set_xlabel(T('zaman', 'time')); a.set_ylim(0, 1)
    ax[0].vlines(n, 0, s(n), color=COB, lw=1.6); ax[0].plot(n, s(n), 'o', color=COB, ms=5); ax[1].plot(t, h, color=COB, lw=2.2); ax[2].plot(t, qz(h), color=ACC, lw=2.2)
    for v in range(1, 8): ax[2].axhline(v/8, color=GR, lw=.5, ls=':')
    ax[0].set_title(T('örnekle', 'sample'), fontsize=11.5); ax[1].set_title(T('tut', 'hold'), fontsize=11.5); ax[2].set_title(T('nicemle (3 bit)', 'quantise (3 bits)'), fontsize=11.5)
    for a in ax: fmt(a)
    for a in ax: a.set_xticks([])
    ax[2].set_yticks([1/16, .5, 15/16]); ax[2].set_yticklabels(['000', '', '111']); ax[2].tick_params(labelleft=True); [q.set_ylim(0, 1) for q in ax]; ax[1].set_yticklabels([]); ax[0].set_ylabel(T('gerilim (V)', 'voltage (V)')); fig.tight_layout(); out(fig, 'k5-43-ornek')
    b = np.arange(4, 15); fig, a = plt.subplots(figsize=(7.6, 4)); vfs = 1.
    for x, c in ((300, ACC), (4.2, COB)): C = 12*k*x*4.**b/vfs**2; a.semilogy(b, C*1e15, 'o-', color=c, lw=2.2, ms=4.5, label=dec(x) + ' K'); print(x, {int(i): float('%.3g' % (j*1e15)) for i, j in zip(b, C)})
    a.axhspan(1e-3, 5, color=GR, alpha=.18, lw=0); a.text(4.2, 1.2, T('eşleştirme sınırı', 'matching limit'), fontsize=10); fmt(a); a.set_ylim(1e-2, 1e5); a.set_yticks([.01, 1, 100, 1e4]); a.set_yticklabels([dec(.01), '1', '100', '10⁴']); a.set_xlabel(T('çözünürlük (bit)', 'resolution (bits)')); a.set_ylabel(T('en küçük örnekleme kapasitesi (fF)', 'smallest sampling capacitance (fF)')); a.legend(frameon=False); out(fig, 'k5-43-ktc'); print('ENOB', (64.3 - 1.76)/6.02, 'P 8bit 1GS 50fJ', 50e-15*256*1e9)
