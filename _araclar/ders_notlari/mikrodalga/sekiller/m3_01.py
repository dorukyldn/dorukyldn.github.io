"""M3-01 şekilleri: beş noktalı sonlu fark kalıbı; mikroşerit hattın sonlu farklarla potansiyel haritası."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/mikrodalga/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GR = '#888888'


def dec(s): return s.replace('.', ',') if LANG == 'tr' else s

def solve(ex, ey, fixed, val, tol=1e-9, maxit=20000):
    """-div(eps grad V) = 0, sabit düğümlerde Dirichlet; matrissiz eşlenik gradyan."""
    def A(v):
        out = np.zeros_like(v)
        f = ex*(v[1:, :] - v[:-1, :]); out[:-1, :] -= f; out[1:, :] += f
        g = ey*(v[:, 1:] - v[:, :-1]); out[:, :-1] -= g; out[:, 1:] += g
        return -out
    V0 = np.where(fixed, val, 0.0)
    b = -A(V0); b[fixed] = 0
    x = np.zeros_like(V0); r = b.copy(); p = r.copy(); rs = (r*r).sum(); bn = np.sqrt(rs)
    for _ in range(maxit):
        Ap = A(p); Ap[fixed] = 0
        a = rs/(p*Ap).sum(); x += a*p; r -= a*Ap
        rn = (r*r).sum()
        if np.sqrt(rn) < tol*bn: break
        p = r + rn/rs*p; rs = rn
    V = V0 + x
    C = (ex*(V[1:, :] - V[:-1, :])**2).sum() + (ey*(V[:, 1:] - V[:, :-1])**2).sum()   # C/ε0
    return V, C

def microstrip(er, wh, n, Wbox=30, Hbox=20):
    """h = 1, n hücre/h; sıfır kalınlıklı şerit 1 V, kutu ve toprak 0 V."""
    nx = int(Wbox*n) + 1; ny = int(Hbox*n) + 1
    x = (np.arange(nx) - (nx - 1)/2)/n; y = np.arange(ny)/n
    X, Y = np.meshgrid(x, y, indexing='ij')
    fixed = np.zeros((nx, ny), bool); val = np.zeros((nx, ny))
    fixed[0, :] = fixed[-1, :] = fixed[:, 0] = fixed[:, -1] = True
    strip = (np.abs(X) <= wh/2 + 1e-9) & (np.abs(Y - 1) < 1e-9)
    fixed[strip] = True; val[strip] = 1
    ec = np.where((np.arange(ny - 1) + 0.5)/n < 1, er, 1.0)
    ey = np.tile(ec, (nx, 1))
    en = np.empty(ny); en[1:-1] = 0.5*(ec[1:] + ec[:-1]); en[0] = ec[0]; en[-1] = ec[-1]
    ex = np.tile(en, (nx - 1, 1))
    V, C = solve(ex, ey, fixed, val)
    _, C0 = solve(np.ones_like(ex), np.ones_like(ey), fixed, val)
    c, e0 = 2.99792458e8, 8.8541878128e-12
    return 1/(c*e0*np.sqrt(C*C0)), C/C0, V, X, Y

# 1) Beş noktalı kalıp
fig, ax = plt.subplots(figsize=(6.0, 2.9))
for i in range(-2, 3):
    for j in range(-1, 2):
        ax.plot(i, j, 'o', color=GR, ms=4, alpha=0.6)
pts = [((0, 0), '−4', ACC), ((1, 0), '1', COB), ((-1, 0), '1', COB), ((0, 1), '1', COB), ((0, -1), '1', COB)]
for (i, j), w, c in pts:
    ax.plot(i, j, 'o', color=c, ms=11)
    ax.text(i - 0.32 if (i, j) == (0, 1) else i + 0.12, j + 0.12, w, fontsize=9, color=c)
ax.plot([-1, 1], [0, 0], color=COB, lw=1.2, zorder=0); ax.plot([0, 0], [-1, 1], color=COB, lw=1.2, zorder=0)
ax.text(0.05, -0.33, '$V_{i,j}$', fontsize=8.5); ax.text(1.05, -0.33, '$V_{i+1,j}$', fontsize=8.5)
ax.text(-1.55, -0.33, '$V_{i-1,j}$', fontsize=8.5); ax.text(0.15, 1.12, '$V_{i,j+1}$', fontsize=8.5)
ax.text(0.12, -1.35, '$V_{i,j-1}$', fontsize=8.5)
ax.annotate('', xy=(2, -1.6), xytext=(1, -1.6), arrowprops=dict(arrowstyle='<->', color=GR, lw=0.8))
ax.text(1.5, -1.85, r'$\Delta x$', ha='center', fontsize=8.5, color=GR)
ax.text(2.6, 0.2, T('Δx = Δy = Δ için\n', 'for Δx = Δy = Δ\n') + r'$\frac{V_{i+1,j}+V_{i-1,j}+V_{i,j+1}+V_{i,j-1}-4V_{i,j}}{\Delta^2}=0$',
        fontsize=8.5, va='center')
ax.set_xlim(-2.4, 6.6); ax.set_ylim(-2.0, 1.5); ax.set_aspect('equal'); ax.axis('off')
save_mpl(fig, str(OUT / f"m3-01-kalip{SUF}.svg"))

# 2) Mikroşerit potansiyel haritası (W/h = 2, εr = 4.5, Δ = h/10)
Z, ee, V, X, Y = microstrip(4.5, 2.0, 10)
if __name__ == '__main__':
    print('Z0 =', round(Z, 2), 'eeff =', round(ee, 3))
m = (np.abs(X[:, 0]) <= 4.0)
k = Y[0, :] <= 3.5
Xs, Ys, Vs = X[np.ix_(m, k)], Y[np.ix_(m, k)], V[np.ix_(m, k)]
fig, ax = plt.subplots(figsize=(6.4, 3.0))
ax.axhspan(0, 1, color=COB, alpha=0.10, lw=0)
cs = ax.contour(Xs, Ys, Vs, levels=np.linspace(0.05, 0.95, 10), colors=[COB], linewidths=0.9)
Ex = -np.gradient(Vs, axis=0); Ey = -np.gradient(Vs, axis=1)
ax.streamplot(Xs[:, 0], Ys[0, :], Ex.T, Ey.T, color=ACC, linewidth=0.6, density=0.6, arrowsize=0.6)
ax.plot([-1, 1], [1, 1], color='#111111', lw=3)
ax.axhline(0, color='#444444', lw=2.5)
ax.set_title(dec(T(f'W/h = 2, FR-4 (εr = 4.5), Δ = h/10:  Z₀ = {Z:.1f} Ω, εeff = {ee:.2f}', f'W/h = 2, FR-4 (εr = 4.5), Δ = h/10:  Z₀ = {Z:.1f} Ω, εeff = {ee:.2f}')), fontsize=8.5)
ax.set_xlim(-4, 4); ax.set_ylim(-0.15, 3.5); ax.set_aspect('equal')
ax.set_xlabel('x / h'); ax.set_ylabel('y / h')
ax.spines[['top', 'right']].set_visible(False)
save_mpl(fig, str(OUT / f"m3-01-harita{SUF}.svg"))
