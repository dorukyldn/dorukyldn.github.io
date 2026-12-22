"""A4-28 şekilleri: iki ve dört üst yamanın aralığına göre yönlülük; dik diskin üst üste binen kipleri."""
from ortak import *
from yama import alan
KK = np.array([1.84118, 3.05424, 3.83171, 4.20119, 5.31755, 5.33144, 6.41562, 6.70613, 7.01559])


def D_dizi(px, py, L=.42, W=.3, w=None):
    """λ cinsinden merkez konumları; tek yönlü (sonsuz toprak) yarık modeli yamalar. w: genlikler."""
    t = (np.arange(90) + .5)*np.pi/180; p = (np.arange(180) + .5)*np.pi/90; T_, F = np.meshgrid(t, p); a, b = alan(L, W, 299792458., T_, F); s = np.sin(T_); w = np.ones(len(px)) if w is None else np.array(w, float)
    A = abs(sum(q*np.exp(2j*np.pi*s*(x*np.cos(F) + y*np.sin(F))) for q, x, y in zip(w, px, py)))**2; m = 4*np.pi*alan(L, W, 299792458., 0., 0.)[0]**2*w.sum()**2; return 10*np.log10(m/(((a*a + b*b)*A*s).sum()*np.pi/180*np.pi/90))


if __name__ == '__main__':
    d = np.linspace(.3, .9, 25); fig, ax = plt.subplots(1, 2, figsize=(10.4, 3.6)); a = ax[0]; one = D_dizi([0], [0]); print('tek', one)
    y2 = np.array([D_dizi([0, 0], [-q/2, q/2]) for q in d]); y2x = np.array([D_dizi([-q/2, q/2], [0, 0]) for q in d]); y4 = np.array([D_dizi([-q/2, q/2]*2, [-q/2]*2 + [q/2]*2, W=.15) for q in d]); a.plot(d, y4, color=COB, lw=2.4, label=T('dört yama (2×2)', 'four patches (2×2)')); a.plot(d, y2x, color=ACC, lw=2.4, label=T('iki yama', 'two patches')); a.axhline(one, color=GR, lw=1.4, ls='--', label=T('tek yama', 'single patch'))
    a.set_xlabel(T('üst yamaların merkez aralığı (λ₀)', 'centre spacing of the top patches (λ₀)')); a.set_ylabel(T('yönlülük (dB)', 'directivity (dB)')); a.set_ylim(8, 15.5); a.legend(frameon=False, fontsize=10, loc='upper left')
    for n, y, v in (('2 E', y2x, (11.3, 10.5)), ('2 H', y2, (11.3,)), ('4', y4, (12.7, 11.5))): print(n, dict(zip(np.round(d[::4], 2), np.round(y[::4], 2))), [(q, np.interp(q, y[:20], d[:20])) for q in v])
    b = ax[1]; f = np.linspace(.5, 6.5, 2000)
    for q, c, n in ((20, GR, 'Q = 20'), (6, ACC, 'Q = 6'), (2.5, COB, 'Q = 2.5' if LANG == 'en' else 'Q = 2,5')):
        k = KK/KK[0]; s = np.max([1/np.sqrt(1 + (q*(f/x - x/f))**2) for x in k], 0); b.plot(f, s, color=c, lw=2, label=n); print(q, 'ilk çukur', s[(f > 1.05) & (f < 1.6)].min(), 'sonrakiler', s[(f > 1.7) & (f < 2)].min(), s[(f > 2.4) & (f < 2.8)].min())
    b.set_xlim(.5, 3.9); b.set_ylim(0, 1.05); b.set_xlabel(T('f / f₀ (temel kip)', 'f / f₀ (fundamental)')); b.set_ylabel(T('uyarılma (bağıl)', 'excitation (relative)')); b.legend(frameon=False, fontsize=10, loc='lower center', bbox_to_anchor=(.5, 1), ncol=3); fmt(*ax); fig.subplots_adjust(wspace=.25); out(fig, 'a4-28-kazanc')
    k = KK/KK[0]; print('oranlar', k, 'bitişik %', 200*(k[1:] - k[:-1])/(k[1:] + k[:-1])); h = 299.79/1800/4*1000
    for F in (900, 1200, 1500, 1800): print(F, 'h/λ', h/(299790/F), 'yansıtıcı kazancı dB', 20*np.log10(2*np.sin(2*np.pi*h/(299790/F))), 'mm', h)
    print('hasat mW', 4e0**2/4.3, 4.5**2/4.3, 'boşta 6.74: en büyük', 6.74**2/4/4.3); print('782/26.1%', .782/.261)
