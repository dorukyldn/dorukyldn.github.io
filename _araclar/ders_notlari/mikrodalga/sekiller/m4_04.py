"""M4-04 şekilleri: Smith abağında seri ve paralel eleman ekleme; örnek devrenin yolu."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/mikrodalga/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GR = '#888888'

from m4_01 import G, RS, XS

def dec(s): return s.replace('.', ',') if LANG == 'tr' else s

def zy_grid(ax):
    t = np.linspace(0, 2*np.pi, 400)
    ax.plot(np.cos(t), np.sin(t), color='#444444', lw=1.0)
    for r in RS:
        x = np.concatenate([-np.logspace(3, -3, 300), [0], np.logspace(-3, 3, 300)])
        g = G(r + 1j*x); ax.plot(g.real, g.imag, color='#9a9a9a', lw=0.45); ax.plot(-g.real, -g.imag, color='#cfcfcf', lw=0.45)
    for xv in XS:
        rr = np.concatenate([[0], np.logspace(-3, 3, 400)])
        for s in (1, -1):
            g = G(rr + 1j*s*xv); ax.plot(g.real, g.imag, color='#9a9a9a', lw=0.45); ax.plot(-g.real, -g.imag, color='#cfcfcf', lw=0.45)
    ax.plot([-1, 1], [0, 0], color='#9a9a9a', lw=0.45)
    ax.set_aspect('equal'); ax.axis('off')

def arrowpath(ax, zs, c):
    g = G(np.asarray(zs)); ax.plot(g.real, g.imag, color=c, lw=2.2)
    ax.annotate('', xy=(g[-1].real, g[-1].imag), xytext=(g[-8].real, g[-8].imag),
                arrowprops=dict(arrowstyle='-|>', color=c, lw=1.6, mutation_scale=12))

fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.8, 3.4))
# 1) örnek: R = 1, seri L = j1, paralel C: y_C = j1.5
zy_grid(a1)
x = np.linspace(0, 1, 120); arrowpath(a1, 1 + 1j*x, COB)                    # seri L: r = 1 çemberi
b = np.linspace(0, 1.5, 160); arrowpath(a1, 1/(0.5 - 0.5j + 1j*b), ACC)       # paralel C: g = 0.5 çemberi
for z, lb, o in [(1, 'z = 1', (0.02, 0.06)), (1 + 1j, 'z = 1 + j1', (0.04, 0.04)), (0.4 - 0.8j, dec('z = 0.4 − j0.8'), (0.03, -0.1))]:
    g = G(z); a1.plot(g.real, g.imag, 'o', color='#111111', ms=4.5); a1.text(g.real + o[0], g.imag + o[1], lb, fontsize=7.5)
a1.text(-0.22, 0.32, T('seri L', 'series L'), color=COB, fontsize=7.5)
a1.text(-0.5, -0.25, T('paralel C\n(sabit g = 0,5)', 'shunt C\n(constant g = 0.5)'), color=ACC, fontsize=7.5)
a1.set_xlim(-1.15, 1.25); a1.set_ylim(-1.15, 1.15)
a1.set_title(T('örnek: R + jωL, paralel C', 'example: R + jωL, shunt C'), fontsize=8.5)

# 2) dört hareket yönü
zy_grid(a2)
z0 = 1.0
arrowpath(a2, 1 + 1j*np.linspace(0, 1.2, 100), COB)
arrowpath(a2, 1 - 1j*np.linspace(0, 1.2, 100), COB)
arrowpath(a2, 1/(1 + 1j*np.linspace(0, 1.2, 100)), ACC)
arrowpath(a2, 1/(1 - 1j*np.linspace(0, 1.2, 100)), ACC)
a2.text(0.45, 0.72, T('seri L', 'series L'), color=COB, fontsize=7.5)
a2.text(0.45, -0.8, T('seri C', 'series C'), color=COB, fontsize=7.5)
a2.text(-0.95, -0.55, T('paralel C', 'shunt C'), color=ACC, fontsize=7.5)
a2.text(-0.95, 0.5, T('paralel L', 'shunt L'), color=ACC, fontsize=7.5)
a2.plot(0, 0, 'o', color='#111111', ms=4.5)
a2.set_xlim(-1.15, 1.25); a2.set_ylim(-1.15, 1.15)
a2.set_title(T('z = 1\'den başlayan dört hareket', 'four moves starting at z = 1'), fontsize=8.5)
fig.tight_layout()
save_mpl(fig, str(OUT / f"m4-04-elemanlar{SUF}.svg"))
