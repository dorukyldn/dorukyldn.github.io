"""A9-60 şekilleri: kazanç ölçüm düzeni; kalibrasyonun S11'e etkisi ve odadaki tek yansımanın kazanca etkisi."""
from ortak import *
C = 299792458.
def yama(f, f0=.95e9, Q=9.):
    """Paralel rezonanslı bir antenin S11'i."""
    y = 1.15*(1 + 1j*Q*(f/f0 - f0/f)); return (1 - y)/(1 + y)


def ham(f, G):
    """Kalibre edilmemiş tek kapı: yönlülük hatası, kaynak uyumsuzluğu, kablo kaybı ve gecikmesi."""
    ed, es, k = .06*np.exp(-2j*np.pi*f*3e-9), .12*np.exp(-2j*np.pi*f*7e-9), np.exp(-2*.17*np.sqrt(f/9e8))*np.exp(-2j*np.pi*f*2*1.5/(.7*C)); return ed + k*G/(1 - es*G)
def duzelt(m, f):
    """Açık, kısa, yük ölçümlerinden üç hata terimini çözer."""
    A, B, L = ham(f, 1.), ham(f, -1.), ham(f, 0.); a, b = A - L, B - L; es = (a + b)/(a - b); er = a*(1 - es); x = m - L; return x/(er + es*x)

if __name__ == '__main__':
    fig, a = canvas(10, 3.5, 10, 3.5); box(a, 1.2, .7, 1.9, .85, T('sinyal üreteci\n10 dBm', 'generator\n10 dBm')); box(a, 8.7, .7, 2.4, .85, T('spektrum analizörü\n−11,4 dBm', 'spectrum analyser\n−11.4 dBm'))
    for x, s in ((2.7, 1), (7.3, -1)): a.plot([x, x + .55*s, x + .55*s, x, x], [2.35, 2.7, 1.7, 2.05, 2.35], color=COB, lw=2.4)
    a.plot([1.2, 1.2, 2.7], [1.13, 2.2, 2.2], color=BK, lw=1.5); a.plot([8.8, 8.8, 7.3], [1.13, 2.2, 2.2], color=BK, lw=1.5); arr(a, (3.7, 2.2), (6.3, 2.2), c=ACC, lw=2); txt(a, 5, 2.5, T('2 m: −37,6 dB', '2 m: −37.6 dB'), ACC, fs=11.5); txt(a, 2.7, 3.05, T('referans horn: 10,7 dBi', 'reference horn: 10.7 dBi'), COB, fs=11); txt(a, 7.3, 3.05, T('ölçülen anten: G', 'antenna under test: G'), COB, fs=11); txt(a, 5, .7, T('kablolar: −3 dB', 'cables: −3 dB'), fs=11)
    t = np.linspace(-.9, .9, 30); a.plot(7.35 + .45*np.sin(t), 1.72 - .28*np.cos(t), color=GR, lw=1.4); txt(a, 6.45, 1.45, T('döner tabla', 'turntable'), GR, fs=10.5); out(fig, 'a9-60-duzen', False)
    f = np.linspace(.8e9, 1.1e9, 601); G = yama(f); m = ham(f, G); d = duzelt(m, f); print('düzeltme hatası', abs(d - G).max()); D = lambda z: 20*np.log10(abs(z)); g = f/1e9
    for ad, z in (('gerçek', G), ('ham', m)): i = g[D(z) < -10]; print(ad, D(z).min(), g[D(z).argmin()], i[0], i[-1])
    fig, ax = plt.subplots(1, 2, figsize=(10.4, 3.8)); a, b = ax; a.plot(g, D(m), color=ACC, lw=2.2, label=T('kalibre edilmemiş', 'uncalibrated')); a.plot(g, D(d), color=COB, lw=2.6, label=T('kalibre edilmiş', 'calibrated')); a.axhline(-10, color=GR, lw=1, ls='--'); a.set_ylim(-40, 0); a.set_xlim(.8, 1.1); a.set_xlabel(T('frekans (GHz)', 'frequency (GHz)')); a.set_ylabel('|S₁₁| (dB)'); a.legend(frameon=False, fontsize=10, loc='lower left')
    r = np.linspace(-40, -5, 200); x = 10**(r/20); b.fill_between(r, 20*np.log10(1 - x), 20*np.log10(1 + x), color=COB, alpha=.25, lw=0); b.plot(r, 20*np.log10(1 + x), color=COB, lw=2.2); b.plot(r, 20*np.log10(1 - x), color=COB, lw=2.2); b.set_ylim(-6, 6); b.set_xlim(-40, -5); b.set_xlabel(T('yansıyan dalga / doğrudan dalga (dB)', 'reflected / direct wave (dB)')); b.set_ylabel(T('kazanç hatası (dB)', 'gain error (dB)')); fmt(*ax); fig.subplots_adjust(wspace=.27); out(fig, 'a9-60-hata')
    for q in (-10, -20, -30): print(q, 20*np.log10(1 + 10**(q/20)), 20*np.log10(1 - 10**(q/20)))
