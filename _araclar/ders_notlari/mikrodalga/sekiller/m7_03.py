"""M7-03 şekilleri: dikdörtgen kovukta TE101/TE102 alanı; kip haritası (rezonans frekansı – boy d)."""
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
import schemdraw, schemdraw.elements as elm
from matplotlib.ticker import FuncFormatter
def dec(v, p=None):
    s = f'{v:g}'; return s.replace('.', ',') if LANG == 'tr' else s
FMT = FuncFormatter(dec)
c0 = 2.998e8; a = 4.755e-2; b = 2.215e-2; er = 2.25

# ---- 1) TE101 ve TE102: |E_y| üstten (x–z) görünüm
fig, axs = plt.subplots(1, 2, figsize=(6.2, 2.5))
for ax, l, d in ((axs[0], 1, 2.2027e-2), (axs[1], 2, 4.4054e-2)):
    x = np.linspace(0, a, 120); z = np.linspace(0, d, 120); X, Z = np.meshgrid(x, z)
    E = np.abs(np.sin(np.pi*X/a)*np.sin(l*np.pi*Z/d))
    ax.imshow(E, extent=[0, a*100, 0, d*100], origin='lower', cmap='Blues', aspect='equal')
    ax.set_title(f'TE$_{{10{l}}}$, d = ' + dec(round(d*100, 2)) + ' cm', fontsize=8.5)
    ax.set_xlabel('x (cm)', fontsize=8); ax.set_ylabel('z (cm)', fontsize=8)
    ax.tick_params(labelsize=7); ax.xaxis.set_major_formatter(FMT); ax.yaxis.set_major_formatter(FMT)
fig.text(0.5, 0.01, T('renk: $|E_y|$ (üstten görünüm); duvarlarda teğet E sıfır', 'colour: $|E_y|$ (top view); tangential E is zero on the walls'), ha='center', fontsize=7.5, color='#333333')
fig.tight_layout(rect=(0, 0.05, 1, 1))
save_mpl(fig, str(OUT / f"m7-03-alan{SUF}.svg"))

# ---- 2) Kip haritası: f_mnl, d'ye göre
d = np.linspace(1.5e-2, 6e-2, 400)
def fr(m, n, l, d):
    return c0/(2*np.pi*np.sqrt(er))*np.sqrt((m*np.pi/a)**2 + (n*np.pi/b)**2 + (l*np.pi/d)**2)
kipler = [('TE$_{101}$', (1, 0, 1), COB, '-'), ('TE$_{102}$', (1, 0, 2), COB, '--'),
          ('TM$_{110}$', (1, 1, 0), ACC, '-'), ('TE/TM$_{111}$', (1, 1, 1), ACC, '--'),
          ('TE$_{201}$', (2, 0, 1), GR, '-'), ('TE$_{103}$', (1, 0, 3), COB, ':')]
fig, ax = plt.subplots(figsize=(6.0, 3.3))
for ad, (m, n, l), c, ls in kipler:
    ax.plot(d*100, fr(m, n, l, d)/1e9, color=c, ls=ls, lw=1.5, label=ad)
ax.axhline(5, color='#333333', lw=0.8, ls=(0, (1, 2)))
for dd in (2.2027e-2, 4.4054e-2):
    ax.plot([dd*100], [5], 'o', color='#333333', ms=4)
ax.axvline(b*100, color=GR, lw=0.8, ls=':')
ax.text(b*100 + 0.05, 8.55, '$d = b$', fontsize=7.5, color='#333333')
ax.set_xlim(1.5, 6); ax.set_ylim(3, 9)
ax.set_xlabel(T('kovuk boyu d (cm)', 'cavity length d (cm)')); ax.set_ylabel(T('rezonans frekansı (GHz)', 'resonant frequency (GHz)'))
ax.xaxis.set_major_formatter(FMT); ax.yaxis.set_major_formatter(FMT); ax.grid(alpha=0.25); ax.legend(fontsize=7.5, loc='upper right', ncol=2)
fig.tight_layout()
save_mpl(fig, str(OUT / f"m7-03-kip{SUF}.svg"))
print('f110', fr(1, 1, 0, 1)/1e9, 'f201@d1', fr(2, 0, 1, 2.2027e-2)/1e9, 'f111@d1', fr(1, 1, 1, 2.2027e-2)/1e9,
      'd2: f110', fr(1,1,0,1)/1e9, 'f103', fr(1,0,3,4.4054e-2)/1e9, 'f101', fr(1,0,1,4.4054e-2)/1e9, 'f111', fr(1,1,1,4.4054e-2)/1e9)
