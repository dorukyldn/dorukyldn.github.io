"""K5-46 şekilleri: soğukta faz gürültüsü ve çapraz bağlı LC salıngaç."""
from k5_45 import *


def faz(df, T, Q, fc, F=3., P=1e-3, f0=6e9): return 10*np.log10(2*F*k*T/P*(1 + (f0/(2*Q*df))**2)*(1 + fc/df))


if __name__ == '__main__':
    f = np.geomspace(1e3, 1e8, 400); fig, a = plt.subplots(figsize=(8, 4.3)); D = {}
    for n, Te, Q, fc, c, st in ((dec(300) + ' K', 300, 10, 2e5, ACC, '-'), (T('4,2 K, beklenen (yalnız ısıl)', '4.2 K, expected (thermal only)'), 4.2, 22, 0, GR, ':'), (T('4,2 K, atış ve 1/f gürültüsüyle', '4.2 K, with shot and 1/f noise'), 42, 22, 1.5e6, COB, '-')): y = faz(f, Te, Q, fc); a.semilogx(f, y, color=c, lw=2.4, ls=st, label=n); print(n, [round(float(np.interp(x, f, y)), 1) for x in (1e4, 1e5, 1e6, 1e7)])
    fmt(a); a.set_xticks([1e3, 1e4, 1e5, 1e6, 1e7, 1e8]); a.set_xticklabels(['1 kHz', '10 kHz', '100 kHz', '1 MHz', '10 MHz', '100 MHz']); a.set_xlabel(T('taşıyıcıdan uzaklık', 'offset from carrier')); a.set_ylabel(T('faz gürültüsü (dBc/Hz)', 'phase noise (dBc/Hz)')); a.legend(frameon=False); out(fig, 'k5-46-faz')
    fig, a = canvas(6.6, 4.6, 78, 54); L = lambda *p, **kw: a.plot(*zip(*p), color=kw.get('c', BK), lw=1.7)
    L((18, 50), (60, 50)); txt(a, 65, 50, '$V_{DD}$')
    for x in (24, 54):
        th = np.linspace(0, 4*np.pi, 200); L((x, 50), (x, 46)); y = 46 - 9*th/(4*np.pi); a.plot(x + 1.8*np.abs(np.sin(th))*(1 if x > 39 else -1), y, color=BK, lw=1.7); L((x, 37), (x, 20)); s = 1 if x < 39 else -1; L((x, 20), (x + 4*s, 20)); L((x, 12), (x + 4*s, 12)); L((x + 4*s, 21.5), (x + 4*s, 10.5)); L((x + 5.4*s, 20), (x + 5.4*s, 12)); L((x, 12), (x, 6))
    L((24, 6), (54, 6)); L((39, 6), (39, 3)); L((35.5, 3), (42.5, 3)); L((24, 33), (37.6, 33)); L((54, 33), (40.4, 33)); L((37.6, 30), (37.6, 36)); L((40.4, 30), (40.4, 36)); txt(a, 39, 40, '$C$'); txt(a, 17, 41.5, '$L$'); txt(a, 61, 41.5, '$L$'); L((29.4, 16), (33, 16), (54, 27)); L((48.6, 16), (45, 16), (24, 27)); dot(a, 24, 27); dot(a, 54, 27); dot(a, 24, 33); dot(a, 54, 33); txt(a, 17, 16, '$M_1$', COB); txt(a, 61, 16, '$M_2$', COB); out(fig, 'k5-46-lc')
    print('gm başlat', 'Rp Q10 L 0.5nH', 2*np.pi*6e9*.5e-9*10, 'Q22', 2*np.pi*6e9*.5e-9*22, 'titreşim', )
