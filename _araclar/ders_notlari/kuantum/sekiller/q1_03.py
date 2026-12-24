"""Q1-03 şekilleri: kaçınılan kesişme, Bloch vektörünün devinimi, karışımın değişimi. Yardımcı: SX.., evrim, bloch, küre."""
from q1_02 import *
SX, SY, SZ, I2 = np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]).astype(complex), np.eye(2, dtype=complex)
AZ, EL = np.deg2rad(28), np.deg2rad(20)


def evrim(H, psi, t):
    """Sabit H (rad/s, hbar=1) altında psi(t); t dizi. Satırlar zaman."""
    w, v = np.linalg.eigh(H); return (np.exp(-1j*np.outer(t, w))*(v.conj().T @ psi)) @ v.T


def bloch(p):
    """psi (…, 2) -> (x, y, z)"""
    p = np.asarray(p); a, b = p[..., 0], p[..., 1]; c = 2*a.conj()*b; return np.stack([c.real, c.imag, abs(a)**2 - abs(b)**2], -1)


def pr(v):
    """3B -> 2B izdüşüm (x izleyiciye doğru sola, y sağa, z yukarı) ve derinlik."""
    x, y, z = np.moveaxis(np.asarray(v, float), -1, 0); X = y*np.cos(AZ) - x*np.sin(AZ); d = x*np.cos(AZ) + y*np.sin(AZ); return X, z*np.cos(EL) - d*np.sin(EL), d*np.cos(EL) + z*np.sin(EL)


def yol(a, v, **k):
    """Küre üzerindeki yol; arkada kalan kısım soluk."""
    X, Y, d = pr(v); on = d >= -1e-6; al = k.pop('alpha', 1)
    for m, q in ((on, al), (~on, al*.3)): a.plot(np.where(m, X, np.nan), np.where(m, Y, np.nan), alpha=q, **k)


def kure(a, et=True, L=1.25):
    w = np.linspace(0, 2*np.pi, 400); a.plot(np.cos(w), np.sin(w), color=GR, lw=1.3); yol(a, np.c_[np.cos(w), np.sin(w), 0*w], color=GR, lw=1)
    for e, n in zip(np.eye(3), 'xyz'): X, Y, _ = pr(e*L); a.annotate('', (X, Y), (0, 0), arrowprops=dict(arrowstyle='->', color=GR, lw=1, shrinkA=0, shrinkB=0)); X, Y, _ = pr(e*(L + .1)); txt(a, X, Y, f'${n}$', GR, 12) if et else None
    a.set_aspect('equal'); a.axis('off'); a.set_xlim(-1.4, 1.5); a.set_ylim(-1.35, 1.5)


def ok(a, v, c, lw=2.4): X, Y, _ = pr(v); a.annotate('', (X, Y), (0, 0), arrowprops=dict(arrowstyle='-|>', color=c, lw=lw, shrinkA=0, shrinkB=0, mutation_scale=15))


if __name__ == '__main__':
    # 1) kaçınılan kesişme
    fig, ax = plt.subplots(1, 2, figsize=(10, 4.1)); z = np.linspace(-5, 5, 600); E = np.sqrt(1 + z*z)
    a = ax[0]; a.plot(z, z, color=GR, lw=1.2, ls='--'); a.plot(z, -z, color=GR, lw=1.2, ls='--'); a.plot(z, E, color=ACC, lw=2.5); a.plot(z, -E, color=COB, lw=2.5); a.annotate('', (0, 1), (0, -1), arrowprops=dict(arrowstyle='<->', color=BK, lw=1.4, shrinkA=0, shrinkB=0)); a.text(.2, 0, r'$2\epsilon_x$', va='center', fontsize=13); a.set_ylabel(T(r'enerji, $E/\epsilon_x$', r'energy, $E/\epsilon_x$'))
    p = (1 + z/E)/2; ax[1].plot(z, p, color=ACC, lw=2.5, label=T('üst düzey', 'upper level')); ax[1].plot(z, 1 - p, color=COB, lw=2.5, label=T('alt düzey', 'lower level')); ax[1].set_ylabel(T('(1, 0) durumunun payı', 'share of the state (1, 0)')); ax[1].legend(frameon=False, loc='center right', fontsize=10.5); ax[1].set_ylim(0, 1.03)
    for a in ax: a.set_xlabel(r'$\epsilon_z/\epsilon_x$'); a.margins(x=0)
    fmt(*ax); out(fig, 'q1-03-kesisme'); print('eps_z=eps_x', (1 + 1/s if (s := np.sqrt(2)) else 0)/2)
    # 2) devinim
    th = np.deg2rad(40); n = np.array([np.sin(th), 0, np.cos(th)]); H = np.pi*(n[0]*SX + n[2]*SZ); t = np.linspace(0, 1, 401); r = bloch(evrim(H, np.array([1, 0], complex), t))
    fig, ax = plt.subplots(1, 2, figsize=(10, 4.2), gridspec_kw=dict(width_ratios=(1, 1.35))); kure(ax[0]); yol(ax[0], r, color=COB, lw=2.4); ok(ax[0], n*1.0, ACC); X, Y, _ = pr(n*1.17); txt(ax[0], X, Y, r'$\vec\epsilon$', ACC, 15); [ok(ax[0], r[i], COB, 1.6) for i in (0, 130)]
    for k, c, l in zip(range(3), (COB, GR, ACC), 'xyz'): ax[1].plot(t*.2, r[:, k], color=c, lw=2.2, label=rf'$\langle\sigma_{l}\rangle$')
    ax[1].set_xlabel(T('zaman (ns)', 'time (ns)')); ax[1].set_ylabel(T('beklenen değer', 'expectation value')); ax[1].margins(x=0); ax[1].set_ylim(-1.05, 1.3); ax[1].legend(frameon=False, ncol=3, loc='upper center'); fmt(ax[1]); out(fig, 'q1-03-devinim'); print('min z', r[:, 2].min(), np.cos(2*th), 'uzunluk', np.ptp(np.linalg.norm(r, axis=1)), 'eps boyunca', np.ptp(r @ n))
    d = 2*np.pi/1e4; q = evrim(H, np.array([.6, .8j]), np.array([0., 1e-5])); b = bloch(q); print('yön', (b[1] - b[0])/1e-5, 2*np.pi*np.cross(n, b[0]))
