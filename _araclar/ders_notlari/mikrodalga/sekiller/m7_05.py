"""M7-05 şekilleri: kayıpsız T bağlantısı modeli ve dirençli bölücü; λ/4 dönüştürücülü 2:1 bölücünün giriş uyumu."""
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

# ---- 1) Kayıpsız T bağlantısı modeli ve dirençli bölücü
d = schemdraw.Drawing(show=False); d.config(fontsize=10, unit=2)
d += elm.Coax(length=3).right().label('$Z_0$')
d += (j := elm.Dot())
d += elm.Line().up(2.0)
d += elm.Coax(length=3).right().label('$Z_1$')
d += elm.Line().at(j.center).down(2.0)
d += elm.Coax(length=3).right().label('$Z_2$', loc='bottom')
d += elm.Line().at(j.center).right(0.8)
d += elm.Capacitor().down(0.9).label('$jB$', loc='bottom', ofst=0.1)
d += elm.Ground()
d += elm.Label().at((2.5, -3.6)).label(T('kayıpsız T bağlantısı', 'lossless T-junction'))
x0 = 10
d += elm.Dot(open=True).at((x0, 0)).label(T('1', '1'), 'left')
d += elm.ResistorIEC().right().label('$Z_0/3$')
d += (c := elm.Dot())
d += elm.Line().up(1.3)
d += elm.ResistorIEC().right().label('$Z_0/3$')
d += elm.Dot(open=True).label('2', 'right')
d += elm.Line().at(c.center).down(1.3)
d += elm.ResistorIEC().right().label('$Z_0/3$', loc='bottom')
d += elm.Dot(open=True).label('3', 'right')
d += elm.Label().at((x0 + 2.5, -3.6)).label(T('dirençli bölücü', 'resistive divider'))
save_sd(d, str(OUT / f"m7-05-bolucu{SUF}.svg"))

# ---- 2) 2:1 kayıpsız bölücü (150/75 Ω) + λ/4 dönüştürücülerle 50 Ω çıkışlar: |S11|
x = np.linspace(0.5, 1.5, 1001)
def zin(Zt, ZL, bl): return Zt*(ZL + 1j*Zt*np.tan(bl))/(Zt + 1j*ZL*np.tan(bl))
bl = np.pi/2*x
Z1 = zin(np.sqrt(150*50), 50, bl); Z2 = zin(np.sqrt(75*50), 50, bl); Zi = Z1*Z2/(Z1 + Z2)
G = abs((Zi - 50)/(Zi + 50))
fig, ax = plt.subplots(figsize=(6.0, 2.9))
ax.plot(x, 20*np.log10(G), color=COB, lw=1.7, label=T('kayıpsız T + λ/4 dönüştürücüler', 'lossless T + λ/4 transformers'))
ax.axhline(-20, color=GR, lw=0.8, ls='--'); ax.text(0.52, -18.7, '−20 dB', fontsize=7.5, color='#333333')
ax.axvspan(0.8028, 1.1972, color=COB, alpha=0.08)
ax.text(1.0, -8, T('%39 bant', '39 % band'), ha='center', fontsize=8, color=COB)
ax.text(1.25, -42, T('dirençli bölücü: her frekansta $S_{11} = 0$', 'resistive divider: $S_{11} = 0$ at every frequency'), ha='center', fontsize=7.8, color=ACC)
ax.set_xlim(0.5, 1.5); ax.set_ylim(-50, 0)
ax.set_xlabel('$f/f_0$'); ax.set_ylabel('$|S_{11}|$ (dB)')
ax.xaxis.set_major_formatter(FMT); ax.grid(alpha=0.25); ax.legend(fontsize=8, loc='upper right')
fig.tight_layout()
save_mpl(fig, str(OUT / f"m7-05-uyum{SUF}.svg"))
