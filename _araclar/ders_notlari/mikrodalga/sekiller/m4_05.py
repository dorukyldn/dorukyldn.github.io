"""M4-05 şekilleri: Smith abağında hat boyunca empedans dönüşümü; r ve x hat boyunca."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/mikrodalga/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GR = '#888888'

from m4_01 import G, smith_grid

def dec(s): return s.replace('.', ',') if LANG == 'tr' else s

zL = 1 + 0.5j; GL = G(zL)
def zin(l): t = np.tan(2*np.pi*l); return (zL + 1j*t)/(1 + 1j*zL*t)

fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.8, 3.3), gridspec_kw=dict(width_ratios=[1, 1.15]))
smith_grid(a1, lw=0.45, cr='#9a9a9a', cx='#bdbdbd')
t = np.linspace(0, 2*np.pi, 300); m = abs(GL)
a1.plot(m*np.cos(t), m*np.sin(t), '--', color=GR, lw=0.9)
l = np.linspace(0, 0.17, 150); g = GL*np.exp(-4j*np.pi*l)
a1.plot(g.real, g.imag, color=COB, lw=2.2)
a1.annotate('', xy=(g[-1].real, g[-1].imag), xytext=(g[-8].real, g[-8].imag),
            arrowprops=dict(arrowstyle='-|>', color=COB, lw=1.6, mutation_scale=12))
for gg in (GL, g[-1]):
    a1.plot([0, 1.08*np.cos(np.angle(gg))], [0, 1.08*np.sin(np.angle(gg))], color=ACC, lw=0.8)
a1.plot(GL.real, GL.imag, 'o', color='#111111', ms=4.5); a1.plot(g[-1].real, g[-1].imag, 'o', color='#111111', ms=4.5)
a1.text(GL.real + 0.06, GL.imag + 0.04, dec('z_L = 1 + j0.5'), fontsize=7.5)
a1.text(g[-1].real + 0.03, g[-1].imag - 0.13, dec('z_in = 1.30 − j0.49'), fontsize=7.5)
a1.text(0.15, 1.12, dec('0.145λ'), color=ACC, fontsize=7.5)
a1.text(0.05, -1.2, dec('0.315λ'), color=ACC, fontsize=7.5)
a1.text(-1.0, 0.5, T('0,17λ\nsaat yönünde\n(kaynağa doğru)', '0.17λ\nclockwise\n(toward source)'), color=COB, fontsize=7.2)
a1.set_xlim(-1.15, 1.2); a1.set_ylim(-1.3, 1.25)
a1.set_title(T('yük noktasından 0,17λ dönüş', 'rotating 0.17λ from the load'), fontsize=8.5)

L = np.linspace(0, 0.7, 700); Z = zin(L)
a2.plot(L, Z.real, color=COB, lw=1.6, label=T('r (direnç)', 'r (resistance)'))
a2.plot(L, Z.imag, color=ACC, lw=1.6, label=T('x (reaktans)', 'x (reactance)'))
a2.axhline(0, color=GR, lw=0.6)
for lv in (0.17, 0.67):
    a2.axvline(lv, color=GR, lw=0.7, ls=':'); zz = zin(lv)
    a2.plot([lv, lv], [zz.real, zz.imag], 'o', color='#111111', ms=3.5)
a2.axvline(0.5, color=GR, lw=0.6, ls='--')
a2.text(0.51, -0.3, T('λ/2: tekrar', 'λ/2: repeats'), fontsize=7, color=GR)
a2.set_xlabel(T('yükten uzaklık ℓ/λ', 'distance from load ℓ/λ'), fontsize=8)
a2.set_ylabel(T('normalize empedans', 'normalised impedance'), fontsize=8)
a2.xaxis.set_major_formatter(plt.FuncFormatter(lambda v, p: dec(f'{v:.1f}')))
a2.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, p: dec(f'{v:.1f}')))
a2.tick_params(labelsize=7); a2.set_ylim(-0.6, 1.8); a2.set_xlim(0, 0.7)
a2.legend(fontsize=7, loc='center', bbox_to_anchor=(0.45, 0.4), frameon=False)
a2.set_title(T('hat boyunca z_in = r + jx', 'z_in = r + jx along the line'), fontsize=8.5)
fig.tight_layout()
save_mpl(fig, str(OUT / f"m4-05-donusum{SUF}.svg"))
