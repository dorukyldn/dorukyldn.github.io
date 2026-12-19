"""RF-21 şekilleri: MOSFET'in gürültü kaynakları, koruma halkası üstten görünüş, girişe yansıtılmış gürültü, CS katında gürültü ve katkılar."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
import matplotlib.patches as mp
import schemdraw, schemdraw.elements as elm
import schemdraw.dsp as dsp
schemdraw.use('matplotlib')
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/rfic/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GR = '#888888'
k, Tk = 1.380649e-23, 290; kT = k*Tk

# 1) MOSFET gürültü kaynakları (kapı, gövde, savak/kaynak kontak, kanal)
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=1.4)
d.add(elm.Dot(open=True).at((0, 0)).label('G', loc='left'))
d.add(elm.Resistor().right(1.6).at((0, 0)).label('$R_G$', loc='top'))
q = d.add(elm.AnalogNFet(bulk=True).theta(0).anchor('gate').reverse())
d.add(elm.Line().at(q.drain).up(0.5)); dn = d.add(elm.Dot())
d.add(elm.Resistor().up(1.4).label('$R_D$', loc='bottom')); d.add(elm.Dot(open=True).label('D', loc='right'))
d.add(elm.Line().at(q.source).down(0.5)); sn = d.add(elm.Dot())
d.add(elm.Resistor().down(1.4).label('$R_S$', loc='bottom')); d.add(elm.Dot(open=True).label('S', loc='right'))
d.add(elm.Line().at(q.bulk).right(0.3)); d.add(elm.Resistor().right(1.5).label('$R_B$', loc='top')); d.add(elm.Ground())
x = q.drain[0] + 3.6
d.add(elm.Line().at(dn.center).to((x, dn.center[1])))
d.add(elm.SourceI().down(dn.center[1] - sn.center[1]).label(r'$\overline{i_{nd}^2}=\frac{8}{3}kTg_m\Delta f$', loc='bottom').color(ACC))
d.add(elm.Line().to(sn.center))
d.add(elm.Label().at((q.center[0] + 1.6, q.drain[1] + 2.4)).label(T('her direnç kendi 4kTR kaynağını taşır', 'each resistor carries its own 4kTR source'), fontsize=9, color=GR))
save_sd(d, str(OUT / f"rf-21-kaynak{SUF}.svg"))

# 2) Koruma halkası (üstten)
fig, ax = plt.subplots(figsize=(4.8, 3.6))
ax.add_patch(mp.Rectangle((0, 0), 10, 7.6, fc=GR, alpha=0.35, ec='none'))
ax.add_patch(mp.Rectangle((1.2, 1.2), 7.6, 5.2, fc='white', ec='none'))
ax.add_patch(mp.Rectangle((2.2, 2.0), 5.6, 3.6, fc=COB, alpha=0.18, ec=COB))
for xg in (3.4, 4.8, 6.2):
    ax.add_patch(mp.Rectangle((xg, 1.5), 0.4, 4.6, fc=ACC, ec='none'))
ax.text(5, 0.6, T('koruma halkası (p+, toprağa)', 'guard ring (p+, to ground)'), ha='center', fontsize=9)
ax.text(5, 6.85, T('gövde kontakları metalle kaplı', 'body contacts covered with metal'), ha='center', fontsize=8, color='#444444')
ax.text(7.75, 5.25, T('aktif alan', 'active'), fontsize=8, color=COB, ha='right')
ax.text(6.75, 1.65, T('kapı parmakları', 'gate fingers'), fontsize=8, color=ACC, ha='left', va='bottom')
ax.annotate('', xy=(5.5, 3.8), xytext=(9.4, 3.8), arrowprops=dict(arrowstyle='<->', color='#333333', lw=1))
ax.text(8.9, 4.0, '$R_B$', fontsize=11, ha='right')
ax.set_xlim(-0.2, 10.2); ax.set_ylim(-0.2, 7.8); ax.set_aspect('equal'); ax.axis('off')
save_mpl(fig, str(OUT / f"rf-21-halka{SUF}.svg"))

# 3) Girişe yansıtılmış gürültü (blok)
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=1.5)
d.add(dsp.Line().at((0, 0)).right(1)); a = d.add(dsp.Amp().label(T('gürültülü', 'noisy'), loc='bottom', ofst=0.3).anchor('input'))
d.add(dsp.Line().right(1)); d.add(elm.Dot(open=True).label(r'$\overline{v_{n,out}^2}$', loc='right'))
d.add(elm.Label().at((5.6, 0)).label('≡', fontsize=22))
s = d.add(elm.Source().right(1.6).at((6.6, 0)).label(r'$\overline{v_{n,in}^2} = \overline{v_{n,out}^2}/|A|^2$', loc='top', ofst=0.5).color(ACC))
d.add(dsp.Amp().label(T('gürültüsüz, kazanç A', 'noiseless, gain A'), loc='bottom', ofst=0.3).anchor('input'))
d.add(dsp.Line().right(1)); d.add(elm.Dot(open=True).label(r'$\overline{v_{n,out}^2}$', loc='right'))
save_sd(d, str(OUT / f"rf-21-giris{SUF}.svg"))

# 4) CS katı gürültü modeli
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=1.4)
d.add(elm.Dot(open=True).at((0, 0)).label('$v_{in}$', loc='left')); d.add(elm.Line().right(1.2))
q = d.add(elm.AnalogNFet().theta(0).anchor('gate').reverse())
d.add(elm.Ground().at(q.source))
d.add(elm.Line().at(q.drain).up(0.5)); n = d.add(elm.Dot())
d.add(elm.Line().right(1.4)); d.add(elm.Dot(open=True).label('$v_{out}$', loc='right'))
d.add(elm.Resistor().at(n.center).up(2.2).label('$R$', loc='bottom')); d.add(elm.Vdd().label('$V_{DD}$'))
d.add(elm.Line().at((n.center[0], n.center[1] + 2.2)).left(1.6))
d.add(elm.SourceI().down(2.2).label(r'$\frac{4kT}{R}$', loc='top').color(ACC))
d.add(elm.Line().to(n.center))
d.add(elm.SourceI().at((n.center[0] + 0.7, n.center[1])).down(n.center[1] - q.source[1]).label(r'$\frac{8}{3}kTg_m$', loc='bottom').color(ACC))
d.add(elm.Line().to(q.source))
save_sd(d, str(OUT / f"rf-21-cs{SUF}.svg"))

# 5) Girişe yansıtılmış gürültü katkıları: R'ye göre
gm = 10e-3; Rv = np.logspace(2, 4, 200)
ch = 8*kT/(3*gm)*np.ones_like(Rv); rr = 4*kT/(gm**2*Rv)
fig, ax = plt.subplots(figsize=(6.4, 3.2))
ax.semilogx(Rv, np.sqrt(ch + rr)*1e9, color=COB, lw=2, label=T('toplam', 'total'))
ax.semilogx(Rv, np.sqrt(ch)*1e9, color=ACC, lw=1.4, ls='--', label=T('kanal: 8kT/(3g_m)', 'channel: 8kT/(3g_m)'))
ax.semilogx(Rv, np.sqrt(rr)*1e9, color=GR, lw=1.4, ls=':', label=T('yük: 4kT/(g_m²R)', 'load: 4kT/(g_m²R)'))
ax.plot(1e3, np.sqrt(8*kT/(3*gm) + 4*kT/(gm**2*1e3))*1e9, 'o', color=COB)
ax.annotate('1,11 nV/√Hz' if LANG == 'tr' else '1.11 nV/√Hz', (1e3, 1.108), xytext=(8, 8), textcoords='offset points', fontsize=9, color=COB)
ax.set_xlabel(T('yük direnci R (Ω)', 'load resistance R (Ω)')); ax.set_ylabel(T('girişe yansıtılmış (nV/√Hz)', 'input-referred (nV/√Hz)'))
ax.set_ylim(0, 3.2); ax.grid(alpha=0.3, which='both'); ax.legend(fontsize=8); ax.set_title(r'$g_m$ = 10 mS, T = 290 K', fontsize=9)
save_mpl(fig, str(OUT / f"rf-21-katki{SUF}.svg"))
