"""A1-07 şekilleri: direkteki sektör antenin yerde verdiği güç yoğunluğu; küme olasılığı ve güç-hücre sayısı."""
from math import exp, factorial
from ortak import *

L = 3e8/1842.5e6


def dik(th, N=10, d=.8, tilt=5.):
    """Düşey kesit: N elemanlı düzgün dizi x 70 derecelik eleman; th ufkun altına açı (derece). Göreli güç."""
    x = np.pi*d*(np.sin(np.radians(th)) - np.sin(np.radians(tilt))); return np.where(abs(x) < 1e-9, 1, np.sin(N*x)/(N*np.sin(np.where(abs(x) < 1e-9, 1, x))))**2*np.cos(np.radians(np.clip(th - 0, -90, 90)))**2


def yer(x, h=28.5, P=20., G=17., **k): th = np.degrees(np.arctan2(h, x)); return P*10**(G/10)/(4*np.pi*(x*x + h*h))*dik(th, **k)


def poisson(m, k): return 1 - sum(exp(-m)*m**i/factorial(i) for i in range(k))


if __name__ == '__main__':
    x = np.linspace(2, 1500, 60000); S = yer(x)*1e3; fig, ax = plt.subplots(figsize=(8.8, 4)); ax.loglog(x, np.maximum(S, 1e-5), color=COB, lw=1.7); ax.loglog(x, 20*50.1/(4*np.pi*x*x)*1e3, color=GR, lw=1.4, ls='--')
    ax.axhline(900, color=ACC, ls='--', lw=1.3); ax.text(2.2, 560, T('0,9 W/m² (sınırın onda biri)', '0.9 W/m² (one tenth of the limit)'), color=ACC, fontsize=9, va='top'); ax.axhline(1, color=BK, ls=':', lw=1.3); ax.text(2.2, 1.25, T('1 mW/m² (derste önerilen)', '1 mW/m² (proposed in the lecture)'), fontsize=9); ax.text(62, 40, T('ana huzmenin içinde', 'inside the main beam'), fontsize=9.5, color=GR); ax.text(420, .012, T('yerde', 'on the ground'), fontsize=10, color=COB)
    ax.set_ylim(1e-3, 3e4); ax.set_xlim(2, 1500); ax.set_xlabel(T('direğin dibinden uzaklık (m)', 'distance from the foot of the mast (m)')); ax.set_ylabel(T('güç yoğunluğu (mW/m²)', 'power density (mW/m²)')); out(fig, 'a1-07-yer')
    i = S.argmax(); print('yerde en büyük', S[i], 'mW/m2 x=', x[i], [(q, round(float(S[abs(x - q).argmin()]), 3)) for q in (10, 50, 100, 200, 300)], '0-50 m en büyük', S[x < 50].max(), 'yerin 9 W/m2 sınırına oranı', 9000/S[i])
    m = 100*3*1e-3; print('beklenen', m, 'P>=4', poisson(m, 4), '100 bin bina', 1e5*poisson(m, 4)); m2 = 300*3*1e-3; print('300 kişi', m2, poisson(m2, 4))
    for n in (2, 3.5, 4): print('n', n, 'menzil', .1**(1/n), 'hücre', 10**(2/n), '20 kat', 20**(2/n))
    print('SAR 1 mW/m2', 1e-3*.7/70, '9 W/m2', 9*.7/70, 'HPBW dik', 50.8/8, '3 taşıyıcı', 3*S[i])
