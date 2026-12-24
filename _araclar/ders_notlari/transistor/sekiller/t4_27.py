"""T4-27 şekilleri: düşük dirençten 50 ohm'a merdiven uydurma; art arda aynı katın gürültüsü."""
from t4_26 import *


def uydur(f, R, n, R0=50.):
    """n kademeli (seri L, paralel C) uydurma; f normalize frekans. Yansıma genliği döner."""
    r = R*(R0/R)**(np.arange(n + 1)/n); Z = R + 0j*f
    for a, b in zip(r[:-1], r[1:]):
        Q = np.sqrt(b/a - 1); Z = Z + 1j*f*Q*a; Z = 1/(1/Z + 1j*f*Q/b)
    return abs((Z - R0)/(Z + R0))


def zincir(nf, g):
    """Sonsuz art arda aynı katın gürültü sayısı (dB)."""
    F, G = 10**(nf/10), 10**(g/10); return 10*np.log10(1 + (F - 1)/(1 - 1/G))


if __name__ == '__main__':
    f = np.linspace(.4, 1.6, 2401); fig, a = plt.subplots(figsize=(7.6, 3.9))
    for n, c in ((1, ACC), (2, MOR), (3, COB)):
        y = 20*np.log10(uydur(f, .73, n) + 1e-6); a.plot(f, y, color=c, lw=2.3, label=f'{n} ' + T('kademe', 'stage' + 's'*(n > 1)))
    for R in (.73, 4.8, 12.5):
        for n in (1, 2, 3):
            y = 20*np.log10(uydur(f, R, n) + 1e-6); i = np.argmin(abs(f - 1)); u = i; d = i
            while u < len(f) - 1 and y[u] < -10: u += 1
            while d > 0 and y[d] < -10: d -= 1
            print(R, n, 'Q', np.sqrt((50/R)**(1/n) - 1), 'bant %', 100*(f[u] - f[d]))
    a.axhline(-10, color=GR, lw=1.2, ls=':'); a.set_ylim(-35, 0); a.legend(frameon=False, loc='lower left'); a.set_xlabel(T('frekans / orta frekans', 'frequency / centre frequency')); a.set_ylabel(T('yansıma (dB)', 'reflection (dB)')); fmt(a); out(fig, 't4-27-uydurma')
    fig, a = plt.subplots(figsize=(7.6, 3.7)); g = np.linspace(3, 18, 100)
    for nf, c in ((.5, COB), (1.2, MOR), (2.1, ACC)): a.plot(g, zincir(nf, g), color=c, lw=2.3); a.axhline(nf, color=c, lw=1, ls=':'); a.text(18.1, zincir(nf, 18), dec(nf) + ' dB', color=c, va='center')
    a.set_xlim(3, 18); a.set_ylim(0, 4); a.set_xlabel(T('bir katın kazancı (dB)', 'gain of one stage (dB)')); a.set_ylabel(T('tüm zincirin gürültüsü (dB)', 'noise of the whole chain (dB)')); fmt(a); out(fig, 't4-27-zincir')
    print([(x, round(float(zincir(*x)), 2)) for x in ((.6, 11), (2.1, 6), (.4, 16), (1.2, 8))]); print('telefon RL', [((v - .4)**2/2/p) for v, p in ((3.5, 1.), (3.5, 2.), (28, 1.))])
