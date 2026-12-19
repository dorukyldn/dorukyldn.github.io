"""M1-12 şekilleri: deri etkisi (kesit + R_AC/R_DC), anlık Poynting vektörü, faz ve güç yönü."""
import pathlib, sys, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/mikrodalga/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GR = '#888888'
DEC = ',' if LANG == 'tr' else '.'

def J(n, z):
    return sum(((-1)**m / (math.factorial(m)*math.factorial(m+n))) * (z/2)**(2*m+n) for m in range(90))

# 1) Deri etkisi: kesitler + oran
fig = plt.figure(figsize=(7.2, 2.8))
gs = fig.add_gridspec(1, 3, width_ratios=[1, 1, 1.6])
g = np.linspace(-1, 1, 300); X, Y = np.meshgrid(g, g); R = np.hypot(X, Y)
for i, (rd, lab) in enumerate([(None, T('DC: düzgün', 'DC: uniform')), (6, T('Yüksek f: r/δ = 6', 'High f: r/δ = 6'))]):
    ax = fig.add_subplot(gs[0, i])
    if rd is None:
        Z = np.ones_like(R)
    else:
        k = (1-1j)*rd
        Z = np.abs(np.array([J(0, k*v) for v in R.ravel()]).reshape(R.shape)) / abs(J(0, k))
    from matplotlib.colors import to_rgb
    img = np.zeros(R.shape + (4,)); img[..., :3] = to_rgb(COB); img[..., 3] = np.where(R > 1, 0, np.clip(Z, 0, 1))
    ax.imshow(img, extent=(-1, 1, -1, 1))
    ax.add_patch(plt.Circle((0, 0), 1, fill=False, color=GR, lw=0.8))
    ax.set_title(lab, fontsize=9); ax.axis('off'); ax.set_aspect('equal')
ax = fig.add_subplot(gs[0, 2])
rd = np.logspace(-1, 2, 200)
ex = []
for v in rd:
    k = (1-1j)*v
    if v < 25:
        ex.append((k/2 * J(0, k)/J(1, k)).real)
    else:
        ex.append(v/2 + 0.25)
ax.loglog(rd, ex, color=COB, lw=1.6, label=T('kesin (Bessel)', 'exact (Bessel)'))
ax.loglog(rd, rd/2, color=ACC, lw=1.2, ls='--', label=T('2πrδ yaklaşımı', '2πrδ approximation'))
ax.axhline(1, color=GR, lw=0.6, ls=':')
ax.set_xlabel('r/δ'); ax.set_ylabel(r'$R_{AC}/R_{DC}$'); ax.set_ylim(0.05, 60)
ax.legend(fontsize=8, frameon=False); ax.spines[['top', 'right']].set_visible(False)
fig.tight_layout()
save_mpl(fig, str(OUT / f"m1-12-deri{SUF}.svg"))

# 2) Anlık Poynting vektörü
z = np.linspace(0, 2, 600)
fig, axs = plt.subplots(1, 2, figsize=(7.2, 2.5), sharey=True)
for ax, th, lab in [(axs[0], 0, T('kayıpsız (θη = 0)', 'lossless (θη = 0)')), (axs[1], np.pi/4, T('iyi iletken benzeri (θη = 45°)', 'good-conductor-like (θη = 45°)'))]:
    S = np.cos(th) + np.cos(4*np.pi*z - th)
    ax.plot(z, S, color=COB, lw=1.5)
    ax.fill_between(z, S, 0, where=S < 0, color=ACC, alpha=0.5)
    ax.axhline(np.cos(th), color=GR, lw=0.8, ls='--')
    ax.axhline(0, color=GR, lw=0.5)
    ax.set_title(lab, fontsize=9); ax.set_xlabel(T('z / λ (t = 0 anı)', 'z / λ (at t = 0)'))
    ax.spines[['top', 'right']].set_visible(False)
axs[0].set_ylabel(T('Sz (bağıl)', 'Sz (relative)'))
axs[1].text(0.26, np.cos(np.pi/4)-0.2, T('ortalama', 'average'), color=GR, fontsize=8)
fig.tight_layout()
save_mpl(fig, str(OUT / f"m1-12-poynting{SUF}.svg"))

# 3) Faz yönü ve güç yönü
fig, axs = plt.subplots(1, 2, figsize=(6.4, 3.0))
t = np.linspace(0, 2*np.pi, 300)
for ax, (a, b), lab in [(axs[0], (1, 1), T('izotrop', 'isotropic')), (axs[1], (1.5, 0.8), T('anizotrop', 'anisotropic'))]:
    ax.plot(a*np.cos(t), b*np.sin(t), color=GR, lw=1.2)
    p = np.radians(40); P = np.array([a*np.cos(p), b*np.sin(p)])
    nrm = np.array([np.cos(p)/a, np.sin(p)/b]); nrm /= np.linalg.norm(nrm)
    ax.annotate('', xy=P, xytext=(0, 0), arrowprops=dict(arrowstyle='->', color=COB, lw=1.6))
    ax.annotate('', xy=P + 0.6*nrm, xytext=P, arrowprops=dict(arrowstyle='->', color=ACC, lw=1.6))
    ax.text(P[0]*0.45 + 0.05, P[1]*0.45 - 0.22, T('k (faz)', 'k (phase)'), color=COB, fontsize=9)
    ax.text(*(P + 0.62*nrm + np.array([0.05, 0.0])), T('S (güç)', 'S (power)'), color=ACC, fontsize=9)
    ax.set_title(lab, fontsize=9); ax.set_aspect('equal'); ax.axis('off')
    ax.set_xlim(-1.7, 2.2); ax.set_ylim(-1.2, 1.7)
fig.tight_layout()
save_mpl(fig, str(OUT / f"m1-12-yon{SUF}.svg"))
