"""A1-05 şekilleri: baz istasyonunun ana huzmesinde güç yoğunluğu, dizide besleme kaybının kazancı sınırlaması."""
from ortak import *


def S(P, G, r): return P*10**(G/10)/(4*np.pi*r*r)


def kazanc(N, a, d=.8): return 10*np.log10(4*np.pi*(N*d)**2) - a*N*d


if __name__ == '__main__':
    fig, ax = plt.subplots(1, 2, figsize=(10, 3.9)); r = np.logspace(0, 3.3, 200)
    ax[0].loglog(r, S(20, 17, r), color=COB, lw=2.3)
    for v, c, n in ((9, BK, T('uluslararası kılavuz 9 W/m²', 'international guideline 9 W/m²')), (.9, ACC, T('onda biri 0,9 W/m²', 'one tenth 0.9 W/m²'))): ax[0].axhline(v, color=c, ls='--', lw=1.3); ax[0].text(1900, v*1.25, n, fontsize=9, color=c, ha='right'); print(v, 'W/m2 uzaklığı', (20*10**1.7/4/np.pi/v)**.5)
    for q, n in ((50, T('50 m: 32 mW/m²', '50 m: 32 mW/m²')), (300, T('300 m: 0,9 mW/m²', '300 m: 0.9 mW/m²'))): ax[0].plot(q, S(20, 17, q), 'o', color=BK, ms=6); ax[0].text(q*.82, S(20, 17, q)*.62, n, fontsize=9, ha='right', va='top')
    ax[0].set_xlabel(T('uzaklık (m)', 'distance (m)')); ax[0].set_ylabel(T('güç yoğunluğu (W/m²)', 'power density (W/m²)')); ax[0].set_ylim(1e-5, 200)
    n = np.arange(2, 129)
    for a, c in ((0, BK), (.1, COB), (.3, ACC)): g = kazanc(n, a); ax[1].semilogx(n, g, color=c, lw=2.1, base=2, label=(f'{a:g}'.replace('.', ',') if LANG == 'tr' else f'{a:g}') + ' dB/λ'); print(a, {k: round(float(kazanc(k, a)), 1) for k in (8, 16, 32, 64)}, 'en iyi N', n[np.argmax(g)], g.max())
    ax[1].set_xticks([2, 4, 8, 16, 32, 64, 128]); ax[1].set_xticklabels(['2', '4', '8', '16', '32', '64', '128']); ax[1].set_xlabel(T('N (N × N eleman)', 'N (N × N elements)')); ax[1].set_ylabel(T('kazanç (dB)', 'gain (dB)')); ax[1].legend(frameon=False, fontsize=9.5, title=T('hat kaybı', 'line loss'), loc='upper left'); fmt(ax[1]); out(fig, 'a1-05-hesap')
    print('S', S(20, 50 and 17, 50), S(20, 17, 300), 'E V/m', (S(20, 17, 50)*377)**.5); l = 3e8/1842.5e6; print('dizi D', 10*np.log10(32400/8.8**2), 'verim', 10**(-(25.8 - 24)/10), 'FSPL 1km', 20*np.log10(4e3*np.pi/l), 'Pr dBm', 43 + 17 - 20*np.log10(4e3*np.pi/l)); print('uzak alan 1,3 m', 2*1.3**2/l, 'yere değme 30 m 5°', 30/np.tan(np.radians(5)), '-10 dB kayıp', -10*np.log10(.9), 'bant %', 85/58)
