"""RF-13 şekilleri: eklem kapasitansı geometrisi, tam küçük işaret modeli, fT deneyi, fT ve fmax grafiği."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
from matplotlib.patches import Rectangle, FancyBboxPatch
import schemdraw, schemdraw.elements as elm
schemdraw.use('matplotlib')
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/rfic/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GR = '#888888'

# 1) Eklem geometrisi: üstten görünüş + kesit
fig, axs = plt.subplots(1, 2, figsize=(8.4, 3.0))
ax = axs[0]
ax.add_patch(Rectangle((0, 0), 3, 4, fc=COB, alpha=0.45)); ax.add_patch(Rectangle((3.3, -0.5), 0.8, 5, fc='#555555', alpha=0.8))
ax.add_patch(Rectangle((4.4, 0), 3, 4, fc=COB, alpha=0.45))
ax.text(1.5, 2, '$A_S$', ha='center', fontsize=12); ax.text(5.9, 2, '$A_D$', ha='center', fontsize=12)
ax.text(3.7, 4.7, 'G', ha='center'); ax.text(1.5, -0.6, T('çevre $P_S$', 'perimeter $P_S$'), ha='center', fontsize=9, color=ACC)
ax.add_patch(Rectangle((0, 0), 3, 4, fc='none', ec=ACC, lw=2))
ax.set_title(T('(a) üstten görünüş', '(a) top view'), fontsize=10)
ax.set_xlim(-0.5, 7.9); ax.set_ylim(-1.1, 5.2); ax.set_aspect('equal'); ax.axis('off')
ax = axs[1]
ax.add_patch(Rectangle((0, 0), 8, 4, fc=GR, alpha=0.15))
ax.add_patch(FancyBboxPatch((0.4, 1.7), 3.4, 2.3, boxstyle='round,pad=0,rounding_size=0.5', fc='none', ec=GR, ls=':', lw=1.5))
ax.add_patch(Rectangle((1.0, 2.6), 2.2, 1.4, fc=COB, alpha=0.45))
ax.text(2.1, 3.2, 'n+', ha='center'); ax.text(7.5, 0.4, 'p', ha='center')
ax.annotate('', xy=(4.1, 2.6), xytext=(4.1, 4.0), arrowprops=dict(arrowstyle='<->', color=ACC)); ax.text(4.3, 3.2, '$h$', color=ACC, fontsize=12)
ax.annotate('', xy=(2.1, 1.7), xytext=(2.1, 2.6), arrowprops=dict(arrowstyle='<->', color=COB)); ax.text(2.3, 1.95, '$d_j(V_{SB})$', color=COB, fontsize=10)
ax.text(6.2, 2.8, T('tükenim bölgesi\n= dielektrik', 'depletion region\n= dielectric'), fontsize=9, ha='center', color='#555555')
ax.set_title(T('(b) kesit', '(b) cross-section'), fontsize=10)
ax.set_xlim(0, 8); ax.set_ylim(0, 4.4); ax.set_aspect('equal'); ax.axis('off')
fig.tight_layout(); save_mpl(fig, str(OUT / f"rf-13-eklem{SUF}.svg"))

# 2) Tam küçük işaret modeli
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=1.6)
d.add(elm.Dot(open=True).at((-2.5, 2))); d.add(elm.Label().at((-2.8, 2)).label('G', halign='right'))
d.add(elm.Resistor().right(2.5).at((-2.5, 2)).label('$R_G$'))
d.add(elm.Dot().at((0, 2)))
d.add(elm.Capacitor().down(4).at((0, 2)).label('$C_{gs}$', loc='bottom'))
d.add(elm.Capacitor().right(4).at((0, 2)).label('$C_{gd}$'))
d.add(elm.Line().right(4).at((4, 2)))
d.add(elm.Dot().at((4, 2)))
d.add(elm.SourceControlledI().down(4).at((4, 2)).label('$g_m v_{gs}$', loc='top').reverse())
d.add(elm.Resistor().down(4).at((6, 2)).label('$r_{ds}$', loc='bottom'))
d.add(elm.Dot().at((6, 2)))
d.add(elm.Line().right(2).at((6, 2))); d.add(elm.Dot().at((8, 2)))
d.add(elm.Capacitor().down(2).at((8, 2)).label('$C_{db}$', loc='bottom'))
d.add(elm.Dot(open=True).at((9.5, 2))); d.add(elm.Line().at((8, 2)).to((9.5, 2))); d.add(elm.Label().at((9.8, 2)).label('D', halign='left'))
d.add(elm.Line().right(6).at((0, -2)))
d.add(elm.Dot().at((0, -2))); d.add(elm.Dot().at((4, -2))); d.add(elm.Dot().at((6, -2)))
d.add(elm.Line().down(1).at((2, -2))); d.add(elm.Dot().at((2, -2)))
d.add(elm.Dot(open=True).at((2, -3))); d.add(elm.Label().at((2, -3.4)).label('S', valign='top'))
d.add(elm.Capacitor().right(2).at((6, -2)).label('$C_{sb}$', loc='bottom'))
d.add(elm.Line().at((8, 0)).to((8, -2)))
d.add(elm.Line().at((8, -2)).to((9.5, -2)))
d.add(elm.Dot(open=True).at((9.5, -2))); d.add(elm.Label().at((9.8, -2)).label('B', halign='left'))
d.add(elm.Label().at((4, -4.3)).label(T('$g_{mb} v_{bs}$, kontak dirençleri ve kanalın geçiş gecikmesi çizilmedi', '$g_{mb} v_{bs}$, contact resistances and channel transit delay not drawn'), fontsize=10))
save_sd(d, str(OUT / f"rf-13-model{SUF}.svg"))

# 3) fT deneyi
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=1.6)
d.add(elm.Ground().at((0, -2)))
d.add(elm.SourceI().up(3).at((0, -2)).label('$i_{in}$'))
d.add(elm.Line().right(2).at((0, 1)))
d.add(elm.Dot().at((2, 1)))
d.add(elm.Capacitor().down(3).at((2, 1)).label('$C_{gs}+C_{gd}$', loc='bottom'))
d.add(elm.Line().right(6.5).at((0, -2)))
d.add(elm.SourceControlledI().down(3).at((6.5, 1)).label('$g_m v_{gs}$', loc='top'))
d.add(elm.Line().right(2).at((6.5, 1)))
L=d.add(elm.Line().down(3).at((8.5, 1))); d.add(elm.CurrentLabelInline(direction='in').at(L).label('$i_{out}$'))
d.add(elm.Line().at((6.5, -2)).to((8.5, -2)))
d.add(elm.Label().at((7.5, 2.0)).label(T('çıkış AC kısa devre', 'output AC shorted'), fontsize=10))
save_sd(d, str(OUT / f"rf-13-ftdeney{SUF}.svg"))

# 4) h21 ve güç kazancı
fT, fmax0, fmax = 91e9, 322e9, 195e9
f = np.logspace(9, 12, 400)
fig, ax = plt.subplots(figsize=(6.4, 3.4))
ax.semilogx(f / 1e9, 20 * np.log10(fT / f), color=COB, lw=2, label=T('akım kazancı $|h_{21}|$', 'current gain $|h_{21}|$'))
ax.semilogx(f / 1e9, 20 * np.log10(fmax0 / f), color=ACC, lw=2, label=T('güç kazancı ($C_{gd}$ = 0)', 'power gain ($C_{gd}$ = 0)'))
ax.axhline(0, color='#555555', lw=1)
for x, c, t, ha in ((fT, COB, '$f_T$ ≈ 91 GHz ', 'right'), (fmax0, ACC, ' $f_{max}$ ≈ 322 GHz', 'left')):
    ax.plot(x / 1e9, 0, 'o', color=c); ax.text(x / 1e9, 2 if ha == 'left' else -5, t, color=c, ha=ha, fontsize=9)
ax.plot(fmax / 1e9, 0, 'x', color=GR, ms=9, mew=2)
ax.annotate(T('$C_{gd}$ ile $f_{max}$ ≈ 195 GHz', '$f_{max}$ with $C_{gd}$ ≈ 195 GHz'), xy=(fmax / 1e9, 0), xytext=(3, -12), color=GR, fontsize=9, arrowprops=dict(arrowstyle='->', color=GR))
ax.set_xlabel(T('frekans (GHz)', 'frequency (GHz)')); ax.set_ylabel('dB'); ax.set_ylim(-15, 45); ax.set_xlim(1, 3000); ax.grid(alpha=0.3, which='both'); ax.legend(fontsize=9)
save_mpl(fig, str(OUT / f"rf-13-ftfmax{SUF}.svg"))
