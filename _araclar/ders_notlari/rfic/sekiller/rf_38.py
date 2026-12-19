"""RF-38 şekilleri: ayarlı yüklü genel PA, iletim açısına göre savak akımı ve temel bileşen."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
import schemdraw, schemdraw.elements as elm
schemdraw.use('matplotlib')
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/rfic/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GR = '#888888'

# 1) Ayarlı yüklü PA
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=1.5)
d.add(elm.SourceSin().up(1.5).at((0, -1.5)))
d.add(elm.Label().at((-0.7, -0.75)).label(r'$v_{in}$'))
d.add(elm.Battery().up(1.2).reverse())
d.add(elm.Label().at((-0.8, 0.6)).label(r'$V_{bias}$'))
d.add(elm.Line().right(1.0))
q = d.add(elm.AnalogNFet().theta(0).anchor('gate').reverse())
d.add(elm.Line().at(q.source).toy(-1.5)); d.add(elm.Ground())
d.add(elm.Line().at((0, -1.5)).tox(q.source[0]))
d.add(elm.Line().at(q.drain).up(0.5)); dn = d.add(elm.Dot())
d.add(elm.Inductor2().up(1.6).label(T('RF bobini', 'RF choke'), loc='bottom'))
d.add(elm.Vdd().label('$V_{DD}$'))
d.add(elm.Capacitor().at(dn.center).right(1.8).label(T('DC blok', 'DC block'), loc='bottom'))
top = d.add(elm.Dot())
h = dn.center[1] + 1.5
d.add(elm.Resistor().down(h).label(r'$R$', loc='bottom')); d.add(elm.Ground())
d.add(elm.Line().at(top.center).right(1.3)); t2 = d.add(elm.Dot())
d.add(elm.Capacitor().down(h).label('$C_T$', loc='bottom')); d.add(elm.Ground())
d.add(elm.Line().at(t2.center).right(1.3))
d.add(elm.Inductor2().down(h).label('$L_T$', loc='bottom')); d.add(elm.Ground())
d.add(elm.Label().at((top.center[0] + 1.3, top.center[1] + 0.45)).label(T('ayarlı tank, $f_0$', 'tuned tank, $f_0$'), fontsize=10, color=COB))
save_sd(d, str(OUT / f"rf-38-tank{SUF}.svg"))

# 2) Savak akımı: aynı tepe akımda farklı iletim açıları
th = np.linspace(-np.pi, 3*np.pi, 1600)
fig, ax = plt.subplots(figsize=(6.6, 3.0))
for phi, c, ls, lab in ((np.pi, GR, ':', 'A (360°)'), (np.pi/2, COB, '-', 'B (180°)'), (np.pi/4, ACC, '-', 'C (90°)')):
    w = np.mod(th + np.pi, 2*np.pi) - np.pi
    i = np.where(np.abs(w) < phi, (np.cos(w) - np.cos(phi))/(1 - np.cos(phi)), 0)
    ax.plot(th/np.pi, i, color=c, ls=ls, lw=1.7, label=lab)
    if phi == np.pi/2:
        ax.plot(th/np.pi, 1/np.pi + 0.5*np.cos(th), color=COB, lw=0.9, ls='--', label=T('B: DC + temel', 'B: DC + fundamental'))
ax.set_xlabel(r'$\theta/\pi$'); ax.set_ylabel(r'$i_D/I_{max}$')
ax.grid(alpha=0.3); ax.legend(fontsize=8, loc='upper right', ncol=2); ax.set_ylim(-0.25, 1.35)
save_mpl(fig, str(OUT / f"rf-38-akim{SUF}.svg"))
