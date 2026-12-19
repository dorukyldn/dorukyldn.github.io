"""M5-01 şekilleri: dalga kılavuzu kesitleri galerisi; kayıp karşılaştırması ve kesim altı sönüm."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/mikrodalga/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GR = '#888888'
import matplotlib.patches as P
import matplotlib.pyplot as plt

def dec(s): return s.replace('.', ',') if LANG == 'tr' else s
MET = '#9a9a9a'; DIE = '#bcd0ff'

fig, axs = plt.subplots(2, 4, figsize=(6.8, 3.6))
def box(ax, title, info):
    ax.set_xlim(-1.2, 1.2); ax.set_ylim(-1.0, 1.0); ax.set_aspect('equal'); ax.axis('off')
    ax.set_title(title, fontsize=7.8); ax.text(0, -1.22, info, ha='center', va='top', fontsize=6.6, color=GR)
def rect(ax, x, y, w, h, c, **k): ax.add_patch(P.Rectangle((x, y), w, h, fc=c, ec='#555555', lw=0.6, **k))
def circ(ax, r, c, x=0, y=0): ax.add_patch(P.Circle((x, y), r, fc=c, ec='#555555', lw=0.6))

a = axs[0, 0]; rect(a, -1.0, -0.55, 2.0, 1.1, MET); rect(a, -0.88, -0.43, 1.76, 0.86, 'none')
a.patches[-1].set_facecolor('#fefefe')
box(a, T('dikdörtgen kılavuz', 'rectangular guide'), T('1 iletken · TEM yok', '1 conductor · no TEM'))
a = axs[0, 1]; circ(a, 0.25, MET); box(a, T('tek tel', 'single wire'), T('1 iletken · TL değil', '1 conductor · not a TL'))
a = axs[0, 2]; circ(a, 0.9, MET); circ(a, 0.8, DIE); circ(a, 0.22, MET)
box(a, T('koaksiyel', 'coax'), T('2 iletken · TEM', '2 conductors · TEM'))
a = axs[0, 3]; circ(a, 0.85, '#e8eeff'); circ(a, 0.3, DIE)
box(a, T('optik fiber', 'optical fibre'), T('0 iletken · hibrit kip', '0 conductors · hybrid modes'))
a = axs[1, 0]; rect(a, -1.1, -0.6, 2.2, 0.1, MET); rect(a, -1.1, -0.5, 2.2, 0.6, DIE); rect(a, -0.3, 0.1, 0.6, 0.1, MET)
box(a, T('mikroşerit', 'microstrip'), T('2 iletken · yarı-TEM', '2 conductors · quasi-TEM'))
a = axs[1, 1]; rect(a, -1.1, -0.7, 2.2, 0.1, MET); rect(a, -1.1, -0.6, 2.2, 1.2, DIE); rect(a, -1.1, 0.6, 2.2, 0.1, MET); rect(a, -0.3, -0.05, 0.6, 0.1, MET)
box(a, T('şerit hat', 'stripline'), T('2 iletken · TEM', '2 conductors · TEM'))
a = axs[1, 2]; rect(a, -1.1, -0.5, 2.2, 0.6, DIE); rect(a, -1.1, 0.1, 0.95, 0.1, MET); rect(a, 0.15, 0.1, 0.95, 0.1, MET)
box(a, T('yarık hat', 'slot line'), T('2 iletken · TEM değil', '2 conductors · non-TEM'))
a = axs[1, 3]; rect(a, -1.1, -0.5, 2.2, 0.6, DIE); rect(a, -1.1, 0.1, 0.75, 0.1, MET); rect(a, -0.2, 0.1, 0.4, 0.1, MET); rect(a, 0.35, 0.1, 0.75, 0.1, MET)
box(a, T('eş düzlemli (CPW)', 'coplanar (CPW)'), T('3 iletken · yarı-TEM', '3 conductors · quasi-TEM'))
fig.tight_layout(h_pad=1.6)
save_mpl(fig, str(OUT / f"m5-01-kesitler{SUF}.svg"))

# ---- kayıp ve kesim altı sönüm
c = 299792458; mu = 4e-7*np.pi; eta = 376.73; s = 5.8e7; a_, b_ = 22.86e-3, 10.16e-3
fc = c/2/a_
fig, (p1, p2) = plt.subplots(1, 2, figsize=(6.8, 2.9))
f = np.linspace(1e9, 40e9, 400); k0 = 2*np.pi*f/c; Rs = np.sqrt(np.pi*f*mu/s)
er, tand, W, ee, Z = 3.66, 0.0037, 1.1209e-3, 2.854, 50.0
ms = (Rs/(Z*W) + k0*er*(ee-1)*tand/(2*np.sqrt(ee)*(er-1)))*8.686
p1.semilogy(f/1e9, ms, color=ACC, lw=1.6, label=T('50 Ω mikroşerit (0,508 mm, εr 3,66)', '50 Ω microstrip (0.508 mm, εr 3.66)'))
fw = np.linspace(fc*1.03, 15e9, 300); k = 2*np.pi*fw/c; be = np.sqrt(k**2 - (np.pi/a_)**2); Rw = np.sqrt(np.pi*fw*mu/s)
aw = Rw/(a_**3*b_*be*k*eta)*(2*b_*np.pi**2 + a_**3*k**2)*8.686
p1.semilogy(fw/1e9, aw, color=COB, lw=1.6, label=T('WR-90 bakır, TE₁₀', 'WR-90 copper, TE₁₀'))
p1.axvspan(8.2, 12.4, color=COB, alpha=0.08)
p1.set_xlabel(T('frekans (GHz)', 'frequency (GHz)'), fontsize=8); p1.set_ylabel(T('kayıp (dB/m)', 'loss (dB/m)'), fontsize=8)
p1.tick_params(labelsize=7); p1.legend(fontsize=6.5, frameon=False, loc='center right'); p1.set_xlim(0, 40); p1.set_ylim(0.05, 50)
p1.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, p: dec(f'{v:g}')))
p1.set_title(T('iletim hattı ve metal boru kaybı', 'transmission line vs metal pipe loss'), fontsize=8.5)
fe = np.linspace(0.5e9, fc*0.995, 300); ae = np.sqrt((np.pi/a_)**2 - (2*np.pi*fe/c)**2)*8.686/100
p2.plot(fe/1e9, ae, color=COB, lw=1.6)
p2.axvline(fc/1e9, color=GR, ls='--', lw=0.8); p2.text(fc/1e9 - 0.15, 9.6, dec(f'f_c = {fc/1e9:.2f} GHz'), ha='right', fontsize=7, color=GR)
p2.set_xlabel(T('frekans (GHz)', 'frequency (GHz)'), fontsize=8); p2.set_ylabel(T('sönüm (dB/cm)', 'attenuation (dB/cm)'), fontsize=8)
p2.tick_params(labelsize=7); p2.set_xlim(0, 7.5); p2.set_ylim(0, 12)
p2.xaxis.set_major_formatter(plt.FuncFormatter(lambda v, p: dec(f'{v:g}')))
p2.set_title(T('WR-90 kesim altında TE₁₀ sönümü', 'WR-90 TE₁₀ decay below cutoff'), fontsize=8.5)
fig.tight_layout()
save_mpl(fig, str(OUT / f"m5-01-kayip{SUF}.svg"))
