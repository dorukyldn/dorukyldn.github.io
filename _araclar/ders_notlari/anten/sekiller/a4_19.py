"""A4-19 şekilleri: yamanın kesiti ve besleme türleri; ortak beslemeli dizide hat kaybının kazancı sınırlaması."""
from ortak import *

if __name__ == '__main__':
    fig, a = canvas(10.4, 3.7, 130, 46); L = '#d9dde5'
    for x, n in ((14, T('koaksiyel', 'coaxial')), (47, T('gömülü mikroşerit', 'inset microstrip')), (80, T('yakınlık kuplajı', 'proximity coupled')), (113, T('açıklık kuplajı', 'aperture coupled'))): txt(a, x + 2, 43, n, fs=11.5)
    def tab(x, y, h, c=L): a.fill([x, x + 28, x + 28, x], [y, y, y + h, y + h], color=c)
    tab(2, 14, 8); a.plot([2, 30], [14, 14], color=BK, lw=3); a.plot([8, 24], [22, 22], color=COB, lw=4); a.plot([12, 12], [6, 22], color=ACC, lw=2.6); a.plot([10.4, 10.4], [6, 13.5], color=GR, lw=2); a.plot([13.6, 13.6], [6, 13.5], color=GR, lw=2)
    for s, x in ((-1, 8), (1, 24)): q = np.linspace(0, np.pi, 30); a.plot(x + s*2.2*np.sin(q), 18 + 4*np.cos(q), color=ACC, lw=1.4, ls='--')
    a.fill([37, 59, 59, 37], [18, 18, 36, 36], color=COB); a.fill([46, 50, 50, 46], [18, 18, 24, 24], color='#fefefe'); a.fill([47.2, 48.8, 48.8, 47.2], [6, 6, 24, 24], color=ACC); txt(a, 48, 3, T('üstten', 'top view'), GR, 9.5)
    tab(68, 14, 4, '#b9c0cd'); tab(68, 18, 8); a.plot([68, 96], [14, 14], color=BK, lw=3); a.plot([68, 83], [18, 18], color=ACC, lw=3); a.plot([74, 90], [26, 26], color=COB, lw=4)
    tab(101, 12, 4, '#b9c0cd'); tab(101, 16, 8); a.plot([101, 113], [16, 16], color=BK, lw=3); a.plot([117, 129], [16, 16], color=BK, lw=3); a.plot([101, 120], [12, 12], color=ACC, lw=3); a.plot([107, 123], [24, 24], color=COB, lw=4)
    for x in (16, 82, 115): txt(a, x, 3 if x != 16 else 3, T('kesit', 'cross-section'), GR, 9.5)
    out(fig, 'a4-19-besleme', False)
    fig, b = plt.subplots(figsize=(8, 3.8)); n = np.logspace(0, 4, 200); s = .7
    for k, c in ((0, GR), (.1, COB), (.3, ACC)): G = 7 + 10*np.log10(n) - k*s*np.sqrt(n); b.semilogx(n, G, color=c, lw=2.3, label=(f'{k:g} dB/λ'.replace('.', ',') if LANG == 'tr' else f'{k:g} dB/λ')); i = G.argmax(); print(k, 'maks', G[i], 'N', n[i])
    b.set_ylim(5, 48); b.set_xlabel(T('eleman sayısı', 'number of elements')); b.set_ylabel(T('kazanç (dB)', 'gain (dB)')); b.legend(frameon=False, fontsize=10, title=T('besleme hattı kaybı', 'feed line loss'), loc='upper left'); fmt(b); b.set_xticks([1, 10, 100, 1000, 10000]); b.set_xticklabels(['1', '10', '100', '1000', '10 000']); out(fig, 'a4-19-dizi')
    from yama import ee, dL, dLb
    for er in (1, 2.32, 4.4, 9.8): print(er, [(round(dL(er, w, 1)/1, 3), round(dLb(er, w, 1), 3)) for w in (10, 30)])
