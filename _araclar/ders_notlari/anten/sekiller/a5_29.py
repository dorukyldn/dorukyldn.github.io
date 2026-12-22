"""A5-29 şekilleri: kısa devreyle küçülen dairesel yamalar; kısa devre oranına göre frekans."""
from matplotlib.colors import LinearSegmentedColormap
from ortak import *
from oyuk import *
import yama as Ym
KM = LinearSegmentedColormap.from_list('m', ['#ff4a1c', '#fefefe', '#2f62ff'])


def harita(a, X, Y, M, V, k=None, d=None):
    v = np.where(M, V, np.nan); a.imshow(np.ma.masked_invalid(v), origin='lower', extent=[X.min(), X.max(), Y.min(), Y.max()], cmap=KM, vmin=-1, vmax=1, interpolation='nearest'); a.contour(X, Y, M.astype(float), [.5], colors=BK, linewidths=1.4)
    if k is not None and k.any(): a.plot(X[k], Y[k], 's', color=BK, ms=2.6)
    a.set_aspect('equal'); a.axis('off')


def daire(tip, a=.03, er=2.33, h=.00159, n=50):
    ae = a + h/np.sqrt(er); d = 2*ae/n; X, Y = izgara(2*ae + 2*d, 2*ae + 2*d, d); M = X**2 + Y**2 <= ae**2; K = np.zeros(M.shape, bool)
    if tip in ('yarim', 'ceyrek'): M &= Y > 0
    if tip in ('kisa', 'ceyrek'): M &= X > -1e-9; K = M & (X < .6*d)
    k, V = coz(M, K, d, 2); i = np.argmax(np.where(M & (abs(X) < d), Y, -9)); V[0] = V[0]*V[1].flat[i] - V[1]*V[0].flat[i] if tip == 'tam' else V[0]; V[0] = V[0]/np.nanmax(V[0]); e = Ym.ee(er, 2*a, h); f = k[0]*C0/2/np.pi/np.sqrt(e); return X, Y, M, K, V[0], f, isi(M, V[0], X, Y, d, f, h, er, .001)


def kismi(r, L0=.033, er=2.33, h=.00159, n=36):
    """Kare yama, sol kenarda ortalanmış r·W enli kısa devre → (model f, formül f, ışıma)."""
    dl = Ym.dLb(er, L0, h); L = L0 + 2*dl; d = L/n; X, Y = izgara(L, L, d); M = np.ones(X.shape, bool); xs = X.min() + dl; K = (abs(X - xs) < d*.5 + 1e-9) & (abs(Y) <= max(r*L0/2, d*.6)); e = Ym.ee(er, L0, h)
    if r == 1: M = X > xs - d*.5; K = abs(X - xs) <= d*.5 + 1e-9
    k, V = coz(M, K, d, 1); f = k[0]*C0/2/np.pi/np.sqrt(e); return f, C0/4/np.sqrt(e)/(L0 + dl + (L - (r*L0 if r < 1 else L))/2), isi(M, V[0], X, Y, d, f, h, er, .001)


if __name__ == '__main__':
    fig, ax = plt.subplots(1, 4, figsize=(11, 3.2))
    for a, t, n, al in zip(ax, ('tam', 'yarim', 'kisa', 'ceyrek'), (T('daire', 'circle'), T('yarım daire', 'semicircle'), T('kısa devreli\nyarım daire', 'shorted\nsemicircle'), T('kısa devreli\n90° dilim', 'shorted\n90° sector')), ('1', '1/2', '1/2', '1/4')):
        X, Y, M, K, V, f, I = daire(t); print(t, f/1e9, {q: round(float(I[q]), 4) for q in ('D', 'dik', 'eta', 'bant', 'Qr')}); harita(a, X, Y, M, V, K); a.set_title(n, fontsize=11.5); a.text(0, Y.min()*1.22, T('alan ', 'area ') + al, ha='center', fontsize=11)
    out(fig, 'a5-29-daire'); R = np.array([.03, .1, .2, .3, .4, .5, .6, .7, .8, .9, 1]); r = [kismi(q) for q in R]; print([(q, round(x[0]/1e9, 3), round(x[1]/1e9, 3), round(x[2]['eta'], 2), round(x[2]['dik'], 1), round(x[2]['D'], 1)) for q, x in zip(R, r)])
    fig, a = plt.subplots(figsize=(6.8, 3.5)); a.plot(R, [x[1]/1e9 for x in r], color=BK, lw=1.8, ls='--', label=T('dersteki formül', 'formula of the lecture')); a.plot(R, [x[0]/1e9 for x in r], color=COB, lw=2.4, marker='o', ms=4, label=T('alan modeli', 'field model')); a.axhline(2.93, color='none'); a.set_ylim(.9, 1.6); a.set_xlim(0, 1.03); a.set_xlabel(T('kısa devre oranı wₛ/W', 'shorting ratio wₛ/W')); a.set_ylabel('f₀ (GHz)'); a.legend(frameon=False, fontsize=10, loc='upper left'); fmt(a); out(fig, 'a5-29-oran')
