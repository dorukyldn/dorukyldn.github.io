"""RF-37 şekilleri: genel PA yapısı, A ve B sınıfı dalga biçimleri, iletim açısına göre verim ve çıkış gücü."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
import schemdraw, schemdraw.elements as elm
import schemdraw.dsp as dsp
schemdraw.use('matplotlib')
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/rfic/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GR = '#888888'
fmt = (lambda s: s.replace('.', ',')) if LANG == 'tr' else (lambda s: s)

# 1) Genel PA: NMOS, RF bobini, DC bloklama kapasitörü, anten direnci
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
d.add(elm.Inductor2().up(1.6).label(T('$L$ (RF bobini)', '$L$ (RF choke)'), loc='bottom'))
d.add(elm.Vdd().label('$V_{DD}$'))
d.add(elm.Capacitor().at(dn.center).right(2.0).label('$C$', loc='bottom'))
d.add(elm.Resistor().down(q.drain[1] + 0.5 + 1.5).label(r'$R_{ant}$', loc='bottom'))
d.add(elm.Ground())
d.add(elm.Label().at((dn.center[0] - 0.9, dn.center[1] - 0.3)).label(r'$I_{bias} + i_{rf}$ ↓', fontsize=10, color=COB))
save_sd(d, str(OUT / f"rf-37-genel{SUF}.svg"))

# 2) Dalga biçimleri: A ve B
t = np.linspace(0, 2, 800)
s = np.sin(2*np.pi*t)
fig, axs = plt.subplots(1, 2, figsize=(6.8, 2.9), sharey=True)
iA = 1 + s; vA = 1 - s
iB = np.maximum(2*s, 0); vB = 1 - s
for ax, i, v, ttl in ((axs[0], iA, vA, T('A sınıfı', 'Class A')), (axs[1], iB, vB, T('B sınıfı (ayarlı yük)', 'Class B (tuned load)'))):
    ax.plot(t, i, color=COB, lw=1.6, label=T('$i_D$ (normalize)', '$i_D$ (normalised)'))
    ax.plot(t, v, color=ACC, lw=1.6, ls='--', label='$v_{DS}$ / $V_{DD}$')
    ax.set_title(ttl, fontsize=10); ax.grid(alpha=0.3); ax.set_xlabel(T('zaman (periyot)', 'time (periods)'))
axs[0].legend(fontsize=8, loc='upper right')
fig.tight_layout()
save_mpl(fig, str(OUT / f"rf-37-dalga{SUF}.svg"))

# 3) İletim açısına göre verim ve çıkış gücü (ideal, V genliği = V_DD, aynı tepe akımı)
a = np.linspace(0.05, 2*np.pi, 400)
eta = (a - np.sin(a))/(2*(2*np.sin(a/2) - a*np.cos(a/2)))
i1 = (a - np.sin(a))/(2*np.pi*(1 - np.cos(a/2)))
fig, ax = plt.subplots(figsize=(6.4, 3.0))
deg = np.degrees(a)
ax.plot(deg, 100*eta, color=COB, lw=1.8, label=T('verim (%)', 'efficiency (%)'))
ax.plot(deg, 100*i1/i1[-1], color=ACC, lw=1.6, ls='--', label=T('çıkış gücü (A sınıfına göre, %)', 'output power (rel. to class A, %)'))
for x0, lab in ((360, 'A'), (180, 'B')):
    ax.axvline(x0, color=GR, lw=0.6, ls=':'); ax.text(x0 - 4, 113, lab, ha='right', fontsize=9)
ax.text(60, 113, 'C', ha='center', fontsize=9); ax.text(270, 113, 'AB', ha='center', fontsize=9)
ax.set_xlim(0, 365); ax.set_ylim(0, 120); ax.invert_xaxis()
ax.set_xlabel(T('iletim açısı (derece)', 'conduction angle (degrees)')); ax.grid(alpha=0.3); ax.legend(fontsize=8, loc='lower right')
save_mpl(fig, str(OUT / f"rf-37-verim{SUF}.svg"))
