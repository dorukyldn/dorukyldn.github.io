"""P7-58 şekilleri: bölme oranı değişince döngü kazancı ve titreme; üç telafi yolu. Model p5_33.PLL, N 32'de tasarlanır (1 MHz, 60 derece); VCO gürültüsü f0^2 ile ölçeklenir."""
from ortak import *
import p5_33 as g
from p4_28 import pmf, Lg
from p5_33 import PLL, FR
KV = g.KV; NM = 32; tas = None


def kur(N, yol, fu=1e6):
    """yol: sabit | icp | r | k. Döner PLL nesnesi (N modül değişkeni sigma/ntf içinde kullanılır)."""
    g.N, g.FO, g.KV = NM, NM*FR, KV; p = PLL(fu=fu, Lv=-118); x = N/NM
    if yol == 'icp': p.I *= x
    if yol == 'r': p.R *= x; p.C1 /= x; p.C2 /= x
    g.KV = KV*(x if yol == 'k' else 1); g.N, g.FO = N, N*FR; p.Lv += 20*np.log10(x); return p


def olc(N, yol): p = kur(N, yol); f, pm = pmf((p.R, p.C1, p.C2, p.I, g.KV, N)); s = p.sigma(); return f, pm, s


if __name__ == '__main__':
    fig, ax = plt.subplots(1, 2, figsize=(9.4, 3.8)); f = np.logspace(4.3, 7.5, 400)
    for N, yol, c, ls, n in ((32, 'sabit', BK, '-', 'N = 32'), (16, 'sabit', ACC, '-', 'N = 16'), (16, 'icp', COB, '--', T('N = 16, telafili', 'N = 16, compensated'))): p = kur(N, yol); ax[0].semilogx(f, 20*np.log10(abs(Lg(f, p.R, p.C1, p.C2, p.I, g.KV, N))), color=c, ls=ls, lw=2.2, label=n)
    ax[0].axhline(0, color=GR, lw=.8); ax[0].set_xlabel(T('frekans (Hz)', 'frequency (Hz)')); ax[0].set_ylabel(T('döngü kazancı (dB)', 'loop gain (dB)')); ax[0].legend(frameon=False, fontsize=9.5); NN = np.arange(16, 33, 2)
    for yol, c, n in (('sabit', GR, T('telafi yok', 'no compensation')), ('icp', ACC, r'$I_{CP}\propto N$'), ('k', '#2a9d5c', r'$K_{VCO}\propto N$'), ('r', COB, r'$R\propto N$, $C\propto1/N$')): ax[1].plot(NN*FR/1e6, [olc(N, yol)[2]['top']*1e15 for N in NN], color=c, lw=2.2, label=n)
    ax[1].set_xlabel(T('çıkış frekansı (MHz)', 'output frequency (MHz)')); ax[1].set_ylabel(T('titreme (fs)', 'jitter (fs)')); ax[1].legend(frameon=False, fontsize=9.5); fmt(*ax); out(fig, 'p7-58-aralik')
    for N in (32, 16):
        for yol in ('sabit', 'icp', 'k', 'r'): f0, pm, s = olc(N, yol); p = kur(N, yol); print(N, yol, 'fu MHz', round(f0/1e6, 3), 'PM', round(pm, 1), {k: round(v*1e15) for k, v in s.items()}, 'I', round(p.I*1e6, 1), 'R', p.R, 'C1 pF', round(p.C1*1e12), 'C2', round(p.C2*1e12, 1))
    from p6_39 import halka, frek
