"""M5-02 şekilleri: kip türü karar şeması; simetrik levha kılavuzda TE ve TM kipleri."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/mikrodalga/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GR = '#888888'
import matplotlib.pyplot as plt

def dec(s): return s.replace('.', ',') if LANG == 'tr' else s

# ---- 1) karar şeması
fig, ax = plt.subplots(figsize=(6.8, 3.0)); ax.set_xlim(0, 10); ax.set_ylim(0, 4.4); ax.axis('off')
def bx(x, y, s, c='#111111', fc='none', w=None):
    ax.text(x, y, s, ha='center', va='center', fontsize=7.4, color=c,
            bbox=dict(boxstyle='round,pad=0.35', fc=fc, ec=c, lw=0.8))
def ar(x0, y0, x1, y1, s=None):
    ax.annotate('', xy=(x1, y1), xytext=(x0, y0), arrowprops=dict(arrowstyle='-|>', color=GR, lw=0.9, mutation_scale=9))
    if s: ax.text((x0 + x1)/2 + 0.08, (y0 + y1)/2 + 0.05, s, fontsize=6.8, color=GR)
bx(5, 4.0, T('kılavuz: geometri + malzeme', 'guide: geometry + materials'))
bx(1.6, 2.8, T('≥ 2 iletken\nve homojen dolgu?', '≥ 2 conductors\nand homogeneous fill?'))
bx(5, 2.8, T('homojen dolgu\n(ya da düzgün yön)?', 'homogeneous fill\n(or uniform direction)?'))
bx(8.4, 2.8, T('tek düzgün yön\n(levha)?', 'one uniform direction\n(slab)?'))
ar(4.2, 3.85, 1.9, 3.15); ar(5, 3.75, 5, 3.2); ar(5.8, 3.85, 8.1, 3.15)
bx(1.6, 1.25, T('TEM\nE_z = H_z = 0\nβ = k, k_c = 0\n∇²Φ = 0 (Laplace)', 'TEM\nE_z = H_z = 0\nβ = k, k_c = 0\n∇²Φ = 0 (Laplace)'), COB)
bx(5, 1.25, T('TE ve TM\nTE: E_z = 0, H_z çöz\nTM: H_z = 0, E_z çöz', 'TE and TM\nTE: E_z = 0, solve H_z\nTM: H_z = 0, solve E_z'), COB)
bx(8.4, 1.25, T('levha TE / TM\n∂/∂y = 0\nE_y ya da H_y çöz', 'slab TE / TM\n∂/∂y = 0\nsolve E_y or H_y'), COB)
ar(1.6, 2.35, 1.6, 1.85, T('evet', 'yes')); ar(5, 2.35, 5, 1.85, T('evet', 'yes')); ar(8.4, 2.35, 8.4, 1.85, T('evet', 'yes'))
bx(5, 0.15, T('hiçbiri değilse: hibrit kip, altı bileşen; bilgisayarla çöz (mikroşerit, fiber)', 'none of these: hybrid mode, six components; solve by computer (microstrip, fibre)'), ACC)
fig.tight_layout()
save_mpl(fig, str(OUT / f"m5-02-karar{SUF}.svg"))

# ---- 2) levha kılavuz kipleri: n1 = 1.5, n2 = 1.0, d = 1.8 λ0 (bizim seçimimiz)
n1, n2, d = 1.5, 1.0, 1.8; k0 = 2*np.pi
def F(ne, m, tm):
    kx = k0*np.sqrt(n1**2 - ne**2); g = k0*np.sqrt(ne**2 - n2**2); r = (n2/n1)**2 if tm else 1
    return kx*d - m*np.pi - 2*np.arctan(g/(r*kx))
def solve(m, tm):
    lo, hi = n2 + 1e-12, n1 - 1e-12
    for _ in range(200):
        mid = (lo + hi)/2
        if F(lo, m, tm)*F(mid, m, tm) <= 0: hi = mid
        else: lo = mid
    return mid
def prof(ne, m, x):
    kx = k0*np.sqrt(n1**2 - ne**2); g = k0*np.sqrt(ne**2 - n2**2)
    f = np.cos if m % 2 == 0 else np.sin
    a = f(kx*d/2); y = np.where(np.abs(x) <= d/2, f(kx*x), np.sign(x)**m*a*np.exp(-g*(np.abs(x) - d/2)))
    return y/np.max(np.abs(y))
x = np.linspace(-2.2, 2.2, 800)
fig, axs = plt.subplots(1, 2, figsize=(6.8, 3.0), sharey=True)
for ax, tm, nm in ((axs[0], 0, 'TE'), (axs[1], 1, 'TM')):
    ax.axvspan(-d/2, d/2, color=COB, alpha=0.08)
    for m in range(4):
        ne = solve(m, tm); y = prof(ne, m, x)
        ax.plot(x, 0.42*y + 3 - m*1.0, color=COB if m % 2 == 0 else ACC, lw=1.4)
        ax.text(2.25, 3 - m*1.0, dec(f'{nm}{m}  n_eff = {ne:.4f}'), fontsize=6.8, va='center')
    ax.set_xlabel(T('x / λ₀', 'x / λ₀'), fontsize=8); ax.set_yticks([]); ax.tick_params(labelsize=7)
    ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda v, p: dec(f'{v:g}')))
    ax.set_title(T(f'{nm} kipleri ({"E_y" if tm == 0 else "H_y"})', f'{nm} modes ({"E_y" if tm == 0 else "H_y"})'), fontsize=8.5)
    ax.set_xlim(-2.2, 4.6)
fig.tight_layout()
save_mpl(fig, str(OUT / f"m5-02-levha{SUF}.svg"))
