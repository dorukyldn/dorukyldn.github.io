"""Q1-04 şekilleri: Bloch küresinde açılar, altı temel durum, iki durumun örtüşmesi."""
from q1_03 import *

if __name__ == '__main__':
    th, ph = np.deg2rad(55), np.deg2rad(75); n = lambda t, p: np.stack([np.sin(t)*np.cos(p), np.sin(t)*np.sin(p), np.cos(t)], -1); K = lambda s: rf'$|{s}\rangle$'
    fig, ax = plt.subplots(1, 2, figsize=(9.6, 4.6)); a = ax[0]; kure(a); v = n(th, ph); ok(a, v, COB); X, Y, _ = pr(v*1.17); txt(a, X, Y, r'$|\psi\rangle$', COB, 15)
    f = np.array([v[0], v[1], 0]); X, Y, _ = pr(np.array([[0, 0, 0], f, v])); a.plot(X, Y, color=GR, lw=1, ls='--')
    g = np.linspace(0, 1, 50); X, Y, _ = pr(.45*n(g*th, ph + 0*g)); a.plot(X, Y, color=ACC, lw=1.8); X, Y, _ = pr(.6*n(th*.5, ph)); txt(a, X, Y, r'$\theta$', ACC, 14); X, Y, _ = pr(.4*n(np.pi/2 + 0*g, g*ph)); a.plot(X, Y, color=ACC, lw=1.8); X, Y, _ = pr(.56*n(np.pi/2, ph*.5)); txt(a, X, Y, r'$\varphi$', ACC, 14)
    a = ax[1]; kure(a, False, 1.0)
    for w, t, c in (((0, 0, 1), '0', COB), ((0, 0, -1), '1', COB), ((1, 0, 0), '+', ACC), ((-1, 0, 0), '-', ACC), ((0, 1, 0), 'i', GR), ((0, -1, 0), '-i', GR)): w = np.array(w, float); X, Y, _ = pr(w); a.plot([X], [Y], 'o', color=c, ms=8); X, Y, _ = pr(w*np.where(np.abs(w).argmax() == 0, 1.42, 1.24)); txt(a, X, Y, K(t), c, 14)
    a.set_ylim(-1.45, 1.5); a.set_xlim(-1.5, 1.6); out(fig, 'q1-04-kure')
    fig, a = plt.subplots(figsize=(8.4, 3.6)); g = np.linspace(0, 180, 300); a.plot(g, np.cos(np.deg2rad(g)/2)**2, color=COB, lw=2.5); a.plot([90], [.5], 'o', color=ACC, ms=8); a.margins(x=0); a.set_ylim(0, 1.05); a.set_xlabel(T('küre üzerinde iki durum arasındaki açı (derece)', 'angle between two states on the sphere (degrees)')); a.set_ylabel(r'$|\langle a|b\rangle|^2$'); fmt(a); a.set_xticks(range(0, 181, 30)); out(fig, 'q1-04-ortusme')
    rs = np.random.default_rng(2); print('x,y,z tahmini'); p = np.array([np.cos(th/2), np.exp(1j*ph)*np.sin(th/2)]); b = bloch(p); N = 1000; e = [2*rs.binomial(N, (1 + k)/2)/N - 1 for k in b]; print(b, e, np.sqrt((1 - b**2)/N), 'açı', np.degrees(np.arctan2(np.hypot(e[0], e[1]), e[2])), np.degrees(np.arctan2(e[1], e[0]))); print('1 der hata', 1 - np.cos(np.deg2rad(.5))**2, '5', 1 - np.cos(np.deg2rad(2.5))**2)
