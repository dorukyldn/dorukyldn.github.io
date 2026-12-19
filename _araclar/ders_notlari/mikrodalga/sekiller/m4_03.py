"""M4-03 şekilleri: Smith abağında VSWR çemberi ve radyal ölçek çubukları."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/mikrodalga/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GR = '#888888'

from m4_01 import smith_grid, G

def dec(s): return s.replace('.', ',') if LANG == 'tr' else s
fig = plt.figure(figsize=(4.8, 5.6))
ax = fig.add_axes([0.05, 0.30, 0.9, 0.68])
smith_grid(ax, lw=0.45, cr='#9a9a9a', cx='#c4c4c4')
t = np.linspace(0, 2*np.pi, 300)
for Z, c, lb, off in [(75 + 10j, COB, '75 + j10 Ω', (-0.02, 0.09)), (20 - 40j, ACC, '20 − j40 Ω', (0.05, -0.1))]:
    g = G(Z/50); R = abs(g); S = (1 + R)/(1 - R)
    ax.plot(R*np.cos(t), R*np.sin(t), color=c, lw=1.2, ls='--')
    ax.plot(g.real, g.imag, 'o', color=c, ms=6)
    ax.plot([R], [0], 's', color=c, ms=5); ax.plot([-R], [0], 's', color=c, ms=5, mfc='none')
    ax.text(g.real + off[0], g.imag + off[1], lb, fontsize=7.5, color=c)
    ax.text(R + 0.03, -0.14 if c == COB else 0.06, dec(f'r = {S:.2f} = VSWR'), fontsize=7, color=c)
ax.set_xlim(-1.15, 1.25); ax.set_ylim(-1.1, 1.1)

# radyal ölçek çubukları: abağın yarıçapı boyunca
bx = fig.add_axes([0.05, 0.04, 0.9, 0.22]); bx.axis('off')
x0, x1 = -1.15, 1.25
bx.set_xlim(x0, x1); bx.set_ylim(0, 3.2)
rows = [(2.6, 'VSWR', lambda a: (1 + a)/(1 - a), [1, 1.2, 1.5, 2, 3, 5, 10, 20]),
        (1.6, '∣Γ∣', lambda a: a, [0, 0.2, 0.4, 0.6, 0.8, 1.0]),
        (0.6, T('dönüş kaybı (dB)', 'return loss (dB)'), lambda a: -20*np.log10(a), [30, 20, 14, 10, 6, 3, 1])]
for y, name, f, ticks in rows:
    bx.plot([0, 1], [y, y], color='#444444', lw=0.8)
    bx.text(-0.05, y, name, ha='right', va='center', fontsize=7.5)
    for v in ticks:
        if name == 'VSWR': a = (v - 1)/(v + 1)
        elif name == '∣Γ∣': a = v
        else: a = 10**(-v/20)
        bx.plot([a, a], [y - 0.12, y + 0.12], color='#444444', lw=0.8)
        bx.text(a, y + 0.22, dec(f'{v:g}'), ha='center', fontsize=6.5)
for Z, c in [(75 + 10j, COB), (20 - 40j, ACC)]:
    R = abs(G(Z/50)); bx.plot([R, R], [0.3, 3.0], color=c, lw=1.0, ls='--', alpha=0.6)
bx.text(0, 0.05, T('merkez', 'centre'), ha='center', fontsize=6.5, color=GR); bx.text(1, 0.05, T('kenar', 'edge'), ha='center', fontsize=6.5, color=GR)
save_mpl(fig, str(OUT / f"m4-03-vswr{SUF}.svg"))
