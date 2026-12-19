"""M4-06 şekilleri: L ağı ve tek saplamalı uydurma abakta; bant genişliği karşılaştırması."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/mikrodalga/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GR = '#888888'

from m4_01 import G
from m4_04 import zy_grid, arrowpath
import matplotlib.pyplot as plt

def dec(s): return s.replace('.', ',') if LANG == 'tr' else s
def dot(ax, z, lb, o, c='#111111'):
    g = G(z); ax.plot(g.real, g.imag, 'o', color=c, ms=4.5); ax.text(g.real + o[0], g.imag + o[1], lb, fontsize=7.2)

# ---- şekil 1: abakta yollar
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.8, 3.5))
zy_grid(a1)
zL = 2 - 1j; yL = 1/zL
for s, c in ((1, COB), (-1, ACC)):
    b = s*np.sqrt(0.24) - 0.2   # 0.29 / -0.69
    bb = np.linspace(0, b, 150); arrowpath(a1, 1/(yL + 1j*bb), c)
    zm = 1/(yL + 1j*b); xx = np.linspace(zm.imag, 0, 150); arrowpath(a1, 1 + 1j*xx, c)
dot(a1, zL, dec('z_L = 2 − j1'), (0.03, -0.12))
dot(a1, 1 - 1.2247j, dec('1 − j1.22'), (-0.35, -0.14), COB)
dot(a1, 1 + 1.2247j, dec('1 + j1.22'), (-0.3, 0.07), ACC)
a1.text(-1.1, -1.08, T('mavi: paralel C + seri L', 'blue: shunt C + series L'), color=COB, fontsize=7)
a1.text(-1.1, 1.0, T('turuncu: paralel L + seri C', 'orange: shunt L + series C'), color=ACC, fontsize=7)
a1.set_xlim(-1.15, 1.2); a1.set_ylim(-1.15, 1.15)
a1.set_title(T('L ağı: 200 − j100 Ω → 100 Ω', 'L network: 200 − j100 Ω → 100 Ω'), fontsize=8.5)

zy_grid(a2)
z = (27.5 + 35j)/50; Gz = G(z); m = abs(Gz)
t = np.linspace(0, 2*np.pi, 300); a2.plot(m*np.cos(t), m*np.sin(t), '--', color=GR, lw=0.9)
dA = 0.30240; ph = np.linspace(0, dA, 200)
g = Gz*np.exp(-4j*np.pi*ph); a2.plot(g.real, g.imag, color=COB, lw=2.2)
a2.annotate('', xy=(g[-1].real, g[-1].imag), xytext=(g[-8].real, g[-8].imag), arrowprops=dict(arrowstyle='-|>', color=COB, lw=1.6, mutation_scale=12))
yA = 1 + 1.1221j; bb = np.linspace(0, -1.1221, 150); arrowpath(a2, 1/(yA + 1j*bb), ACC)
dot(a2, z, dec('z_L = 0.55 + j0.70'), (0.04, 0.05))
dot(a2, 1/yA, dec('A: y = 1 + j1.12'), (0.04, -0.13))
a2.plot(0, 0, 'o', color='#111111', ms=4.5)
a2.text(-1.1, 1.0, T('mavi: hatta 0,302λ', 'blue: 0.302λ along the line'), color=COB, fontsize=7)
a2.text(-1.1, -1.08, T('turuncu: saplama −j1,12', 'orange: stub −j1.12'), color=ACC, fontsize=7)
a2.set_xlim(-1.15, 1.2); a2.set_ylim(-1.15, 1.15)
a2.set_title(T('tek saplama: 27,5 + j35 Ω → 50 Ω', 'single stub: 27.5 + j35 Ω → 50 Ω'), fontsize=8.5)
fig.tight_layout()
save_mpl(fig, str(OUT / f"m4-06-yollar{SUF}.svg"))

# ---- şekil 2: bant genişliği (yükler seri RC / seri RL modeli: VARSAYIM)
F = np.linspace(0.6, 1.4, 801)
def rl(zin, z0): g = abs((zin - z0)/(zin + z0)); return -20*np.log10(np.maximum(g, 1e-6))
f0 = 500e6; w = 2*np.pi*f0*F
CL = 1/(2*np.pi*f0*100); ZLn = 200 + 1/(1j*w*CL)
c1 = 0.92277e-12; l1 = 38.985e-9; l2 = 46.139e-9; c2 = 2.599e-12
Z1 = 1j*w*l1 + 1/(1j*w*c1 + 1/ZLn)
Z2 = 1/(1j*w*c2) + 1/(1/(1j*w*l2) + 1/ZLn)
f0s = 100e6; w2 = 2*np.pi*f0s*F; Ls = 35/(2*np.pi*f0s); ZLs = 27.5 + 1j*w2*Ls
def stub(d, l):
    bd = 2*np.pi*d*F; t = np.tan(bd); Zd = 50*(ZLs + 1j*50*t)/(50 + 1j*ZLs*t)
    Ys = 1/(1j*50*np.tan(2*np.pi*l*F)); return 1/(1/Zd + Ys)
ZA = stub(0.30240, 0.11585); ZB = stub(0.47102, 0.38415)
fig, ax = plt.subplots(figsize=(6.0, 3.0))
for Z, z0, c, ls, lb in ((Z1, 100, COB, '-', T('L ağı 1 (paralel C + seri L)', 'L net 1 (shunt C + series L)')),
                         (Z2, 100, ACC, '-', T('L ağı 2 (paralel L + seri C)', 'L net 2 (shunt L + series C)')),
                         (ZA, 50, COB, '--', T('saplama A (d = 0,302λ, ℓ = 0,116λ)', 'stub A (d = 0.302λ, ℓ = 0.116λ)')),
                         (ZB, 50, ACC, '--', T('saplama B (d = 0,471λ, ℓ = 0,384λ)', 'stub B (d = 0.471λ, ℓ = 0.384λ)'))):
    ax.plot(F, rl(Z, z0), color=c, ls=ls, lw=1.5, label=lb)
ax.axhline(10, color=GR, lw=0.7, ls=':'); ax.text(0.61, 10.8, T('10 dB', '10 dB'), fontsize=7, color=GR)
ax.set_ylim(0, 40); ax.set_xlim(0.6, 1.4)
ax.set_xlabel(T('normalize frekans f/f₀', 'normalised frequency f/f₀'), fontsize=8)
ax.set_ylabel(T('geri dönüş kaybı (dB)', 'return loss (dB)'), fontsize=8)
ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda v, p: dec(f'{v:.1f}')))
ax.tick_params(labelsize=7); ax.legend(fontsize=6.8, frameon=False, loc='upper right')
fig.tight_layout()
save_mpl(fig, str(OUT / f"m4-06-bant{SUF}.svg"))
if LANG == 'tr':
    for nm, Z, z0 in (('L1', Z1, 100), ('L2', Z2, 100), ('A', ZA, 50), ('B', ZB, 50)):
        r = rl(Z, z0); ok = F[r >= 10]; print(nm, 'RL>=10dB', ok.min(), ok.max(), 'bw%', 100*(ok.max()-ok.min()))
