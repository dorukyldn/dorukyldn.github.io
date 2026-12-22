"""A9-57 şekilleri: 90° ve 60° köşe reflektörde görüntüler; eksendeki alan (sonsuz levha) ve sonlu levhada kazanç.

Sağdaki kazanç değerleri reflektor.izgara ile hesaplandı: levha yüksekliği 1,5λ, 90° ve 60° için S=0,5λ, 45° için S=0,85λ, tel aralığı 0,1–0,15λ."""
from ortak import *
from reflektor import kose
L = {90: ([.6, .8, 1, 1.4, 2, 2.5, 3], [9.78, 11.02, 11.85, 12.92, 13.50, 13.57, 13.37]), 60: ([.7, 1, 1.4, 2, 2.5, 3], [10.12, 11.15, 12.26, 13.57, 14.09, 14.52]), 45: ([1, 1.4, 2, 2.5, 3], [9.97, 11.29, 12.08, 13.02, 13.55])}

if __name__ == '__main__':
    fig, a = canvas(10, 4.2, 10, 4.2)
    for x, al in ((2.5, 90), (7.5, 60)):
        y, n, r = 2.1, 180//al, 1.45; t = np.radians(al/2); a.add_patch(plt.Circle((x, y), r, fc='none', ec=GR, lw=1, ls=':'))
        for s in (1, -1): a.plot([x, x + 2.05*np.cos(t)], [y, y + 2.05*s*np.sin(t)], color=BK, lw=3.4)
        for k in range(n): v = t + 2*t*k; a.plot([x - 1.72*np.cos(v), x + 1.72*np.cos(v)], [y - 1.72*np.sin(v), y + 1.72*np.sin(v)], color=GR, lw=1, ls='--', zorder=0)
        for i in range(2*n):
            v = 2*t*i; c = COB if i == 0 else ACC; p, q = x + r*np.cos(v), y + r*np.sin(v); a.add_patch(plt.Circle((p, q), .2, fc='#fefefe', ec=c, lw=2, zorder=3)); a.text(p, q, '−' if i % 2 else '+', ha='center', va='center', color=c, fontsize=14, zorder=4)
        txt(a, x + .62, y, f'{al}°', fs=11); txt(a, x + r + .38, y + .36, T('dipol', 'dipole'), COB, fs=11)
    txt(a, 2.5, .12, T('3 görüntü', '3 images'), fs=11.5); txt(a, 7.5, .12, T('5 görüntü', '5 images'), fs=11.5); out(fig, 'a9-57-goruntu', False)
    fig, ax = plt.subplots(1, 2, figsize=(10.4, 3.9)); a, b = ax; S = np.linspace(0, 1.4, 281)
    for al, c in ((90, COB), (60, ACC), (45, BK), (30, GR)): a.plot(S, [kose(al, s, np.zeros(1))[0] for s in S], color=c, lw=2.3, label=f'{al}°')
    a.set_xlim(0, 1.4); a.set_ylim(0, 9.4); a.set_xlabel(T('dipolün köşeye uzaklığı S / λ', 'dipole-to-corner distance S / λ')); a.set_ylabel(T('eksendeki alan / tek dipol', 'on-axis field / single dipole')); a.legend(frameon=False, fontsize=10, loc='upper left')
    for al, c in ((90, COB), (60, ACC), (45, BK)): b.plot(*L[al], 'o-', color=c, lw=2.2, ms=5, label=f'{al}°')
    b.set_ylim(8, 16); b.set_xlabel(T('levha boyu l / λ', 'plate length l / λ')); b.set_ylabel(T('kazanç (dBi)', 'gain (dBi)')); b.legend(frameon=False, fontsize=10, loc='upper left'); fmt(*ax); fig.subplots_adjust(wspace=.27); out(fig, 'a9-57-kazanc')
