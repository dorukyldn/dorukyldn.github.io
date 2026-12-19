"""M1-15 şekilleri: dielektrik levhada çoklu yansıma (Fabry–Perot), yansıma önleyici katman, Bragg yığını."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/mikrodalga/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GR = '#888888'
D = (lambda s: s.replace('.', ',')) if LANG == 'tr' else (lambda s: s)

def stack(ns, ds, lam, n0=1.0, nsub=1.0):
    M = np.eye(2, dtype=complex)
    for n, d in zip(ns, ds):
        ph = 2*np.pi*n*d/lam
        M = M @ np.array([[np.cos(ph), 1j*np.sin(ph)/n], [1j*n*np.sin(ph), np.cos(ph)]])
    B, C = M @ np.array([1, nsub])
    return (n0*B - C)/(n0*B + C)

# 1) Levha: |r|² ve |t|² — zayıf ve güçlü yansıma
psi = np.linspace(0, 3*np.pi, 900)
fig, axs = plt.subplots(1, 2, figsize=(7.2, 2.6), sharey=True)
for ax, r12 in zip(axs, [0.2, 0.9]):
    r23 = -r12
    num = r12 + r23*np.exp(-2j*psi); den = 1 + r12*r23*np.exp(-2j*psi)
    R = np.abs(num/den)**2
    ax.plot(psi/np.pi, R, color=COB, lw=1.6, label='|r|²')
    ax.plot(psi/np.pi, 1-R, color=ACC, lw=1.4, ls='--', label='|t|²')
    ax.set_title(D(f'r₁₂ = {r12:g}  ({"zayıf" if r12 < 0.5 else "güçlü"} yansıma)') if LANG == 'tr' else f'r₁₂ = {r12:g}  ({"weak" if r12 < 0.5 else "strong"} reflection)', fontsize=9)
    ax.set_xlabel(T('ψ / π  (ψ = k₀ n₂ d)', 'ψ / π  (ψ = k₀ n₂ d)')); ax.set_ylim(0, 1.05)
    ax.spines[['top', 'right']].set_visible(False)
axs[0].legend(fontsize=8, frameon=False, loc='center right')
fig.tight_layout()
save_mpl(fig, str(OUT / f"m1-15-levha{SUF}.svg"))

# 2) Yansıma önleyici katman
lam = np.linspace(350e-9, 800e-9, 400)
fig, ax = plt.subplots(figsize=(5.8, 2.6))
ng = 1.52
Rb = np.array([abs(stack([], [], l, 1, ng))**2 for l in lam])
for n2, lab, col, ls in [(np.sqrt(ng), T('ideal: n = √1,52 = 1,233', 'ideal: n = √1.52 = 1.233'), COB, '-'),
                         (1.38, T('gerçek malzeme: n = 1,38', 'real material: n = 1.38'), ACC, '--')]:
    d = 500e-9/(4*n2)
    R = np.array([abs(stack([n2], [d], l, 1, ng))**2 for l in lam])
    ax.plot(lam*1e9, R*100, color=col, lw=1.6, ls=ls, label=lab)
ax.plot(lam*1e9, Rb*100, color=GR, lw=1.2, label=T('kaplamasız cam (n = 1,52)', 'bare glass (n = 1.52)'))
ax.axvline(500, color=GR, lw=0.5, ls=':')
ax.set_xlabel(T('dalga boyu (nm)', 'wavelength (nm)')); ax.set_ylabel(T('yansıyan güç (%)', 'reflected power (%)'))
ax.set_ylim(0, 7.2); ax.legend(fontsize=8, frameon=False, loc='upper right')
ax.spines[['top', 'right']].set_visible(False)
save_mpl(fig, str(OUT / f"m1-15-ar{SUF}.svg"))

# 3) Bragg yığını
nH, nL = 2.3, 1.38; l0 = 1.0
g = np.linspace(0.3, 1.7, 700)  # f / f0
fig, ax = plt.subplots(figsize=(5.8, 2.6))
for N, col in [(3, GR), (6, ACC), (12, COB)]:
    ns = [nH, nL]*N; ds = [l0/(4*nH), l0/(4*nL)]*N
    Tdb = [10*np.log10(max(1 - abs(stack(ns, ds, l0/x, 1, 1.52))**2, 1e-12)) for x in g]
    ax.plot(g, Tdb, color=col, lw=1.4, label=T(f'{N} çift', f'{N} pairs'))
ax.set_xlabel(T('f / f₀ (katmanlar f₀\'da λ/4)', 'f / f₀ (layers are λ/4 at f₀)')); ax.set_ylabel(T('iletim (dB)', 'transmission (dB)'))
ax.set_ylim(-60, 2); ax.legend(fontsize=8, frameon=False, loc='lower left')
ax.spines[['top', 'right']].set_visible(False)
save_mpl(fig, str(OUT / f"m1-15-bragg{SUF}.svg"))
