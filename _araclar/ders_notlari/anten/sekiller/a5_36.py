"""A5-36 şekilleri: sıralı döndürme; elemanların eksen oranı ve yansıma ile dizinin eksen oranı ve giriş yansıması."""
from ortak import *
from a5_33 import eksen
from a5_34 import kip
Q = 60.


def dizi(f, N, k=1., tam=360., sira=True):
    """N eleman, i. eleman φ_i = i·tam/N döndürülür ve hat boyuyla φ_i·f gecikir. → (AR dB, |Γ|, ortak bileşen, toplam)."""
    o = k/Q; a, b = kip(f, 1 - o/2, Q), kip(f, 1 + o/2, Q); s = np.sign(np.imag((b/a)[len(f)//2])); z = a + b; z0 = z[len(f)//2].real; G = (z/z0 - 1)/(z/z0 + 1)*-1; co, x, g = 0, 0, 0
    c1, c2 = (a - 1j*s*b)/2, (a + 1j*s*b)/2  # iki dönüş yönü: ortak ve ters
    for i in range(N):
        p = np.radians(tam/N*i) if sira else 0.; e = np.exp(-1j*p*(f - 1)); co = co + c1*e/N; x = x + c2*np.exp(-2j*p)*e/N; g = g + G*np.exp(-2j*p*f)/N
    u, v = abs(co), abs(x); return 20*np.log10((u + v)/np.maximum(abs(u - v), 1e-9)), abs(g), u, np.sqrt(u*u + v*v)


if __name__ == '__main__':
    f = np.linspace(.92, 1.08, 3201); fig, ax = plt.subplots(1, 2, figsize=(10.4, 3.7)); B = []
    for N, tam, c, ad in ((1, 0, GR, T('döndürme yok', 'no rotation')), (2, 180, COB, T('2 eleman', '2 elements')), (4, 360, ACC, T('4 eleman', '4 elements'))):
        ar, g, u, v = dizi(f, N, tam=tam); ax[0].plot((f - 1)*100, ar, color=c, lw=2.3, label=ad); ax[1].plot((f - 1)*100, g, color=c, lw=2.3); m = f[ar < 3]; q = f[(1 + g)/(1 - g + 1e-12) < 2]; print(N, 'AR<3 %', (m.max() - m.min())*100, 'VSWR<2 %', (q.max() - q.min())*100); B.append(u); i = np.argmin(abs(f - 1.02)); print('  +%2: AR', ar[i], 'g', g[i], 'ortak dB', 20*np.log10(u[i]/u[1600]), 'toplam', 20*np.log10(v[i]/v[1600]))
    print('ortak bileşen farkı dB (4 e karşı 1), en büyük', 20*np.log10(B[2]/B[0]).min())
    ax[0].set_ylim(0, 12); ax[0].axhline(3, color=GR, lw=1, ls='--'); ax[1].axhline(1/3, color=GR, lw=1, ls='--'); ax[1].set_ylim(0, 1); ax[0].legend(frameon=False, fontsize=10, loc='upper right'); ax[0].set_ylabel(T('eksen oranı (dB)', 'axial ratio (dB)')); ax[1].set_ylabel(T('girişte |Γ|', '|Γ| at the input'))
    for a in ax: a.set_xlabel(T('frekans sapması (%)', 'frequency offset (%)'))
    fmt(*ax); fig.subplots_adjust(wspace=.25); out(fig, 'a5-36-dondurme')
    fig, a = canvas(6.8, 3.2, 6.8, 3.2)
    for i, (x, y) in enumerate([(2.2, 2.45), (4.6, 2.45), (4.6, .75), (2.2, .75)]):
        w = np.pi/2*-i; R = np.array([[np.cos(w), -np.sin(w)], [np.sin(w), np.cos(w)]]); p = np.array([(-.5, -.36), (.5, -.36), (.5, .36), (-.5, .36)])@R.T + [x, y]; a.fill(p[:, 0], p[:, 1], color=COB, alpha=.25, lw=0); a.plot(*np.r_[p, p[:1]].T, color=COB, lw=1.8); q = R@np.array([-.25, -.18]); dot(a, x + q[0], y + q[1], ACC); txt(a, x + (-1.1 if x < 3 else 1.1), y, f'{90*i}°', ACC, fs=13)
    arr(a, (2.95, 2.45), (3.85, 2.45), c=BK, lw=1.4); arr(a, (3.85, .75), (2.95, .75), c=BK, lw=1.4); out(fig, 'a5-36-dort', False)
