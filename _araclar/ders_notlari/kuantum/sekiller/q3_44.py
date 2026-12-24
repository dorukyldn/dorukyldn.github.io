"""Q3-44 şekilleri: üç durumun Wigner haritası ve yay sabitinin sallanmasıyla sıkıştırma."""
from q3_43 import *
from matplotlib.colors import LinearSegmentedColormap


def wig(psi, x, p, y):
    """Dalga fonksiyonundan Wigner fonksiyonu (ħ = 1)."""
    d = y[1] - y[0]; A = psi(x[:, None] + y/2)*np.conj(psi(x[:, None] - y/2)); return (A@np.exp(-1j*np.outer(y, p))).real*d/2/np.pi


if __name__ == '__main__':
    x = np.linspace(-3.2, 3.2, 121); y = np.linspace(-14, 14, 1121); g = lambda s: (lambda q: (1/np.pi/s/s)**.25*np.exp(-q*q/2/s/s)); z = np.exp(-.7); cm = LinearSegmentedColormap.from_list('w', [ACC, '#ffffff', COB]); fig, ax = plt.subplots(1, 3, figsize=(10.4, 3.8))
    for a, (f, ad) in zip(ax, ((g(1.), T('taban durumu', 'ground state')), (g(z), T('sıkıştırılmış', 'squeezed')), (lambda q: 2**.5*q*g(1.)(q), T('bir fonon', 'one phonon')))):
        W = wig(f, x, x, y); X = np.linspace(-8, 8, 321); Z = wig(f, X, X, y); d = X[1] - X[0]; print(ad, 'toplam', Z.sum()*d*d, 'merkez π', W[60, 60]*np.pi, 'en az', W.min()*np.pi, 'var x p', (Z*X[:, None]**2).sum()*d*d, (Z*X**2).sum()*d*d)
        a.contourf(x, x, W.T*np.pi, levels=np.linspace(-1, 1, 21), cmap=cm); a.set_aspect('equal'); a.set_title(ad, fontsize=11.5); a.set_xlabel(T('konum', 'position')); a.set_xticks([-2, 0, 2]); a.set_yticks([-2, 0, 2])
    ax[0].set_ylabel(T('momentum', 'momentum')); out(fig, 'q3-44-wigner')
    e = .1; t = np.linspace(0, 80, 16001); F = lambda s, y: np.array([y[1], -(1 + e*np.sin(2*s))*y[0]]); fig, a = plt.subplots(figsize=(8.6, 3.7))
    for y0, c, l in (([1., 0], COB, T('büyüyen bileşen', 'growing component')), ([0, 1.], ACC, T('küçülen bileşen', 'shrinking component'))):
        Y = rk(F, np.array(y0), t); A = np.where(True, Y[:, 0]*np.cos(t) - Y[:, 1]*np.sin(t), 0); B = Y[:, 0]*np.sin(t) + Y[:, 1]*np.cos(t); w = A if y0[0] else B; a.semilogy(t, w, color=c, lw=2, label=l); s = 1 if y0[0] else -1; a.semilogy(t, np.exp(s*e*t/4), color=BK, lw=1.1, ls='--', label=T('formül', 'formula') if s > 0 else None); i = t < 40; k = int(20*np.pi/(t[1])); print(l, 'üs', np.log(w[k])/t[k], 'e/4', s*e/4, 'e/2', s*e/2)
    a.set_xlabel(T(r'süre $\times\Omega$', r'time $\times\Omega$')); a.set_ylabel(T('genlik (göreli)', 'amplitude (relative)')); a.legend(frameon=False, loc='upper left'); a.margins(x=0); a.minorticks_off(); a.set_yticks([.2, .5, 1, 2, 5]); a.set_yticklabels([dec(v) for v in (.2, .5, 1, 2, 5)]); [a.spines[s].set_visible(False) for s in ('top', 'right')]; out(fig, 'q3-44-sikistirma')
    J = np.array([[1., 0, 0, 0]]); r = 1.; S = np.eye(4)*np.cosh(r); S[0, 3] = S[3, 0] = S[1, 2] = S[2, 1] = np.sinh(r); V = S@S.T/2; u = np.array([1, 0, 0, -1.]); v = np.array([1, 0, 0, 1.]); print('Xa,Ya,Xb,Yb; tek kip fonon', V[0, 0] - .5, np.sinh(r)**2, 'var Xa-Yb', u@V@u, np.exp(-2*r), 'Xa+Yb', v@V@v, np.exp(2*r), 'dB', 20*r/np.log(10))
