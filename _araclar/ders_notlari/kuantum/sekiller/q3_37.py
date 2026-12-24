"""Q3-37 şekilleri: ortamın bellek fonksiyonu ve aynı ortamdan çıkan rastgele kuvvetin ilintisi."""
from q3_36 import *
if __name__ == '__main__':
    fig, ax = plt.subplots(1, 2, figsize=(10.4, 4.1)); t = np.linspace(1e-6, 6, 1200); a, b = ax
    for B, c in ((2, GR), (5, ACC), (15, COB)): y = 2/np.pi*np.sin(B*t)/t; a.plot(t, y, color=c, lw=2.3, label=r'$\omega_c/\Omega=$' + dec(B)); s = np.linspace(1e-6, 400, 800001); print(B, 'alan', np.trapezoid(2/np.pi*np.sin(B*s)/s, s))
    a.set_xlim(0, 4); a.set_xlabel(T(r'geçmişe uzaklık $\times\Omega$', r'time into the past $\times\Omega$')); a.set_ylabel(T(r'bellek $\gamma(t)/\gamma$', r'memory $\gamma(t)/\gamma$')); a.legend(frameon=False)
    N, B, K = 300, 5., 6000; w = (np.arange(N) + .5)*B/N; ci = np.sqrt(2/np.pi*B/N)*w; rng = np.random.default_rng(2); q = rng.normal(size=(K, N))/w; p = rng.normal(size=(K, N)); s = np.arange(0, 4, .12); xi = (q*ci)@np.cos(np.outer(w, s)) + (p*ci/w)@np.sin(np.outer(w, s)); r = (xi*xi[:, :1]).mean(0); f = 2/np.pi*np.sin(B*s + 1e-9)/(s + 1e-9/B); print('ortalama', xi.mean(), 'fark', np.abs(r - f).max(), f[0])
    b.plot(t, 2/np.pi*np.sin(B*t)/t, color=ACC, lw=2.4, label=T('bellek fonksiyonu', 'memory function')); b.plot(s, r, 'o', color=COB, ms=5, mfc='none', label=T('kuvvetin ilintisi', 'force correlation')); b.set_xlim(0, 4); b.set_xlabel(T(r'zaman farkı $\times\Omega$', r'time difference $\times\Omega$')); b.set_ylabel(T('göreli büyüklük', 'relative size')); b.legend(frameon=False); fmt(*ax); out(fig, 'q3-37-bellek')
    for m, g, T_, f0 in ((1e-12, 10, 300, 1e6), (5e-14, 50, .02, 1e7)): print('kuvvet N/√Hz', np.sqrt(4*kB*T_*m*2*np.pi*g), 'fonon', 1/np.expm1(h*f0/kB/T_), 'optik foton', 1/np.expm1(h*3e14/kB/300))
