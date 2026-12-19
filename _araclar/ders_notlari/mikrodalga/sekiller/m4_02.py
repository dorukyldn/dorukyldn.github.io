"""M4-02 şekilleri: Smith abağında empedanstan admitansa geçiş; ZY abağı."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/mikrodalga/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GR = '#888888'

from m4_01 import smith_grid, G, RS, XS

def dec(s): return s.replace('.', ',') if LANG == 'tr' else s
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.8, 3.3))
# 1) z = 0.2 + j0.4 -> y
z = 0.2 + 0.4j; y = 1/z
smith_grid(a1, lw=0.45, cr='#9a9a9a', cx='#c4c4c4')
gz, gy = G(z), G(y)
t = np.linspace(0, 2*np.pi, 300); R = abs(gz)
a1.plot(R*np.cos(t), R*np.sin(t), color='#111111', lw=1.0, ls='--')
a1.plot([gz.real, gy.real], [gz.imag, gy.imag], color='#111111', lw=1.0)
a1.plot(gz.real, gz.imag, 'o', color=COB, ms=6); a1.plot(gy.real, gy.imag, 'o', color=ACC, ms=6)
a1.text(gz.real - 0.02, gz.imag + 0.1, dec('z = 0.2 + j0.4'), fontsize=7.5, color=COB, ha='center')
a1.text(gy.real + 0.12, gy.imag - 0.16, dec('y = 1 − j2'), fontsize=7.5, color=ACC, ha='center')
a1.set_title(T('sabit VSWR çemberi, merkezden karşıya', 'constant-VSWR circle, across the centre'), fontsize=8)
a1.set_xlim(-1.2, 1.2); a1.set_ylim(-1.2, 1.2)

# 2) ZY abağı
t = np.linspace(0, 2*np.pi, 400)
a2.plot(np.cos(t), np.sin(t), color='#444444', lw=1.0)
for r in RS:
    x = np.concatenate([-np.logspace(3, -3, 300), [0], np.logspace(-3, 3, 300)])
    g = G(r + 1j*x); a2.plot(g.real, g.imag, color=COB, lw=0.45, alpha=0.8); a2.plot(-g.real, -g.imag, color=ACC, lw=0.45, alpha=0.8)
for xv in XS:
    rr = np.concatenate([[0], np.logspace(-3, 3, 400)])
    for s in (1, -1):
        g = G(rr + 1j*s*xv); a2.plot(g.real, g.imag, color=COB, lw=0.45, alpha=0.8); a2.plot(-g.real, -g.imag, color=ACC, lw=0.45, alpha=0.8)
a2.plot([-1, 1], [0, 0], color='#444444', lw=0.5)
z2 = 0.5 - 0.3j; g2 = G(z2)
a2.plot(g2.real, g2.imag, 'o', color='#111111', ms=6)
a2.text(g2.real + 0.08, g2.imag - 0.32, dec('z = 0.5 − j0.3\ny = 1.47 + j0.88'), fontsize=7.5, ha='left')
a2.text(-1.2, -1.25, T('mavi: empedans\nturuncu: admitans', 'blue: impedance\norange: admittance'), fontsize=7.5)
a2.set_title(T('ZY abağı (iki abak üst üste)', 'ZY chart (two charts overlaid)'), fontsize=8)
a2.set_aspect('equal'); a2.axis('off'); a2.set_xlim(-1.2, 1.2); a2.set_ylim(-1.35, 1.2)
fig.tight_layout()
save_mpl(fig, str(OUT / f"m4-02-admitans{SUF}.svg"))
