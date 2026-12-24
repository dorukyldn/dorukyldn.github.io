"""Q3-36 şekilleri: ısıl titreşimin öz ilintisi ve oyuğun faz yanıtının doğrusal bölgesi."""
from q3_35 import *


def isil(g, d, n, K, tohum=5):
    """Isıl dengede sönümlü salınıcı (Ω = kT/m = 1), kesin adımla; K bağımsız kayıt."""
    rng = np.random.default_rng(tohum); E, V = np.linalg.eig(np.array([[0, 1.], [-1, -g]])); A = (V@np.diag(np.exp(E*d))@np.linalg.inv(V)).real; c = np.linalg.cholesky(np.eye(2) - A@A.T); y = rng.normal(size=(2, K)); X = np.empty((n, K))
    for i in range(n): X[i] = y[0]; y = A@y + c@rng.normal(size=(2, K))
    return X


if __name__ == '__main__':
    fig, ax = plt.subplots(1, 2, figsize=(10.4, 4.1)); a = ax[0]; d = .1
    for g, c in ((.1, COB), (1., ACC)):
        X = isil(g, d, 700, 6000); t = np.arange(0, 700, 5)*d; r = np.array([(X[:200]*X[i:i + 200]).mean() for i in range(0, 500, 5)]); t = t[:100]; w = np.sqrt(1 - g*g/4); s = np.linspace(0, 40, 800); f = lambda s: np.exp(-g*s/2)*(np.cos(w*s) + g/2/w*np.sin(w*s))
        a.plot(s, f(s), color=c, lw=2.2, label=r'$\gamma/\Omega=$' + dec(g)); a.plot(t[::2], r[::2], 'o', color=c, ms=4, mfc='none'); print(g, 'en büyük fark', np.abs(r - f(t)).max(), 'x²', r[0])
    a.set_xlim(0, 40); a.set_xlabel(T(r'gecikme $\times\Omega$', r'delay $\times\Omega$')); a.set_ylabel(T('öz ilinti (göreli)', 'autocorrelation (relative)')); a.legend(frameon=False)
    x = np.linspace(-2, 2, 400); b = ax[1]; b.plot(x, 2*np.arctan(2*x)*180/np.pi, color=COB, lw=2.6, label=T('tam', 'exact')); y = 4*x*180/np.pi; b.plot(x[abs(y) < 200], y[abs(y) < 200], color=ACC, lw=2, ls='--', label=T('doğrusal', 'linear')); b.set_ylim(-190, 190); b.set_yticks([-180, -90, 0, 90, 180]); b.set_xlabel(T('kayma / çizgi genişliği', 'shift / linewidth')); b.set_ylabel(T('faz (derece)', 'phase (degrees)')); b.legend(frameon=False); fmt(*ax); b.set_yticks([-180, -90, 0, 90, 180]); out(fig, 'q3-36-ilinti')
    print('soru', 5e6*1e-6/(4*4e15*np.pi)*np.pi, '%10 hata', [q for q in np.linspace(.01, 1, 991) if 4*q/(2*np.arctan(2*q)) > 1.1][:1], 'π/2 tam', .5, 'dogr', np.pi/8)
