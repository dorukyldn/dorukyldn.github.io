"""A4-24 şekilleri: aynı frekansta dört yama biçimi (gerilim haritası, alan, yönlülük); orta kısa devre direğinin etkisi."""
from matplotlib.colors import LinearSegmentedColormap
from ortak import *
from a4_23 import J
K1 = 1.84118; H3 = np.sqrt(3)


def cevre(P, V, k, n=60):
    """Çokgen çevresindeki manyetik akımdan (M ∝ V·teğet) sonsuz toprak üstünde D ve dik yön alanı. P: noktalar (kapalı), V(x, y); birimler k ile uyumlu."""
    a, b = P[:-1], P[1:]; m = (a + b)/2; d = b - a; v = V(m[:, 0], m[:, 1])[:, None]*d; t = (np.arange(n) + .5)*np.pi/2/n; p = (np.arange(4*n) + .5)*np.pi/2/n; T_, F = np.meshgrid(t, p); s = np.sin(T_)
    f = np.exp(1j*k*(s[..., None]*np.cos(F)[..., None]*m[:, 0] + s[..., None]*np.sin(F)[..., None]*m[:, 1])); X, Y = f@v[:, 0], f@v[:, 1]
    th = (X*np.cos(F) + Y*np.sin(F))*np.cos(T_); ph = Y*np.cos(F) - X*np.sin(F); U = abs(th)**2 + abs(ph)**2; d0 = abs(v.sum(0))**2; return 4*np.pi*d0.sum()/(U*s).sum()/(np.pi/2/n)**2


def direk(q, N=1500):
    """Ortasında b = q·a yarıçaplı kısa devre olan dairenin TM11 kökü (k·a); R'' + R'/r + (k² − 1/r²)R = 0, RK4."""
    k = np.linspace(1.8, 2.6, 401); r = np.exp(np.linspace(np.log(q), 0, N)); u, w = 0*k, 0*k + 1.  # w = r·R'
    g = lambda s, u, w: (w, (1 - (k*np.exp(s))**2)*u); S = np.log(r); h = S[1] - S[0]
    for s in S[:-1]: a1, b1 = g(s, u, w); a2, b2 = g(s + h/2, u + h/2*a1, w + h/2*b1); a3, b3 = g(s + h/2, u + h/2*a2, w + h/2*b2); a4, b4 = g(s + h, u + h*a3, w + h*b3); u, w = u + h/6*(a1 + 2*a2 + 2*a3 + a4), w + h/6*(b1 + 2*b2 + 2*b3 + b4)
    i = np.where(w[:-1]*w[1:] < 0)[0][0]; return k[i] - w[i]*(k[1] - k[0])/(w[i + 1] - w[i])


def ucgen(k, x, y):
    """Eşkenar üçgen TM10 (tabana göre bakışımlı): ağırlık merkezi (0, 0), tepe +y; k·S = 4π/3 iken kenarlarda ∂V/∂n = 0."""
    return np.cos(k*x) + 2*np.cos(k*x/2)*np.cos(k*H3*y/2 - 2*np.pi/3)


if __name__ == '__main__':
    M = LinearSegmentedColormap.from_list('m', ['#ff4a1c', '#fefefe', '#2f62ff']); k = 1.; a = K1; L = np.pi; S = 4*np.pi/3; p = np.linspace(0, 2*np.pi, 361); yc = S*H3/6
    dai = np.c_[a*np.cos(p), a*np.sin(p)]; ya = np.r_[dai[:181], np.c_[np.linspace(-a, a, 121)[1:], np.zeros(120)]]; g = np.linspace(-L/2, L/2, 61); o = 0*g + L/2; kar = np.r_[np.c_[g, -o], np.c_[o, g][1:], np.c_[-g, o][1:], np.c_[-o, -g][1:]]
    c = np.array([[-S/2, -yc], [S/2, -yc], [0, 2*yc], [-S/2, -yc]]); uc = np.concatenate([np.linspace(c[i], c[i + 1], 81)[:-1] for i in range(3)] + [c[-1:]])
    vd = lambda x, y: J(1, np.hypot(x, y))*x/(np.hypot(x, y) + 1e-9); vk = lambda x, y: np.sin(x); vu = lambda x, y: ucgen(1., x, y); A = np.pi*a*a
    fig, ax = plt.subplots(1, 4, figsize=(11, 3.3)); G = np.linspace(-2.6, 2.6, 261); X, Y = np.meshgrid(G, G)
    al = lambda P: abs((P[:-1, 0]*P[1:, 1] - P[1:, 0]*P[:-1, 1]).sum()/2)
    for b, P, V, n in zip(ax, (dai, ya, kar, uc), (vd, vd, vk, vu), (T('daire', 'circle'), T('yarım daire', 'semicircle'), T('kare', 'square'), T('eşkenar üçgen', 'triangle'))):
        from matplotlib.path import Path
        v = V(X, Y); m = Path(P).contains_points(np.c_[X.ravel(), Y.ravel()], radius=1e-3).reshape(X.shape); v = np.where(m, v, np.nan); v = v/np.nanmax(abs(v)); b.contourf(X, Y, v, np.linspace(-1, 1, 15), cmap=M); b.plot(*P.T, color=BK, lw=1.6); b.set_aspect('equal'); b.axis('off'); b.set_xlim(-2.4, 2.4); b.set_ylim(-2.1, 2.7); r = al(P)/A; D = 10*np.log10(cevre(P, V, 1.)); print(n, 'alan', r, 'D hava', D, 'D er2.55', 10*np.log10(cevre(P, V, 1/np.sqrt(2.35)))); b.set_title(n, fontsize=12); b.text(0, -2.75, T('alan ', 'area ') + dec(round(r, 2)), ha='center', fontsize=11, color=BK)
    out(fig, 'a4-24-bicim'); d = np.array([1, 2, 3, 4, 5, 6, 8, 10, 12.]); y = np.array([100*(direk(q/2/32)/K1 - 1) for q in d]); print('direk çapı mm → %', dict(zip(d, np.round(y, 2))), 'MHz', np.round(y*24.4, 1))
    fig, b = plt.subplots(figsize=(6.6, 3.4)); b.plot(d, y*24.4, color=COB, lw=2.4, marker='o', ms=5); b.axvspan(2, 5, color=COB, alpha=.1, lw=0); b.set_xlabel(T('direk çapı (mm)', 'post diameter (mm)')); b.set_ylabel(T('frekans artışı (MHz)', 'frequency rise (MHz)')); b.set_xlim(0, 12.5); b.set_ylim(0, None); b.text(3.5, .86*b.get_ylim()[1], T('dersteki\naralık', 'range in\nthe lecture'), ha='center', fontsize=10, color=COB); fmt(b); out(fig, 'a4-24-direk')
    F = lambda ae: 87.91/ae
    for t in (0, .5, 1, 2): print('kalınlık', t, F(32 + 5 + t), F(32 + 4.5 + t))
    for hk in (4, 2*H3): se = 200/3/(3*np.sqrt(2.35))/1; se = 2*300/(3*3*np.sqrt(2.35)); print('üçgen Se', se, 'S', se - hk*1.59/np.sqrt(2.55), hk)
    print('yarım daire', 87.91/(30 + .9*6.5), 87.91/36.5, 'besleme x/h', 15.2/34.6)
    yy = np.linspace(-yc, 2*yc, 7); print('üçgen V ekseni', np.round(vu(0*yy, yy)/vu(0*yy, yy)[-1], 3))
