"""M4-01 şekilleri: z düzleminden Γ düzlemine iki doğrusal dönüşüm; Smith abağı ve örnek noktalar."""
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
G = lambda z: (z - 1)/(z + 1)
RS = [0, 0.2, 0.5, 1, 2, 5]
XS = [0.2, 0.5, 1, 2, 5]

def smith_grid(ax, lw=0.6, cr=None, cx=None):
    cr = cr or COB; cx = cx or ACC
    t = np.linspace(0, 2*np.pi, 400)
    ax.plot(np.cos(t), np.sin(t), color='#444444', lw=1.0)
    for r in RS:
        x = np.concatenate([-np.logspace(3, -3, 300), [0], np.logspace(-3, 3, 300)])
        g = G(r + 1j*x); ax.plot(g.real, g.imag, color=cr, lw=lw, alpha=0.8)
    for xv in XS:
        rr = np.concatenate([[0], np.logspace(-3, 3, 400)])
        for s in (1, -1):
            g = G(rr + 1j*s*xv); ax.plot(g.real, g.imag, color=cx, lw=lw, alpha=0.8)
    ax.plot([-1, 1], [0, 0], color=cx, lw=lw, alpha=0.8)
    ax.set_aspect('equal'); ax.axis('off')

# 1) z düzlemi ve Γ düzlemi
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.8, 3.2))
for r in RS:
    a1.plot([r, r], [-5.5, 5.5], color=COB, lw=0.8, alpha=0.8)
for xv in XS:
    for s in (1, -1):
        a1.plot([0, 5.6], [s*xv, s*xv], color=ACC, lw=0.8, alpha=0.8)
a1.plot([0, 5.6], [0, 0], color=ACC, lw=0.8, alpha=0.8)
a1.axvspan(0, 5.6, color=COB, alpha=0.05, lw=0)
a1.set_xlim(-0.4, 5.6); a1.set_ylim(-5.5, 5.5)
a1.axvline(0, color='#444444', lw=1.0)
a1.set_xlabel('r = Re{z}'); a1.set_ylabel('x = Im{z}')
a1.set_title(T('normalize empedans düzlemi (r ≥ 0)', 'normalised impedance plane (r ≥ 0)'), fontsize=8.5)
a1.spines[['top', 'right']].set_visible(False)
a1.text(3.5, 3.5, T('endüktif', 'inductive'), fontsize=7.5, ha='center'); a1.text(3.5, -3.7, T('kapasitif', 'capacitive'), fontsize=7.5, ha='center')
smith_grid(a2)
a2.set_title(r'$\Gamma = (z - 1)/(z + 1)$', fontsize=9)
for r in [0.2, 0.5, 1, 2, 5]:
    g = G(r); a2.text(g.real + 0.01, 0.03, dec(f'{r:g}'), fontsize=6.5, color=COB)
for xv in [0.5, 1, 2]:
    g = G(1j*xv); a2.text(g.real*1.08, g.imag*1.08, dec(f'+j{xv:g}'), fontsize=6.5, color=ACC, ha='center', va='center')
    a2.text(g.real*1.08, -g.imag*1.1, dec(f'−j{xv:g}'), fontsize=6.5, color=ACC, ha='center', va='center')
a2.text(-1.08, 0, '0', fontsize=7, ha='right', va='center'); a2.text(1.04, 0, '∞', fontsize=8, va='center')
a2.set_xlim(-1.25, 1.2); a2.set_ylim(-1.2, 1.2)
fig.tight_layout()
save_mpl(fig, str(OUT / f"m4-01-donusum{SUF}.svg"))

# 2) Örnek noktalar
pts = [(1, 'z = 1'), (0, T('kısa devre', 'short')), (1e9, T('açık devre', 'open')), (1 + 1j, 'z = 1 + j1'),
       (1 - 1j, 'z = 1 − j1'), (0.5, dec('z = 0.5')), (2, 'z = 2'), (1j, 'z = j1')]
fig, ax = plt.subplots(figsize=(4.6, 4.2))
smith_grid(ax, lw=0.45)
offs = {0: (-0.04, 0.08, 'right'), 1e9: (0.04, 0.09, 'left'), 1: (0.03, 0.07, 'left'), 0.5: (0, -0.12, 'center'), 2: (0, -0.12, 'center')}
for z, lb in pts:
    g = G(z); ax.plot(g.real, g.imag, 'o', color='#111111', ms=4.5)
    dx, dy, ha = offs.get(z, (0.06, 0.04, 'left'))
    ax.text(g.real + dx, g.imag + dy, lb, fontsize=7.5, ha=ha)
t = np.linspace(0, 2*np.pi, 200)
ax.plot(0.2*np.cos(t), 0.2*np.sin(t), color=GR, lw=0.9, ls='--')
ax.text(-0.62, -0.32, dec('∣Γ∣ = 0.2'), fontsize=7, color=GR)
ax.set_xlim(-1.25, 1.45); ax.set_ylim(-1.15, 1.15)
save_mpl(fig, str(OUT / f"m4-01-noktalar{SUF}.svg"))
