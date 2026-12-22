"""P8-59 şekilleri: yük pompalı ve sayısal PLL blokları; süzgeç eşdeğerliği."""
from ortak import *
R, C1, ICP, Ts = 2e3, 297e-12, 108e-6, 25e-9


def zincir(a, y, bl, c0, bas):
    L = lambda *p, c=BK, ok=True: arr(a, *p, c=c, ok=ok); txt(a, 2, y + 13, bas, ha='left', fs=11.5); arr(a, (2, y), (9, y)); txt(a, 3.5, y + 2.6, '$f_R$', ha='center'); xs = np.linspace(17, 95, len(bl)); w = 14
    for i, (x, (t, c)) in enumerate(zip(xs, bl)): box(a, x, y, w, 9, t, c, 10); L((x + w/2, y), (xs[i + 1] - w/2 if i < len(bl) - 1 else 112, y))
    box(a, 56, y - 11, 14, 6, '÷N'); dot(a, 107, y); L((107, y), (107, y - 11), (63, y - 11)); L((49, y - 11), (17, y - 11), (17, y - 4.5)); txt(a, 110, y + 3, '$f_{%s}$' % T('çıkış', 'out'))


if __name__ == '__main__':
    fig, a = canvas(9.2, 5, 114, 63)
    zincir(a, 43, [('PFD', BK), (T('yük\npompası', 'charge\npump'), ACC), (T('R, $C_1$, $C_2$', 'R, $C_1$, $C_2$'), ACC), ('VCO', BK)], ACC, T('Yük pompalı PLL', 'Charge-pump PLL'))
    zincir(a, 15, [('TDC', COB), (T('sayısal\nsüzgeç', 'digital\nfilter'), COB), ('DAC', COB), ('VCO', BK)], COB, T('Sayısal PLL', 'Digital PLL')); out(fig, 'p8-59-blok', False)
    KP = ICP*R; KI = ICP*Ts/C1; e = .01; n = np.arange(6)                                     # her çevrimde T'nin %1'i kadar faz hatası
    print('KP', KP, 'V, KI', KI, 'V, oran', KP/KI, 'alan um2', 320e-12/2e-15, 'kenar', (320e-12/2e-15)**.5)
    fig, ax = plt.subplots(1, 2, figsize=(9.2, 3.6)); t = np.linspace(0, 6, 60001); k = np.minimum(t.astype(int), 5); u = t - k < e; vc = KI*(k*e + np.minimum(t - k, e))
    ax[0].plot(t, (vc + KP*u)*1e3, color=ACC, lw=1.6); ax[0].set_title(T('analog: R ve $C_1$ üzerindeki gerilim', 'analog: voltage across R and $C_1$'), fontsize=10.5); ax[1].plot(t, (KP*e + KI*e*(k + 1))*1e3, color=COB, lw=2, label=T('süzgeç çıkışı', 'filter output')); ax[1].plot(t, KI*e*(k + 1)*1e3, color=COB, lw=1.3, ls='--', label=T('yalnız toplayıcı', 'accumulator only')); ax[1].set_ylim(0, 3.4); ax[1].legend(frameon=False, fontsize=9.5); ax[1].set_title(T('sayısal: aynı ortalama, vuruş yok', 'digital: the same average, no pulses'), fontsize=10.5)
    for q in ax: q.set_xlabel(T('referans çevrimi', 'reference cycle')); q.set_ylabel(T('denetim (mV)', 'control (mV)'))
    fmt(*ax); out(fig, 'p8-59-cevap'); print('oransal ortalama mV', KP*e*1e3, (KP*u).mean()*1e3)
