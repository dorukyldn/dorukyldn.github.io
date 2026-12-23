"""K5-44 şekilleri: okuma zincirinin gürültü sıcaklığı ve tek atımlık okuma süresi."""
from k5_43 import *


def zincir(kat):
    """kat: (ad, kazanç dB, Te K). Girişe indirgenmiş katkılar."""
    G, r = 1., []
    for a, g, t in kat: r.append(t/G); G *= 10**(g/10)
    return np.array(r)


if __name__ == '__main__':
    kay = lambda L, Tf: (10**(L/10) - 1)*Tf
    Z = {T('4 K’de iyi LNA', 'good LNA at 4 K'): [('k', -3, kay(3, .02)), ('l', 35, 4.), ('c', -10, kay(10, 150)), ('o', 30, 100.)], T('4 K’de CMOS LNA', 'CMOS LNA at 4 K'): [('k', -3, kay(3, .02)), ('l', 25, 12.), ('c', -10, kay(10, 150)), ('o', 30, 100.)], T('LNA oda sıcaklığında', 'LNA at room temperature'): [('k', -3, kay(3, .02)), ('c', -10, kay(10, 150)), ('o', 30, 60.)]}
    for n, z in Z.items(): r = zincir(z); print(n, r, r.sum())
    fig, a = plt.subplots(figsize=(8, 4.2)); tau = np.geomspace(1e-8, 1e-3, 300); hf = 6.626e-34*6e9; P = 10*hf*2*np.pi*1e6/2; print('P W', P, 'dBm', 10*np.log10(P/1e-3), 'kuantum sınırı K', hf/k, hf/2/k)
    for t, c, l in ((.6, GR, T('kuantum sınırına yakın', 'near quantum limit')), (9.5, COB, T('4 K’de LNA', 'LNA at 4 K')), (38.8, MOR, T('4 K’de CMOS LNA', 'CMOS LNA at 4 K')), (3890, ACC, T('LNA oda sıcaklığında', 'LNA at room temperature'))): y = P*tau/(k*t); a.loglog(tau, y, color=c, lw=2.3, label=l); print(l, 'SNR=10 süresi µs', 10*k*t/P*1e6)
    a.axhline(10, color=BK, lw=1, ls=':'); fmt(a); a.set_ylim(1e-3, 1e4); a.set_xticks([1e-8, 1e-6, 1e-4]); a.set_xticklabels(['10 ns', '1 µs', '100 µs']); a.set_yticks([1e-2, 1, 1e2, 1e4]); a.set_yticklabels([dec(.01), '1', '100', '10⁴']); a.set_xlabel(T('okuma süresi', 'readout time')); a.set_ylabel(T('sinyal/gürültü oranı', 'signal-to-noise ratio')); a.legend(frameon=False, fontsize=10); out(fig, 'k5-44-sure')
    fig, a = canvas(10, 2.7, 118, 32)
    for x, w, s, c in ((2, 14, T('kübit\nrezonatör', 'qubit\nresonator'), ACC), (25, 14, T('izolatörler\n0,02 K', 'isolators\n0.02 K'), BK), (48, 14, T('LNA\n4 K', 'LNA\n4 K'), COB), (71, 14, T('kablo\n4–300 K', 'cable\n4–300 K'), BK), (94, 20, T('karıştırıcı, ADC\n300 K', 'mixer, ADC\n300 K'), BK)):
        a.add_patch(plt.Rectangle((x, 10), w, 13, fc='none', ec=c, lw=1.7)); txt(a, x + w/2, 16.5, s, c, 10.5)
    for u, v in ((16, 25), (39, 48), (62, 71), (85, 94)): arr(a, (u, 16.5), (v, 16.5))
    for x, s in ((32, '−3 dB'), (55, '+35 dB'), (78, '−10 dB')): txt(a, x, 5.5, s, GR, 10)
    out(fig, 'k5-44-zincir')
    for n, x in ((.05, 0), (.06, 0), (.5, 0), (1, 0), (3, 0), (20, 0)): print('NF', n, 'Te', 290*(10**(n/10) - 1))
    for x in (300, 77, 4.2): print(x, 'nV/rtHz', np.sqrt(4*k*x*50)*1e9, '500 kHz nV', np.sqrt(4*k*x*50*5e5)*1e9)
