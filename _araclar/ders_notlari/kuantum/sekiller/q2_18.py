"""Q2-18 şekilleri: LC merdiveni ve üzerinde ilerleyen darbe. Ortak hat: Z 50 ohm, v 1.2e8 m/s."""
from q2_17 import *
ZH, VH = 50., 1.2e8; lh, ch = ZH/VH, 1/ZH/VH


def merdiven(a, t, D=.2, s=.6e-3, x0=.02):
    """Eşit bölmeli LC merdiveninde Gauss darbesi (birdirbir yöntemi)."""
    N = int(D/a); x = np.arange(N)*a; LL, CC = lh*a, ch*a; dt = .2*np.sqrt(LL*CC); g = lambda y: np.exp(-(y - x0)**2/2/s**2); V = g(x); I = g(x - a/2 + VH*dt/2)/ZH
    for _ in range(int(t/dt)): I[1:] += dt/LL*(V[:-1] - V[1:]); I[0] = 0; V += dt/CC*(I - np.append(I[1:], 0))
    return x, V


if __name__ == '__main__':
    print('l uH/m', lh*1e6, 'c pF/m', ch*1e12, '10 mm: L nH', lh*.01*1e9, 'C pF', ch*.01*1e12)
    fig, ax = canvas(9.4, 3.0, 9.4, 3.0) if canvas.__code__.co_argcount >= 4 else plt.subplots(figsize=(9.4, 3)); ax.set_xlim(0, 9.4); ax.set_ylim(0, 3); ax.axis('off'); k = dict(color=BK, lw=1.8)
    ax.plot([0, 9.4], [.4, .4], **k); xs = [1.5, 4.5, 7.5]
    for x, n in zip([-1.5] + xs + [10.5], (None, 'n−1', 'n', 'n+1', None)):
        if n is None: continue
        ax.plot([x, x], [2, 1.35], **k); ax.plot([x, x], [1.1, .4], **k); ax.plot([x - .35, x + .35], [1.35]*2, color=COB, lw=3); ax.plot([x - .35, x + .35], [1.1]*2, color=COB, lw=3); ax.plot(x, 2, 'o', color=ACC, ms=8); ax.text(x + .5, 1.15, 'C', fontsize=13); ax.text(x, 2.45, rf'$\Phi_{{{n.replace("−", "-")}}}$', ha='center', fontsize=14, color=ACC)
    for l, r in ((0, 1.5), (1.5, 4.5), (4.5, 7.5), (7.5, 9.4)):
        m = (l + r)/2 if r - l > 2 else (.6 if l == 0 else 8.7); q = np.linspace(0, 4, 200); u = .16; ax.plot([l, m - 4*u], [2, 2], **k) if m - 4*u > l else None; ax.plot([m + 4*u, r], [2, 2], **k) if m + 4*u < r else None; c = q % 1; xx = m - 4*u + 2*u*np.floor(q.clip(max=3.9999)) + u*(1 - np.cos(np.pi*(q - np.floor(q.clip(max=3.9999))))); yy = 2 + .22*np.sin(np.pi*(q - np.floor(q.clip(max=3.9999)))); ax.plot(xx, yy, **k)
        if r - l > 2: ax.text(m, 2.4, 'L', ha='center', fontsize=13)
    out(fig, 'q2-18-merdiven')
    fig, a = plt.subplots(3, 1, figsize=(9.2, 4.8), sharex=True); tt = .15/VH
    for b, A, n in zip(a, (.05e-3, .3e-3, .6e-3), (T('hücre 0,05 mm', 'cell 0.05 mm'), T('hücre 0,3 mm', 'cell 0.3 mm'), T('hücre 0,6 mm', 'cell 0.6 mm'))):
        x, V = merdiven(A, tt); b.plot(x*1e3, V, color=COB, lw=1.9); b.axvline(170, color=GR, lw=1, ls='--'); b.text(151, .72, n, fontsize=12); b.set_ylim(-.65, 1.1); b.set_xlim(150, 180); print(A, 'tepe', x[V.argmax()]*1e3, V.max())
    fmt(*a); a[1].set_ylabel(T('gerilim (bağıl)', 'voltage (relative)')); a[2].set_xlabel(T('konum (mm)', 'position (mm)')); out(fig, 'q2-18-darbe')
    for q in (5, 10, 20, 50): z = np.pi/q; print('dalga boyunda', q, 'hücre, hız hatası %', 100*(1 - np.sin(z)/z))
