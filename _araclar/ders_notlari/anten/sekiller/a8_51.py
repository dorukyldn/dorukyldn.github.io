"""A8-51 şekilleri: log-periyodik dipol dizisinin geometrisi; yarım dalga gecikme hatlı besleme ve çapraz bağlantının iki yöndeki etkisi."""
from ortak import *

if __name__ == '__main__':
    fig, a = canvas(10, 4.4, 10, 4.4); y = 2.2; tau = .78; ta = 2./8.3; ap = 9.6; R = [8.3*tau**i for i in range(7)]; X = [ap - r for r in R]
    a.plot([X[0], ap], [y + 2., y], color=GR, lw=1, ls='--'); a.plot([X[0], ap], [y - 2., y], color=GR, lw=1, ls='--'); g = .07
    for i, (x, r) in enumerate(zip(X, R)):
        h = r*ta; s = 1 if i % 2 else -1; a.plot([x, x], [y + g, y + h], color=COB, lw=3.2); a.plot([x, x], [y - g, y - h], color=COB, lw=3.2)
        if i < 6: a.plot([x, X[i + 1]], [y + g, y - g], color=BK, lw=1.3); a.plot([x, X[i + 1]], [y - g, y + g], color=BK, lw=1.3)
    arr(a, (8.5, 3.6), (7.78, 2.4), c=ACC, lw=1.4); txt(a, 8.7, 3.8, T('besleme', 'feed'), ACC, fs=11); arr(a, (8.6, .55), (9.7, .55), lw=2.4); txt(a, 9.1, .85, T('ışıma', 'radiation'), fs=11)
    txt(a, X[0] - .35, y + .9, 'L₁', fs=13); txt(a, X[1] - .33, y + .9, 'L₂', fs=13); a.annotate('', (X[0], .1), (X[1], .1), arrowprops=dict(arrowstyle='<->', color=BK, lw=1.2)); txt(a, X[1] + .65, .12, 'd₁ = 2σL₁', fs=11); txt(a, 8.35, y + .13, 'α', GR, fs=12); txt(a, 5.2, 4.05, 'L₂/L₁ = d₂/d₁ = τ', fs=12); out(fig, 'a8-51-geometri', False)
    fig, ax = plt.subplots(1, 2, figsize=(10.4, 3.7)); a, b = ax; d = np.linspace(0, .5, 300); a.plot(d, abs(1 - np.exp(-4j*np.pi*d))/2, color=COB, lw=2.4, label=T('besleme yönüne', 'towards the feed')); a.plot(d, 0*d, color=ACC, lw=2.4, label=T('uzun elemanlara doğru', 'towards the long elements')); a.axvspan(.08, .18, color=GR, alpha=.18, lw=0); a.set_ylim(-.05, 1.35); a.set_xlim(0, .5); a.set_xlabel(T('komşu eleman aralığı / λ', 'spacing of adjacent elements / λ')); a.set_ylabel(T('iki elemanın toplam alanı', 'total field of two elements')); a.legend(frameon=False, fontsize=10, loc='upper right')
    f = np.linspace(.7, 1.3, 301); r = 20*np.log10(abs(1/np.tan(np.pi*f/2)) + 1e-4); b.plot(f, r, color=COB, lw=2.4); b.axvspan(.76, 1.24, color=GR, alpha=.18, lw=0); b.set_ylim(-40, 0); b.set_xlabel(T('frekans / merkez frekans', 'frequency / centre frequency')); b.set_ylabel(T('ortak kip / fark kipi (dB)', 'common / differential mode (dB)')); fmt(*ax); fig.subplots_adjust(wspace=.27); out(fig, 'a8-51-faz')
