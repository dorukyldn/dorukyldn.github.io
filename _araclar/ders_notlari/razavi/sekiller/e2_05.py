"""E2-05 şekilleri: kutuplama sorunları (pil, bölücü, direnç), sıcaklık ve besleme duyarlılığı, diyot bağlı MOSFET I–V ve ters fonksiyonu, akım aynası ve çoklu çıkış, altın akım kaynağından kopyalama."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
import schemdraw, schemdraw.elements as elm
schemdraw.use('matplotlib')
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/razavi/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
DEC = (lambda s: s.replace('.', ',')) if LANG == 'tr' else (lambda s: s)
GRN = '#1f9e5a'; GRY = '#9a9a9a'
def clean(ax):
    for s in ('top', 'right'): ax.spines[s].set_visible(False)
L = lambda d, xy, t, **k: d.add(elm.Label().at(xy).label(t, **k))
from schemdraw import dsp
k1 = 100e-6 * 10; vth = .5
Fet = lambda d, xy, a='gate': d.add(elm.AnalogNFet().theta(0).at(xy).anchor(a).reverse())
def vdd(d, xy, t='$V_{DD}$'):
    d.add(elm.Line().at((xy[0] - .5, xy[1])).right(1.0).linewidth(3)); L(d, (xy[0] + .6, xy[1] + .05), t, halign='left')
def inp(d, M, sin=True, lbl='$V_0$'):
    d.add(elm.Line().at(M.gate).left(.9))
    if sin: d.add(elm.SourceSin().down(1.2).label('$v_{in}$', loc='top', color=ACC).color(ACC))
    d.add(elm.Battery().down(1.0).reverse().label(lbl, loc='top')); d.add(elm.Ground())
def outp(d, xy, t='$V_{out}$', l=1.0):
    d.add(elm.Line().at(xy).right(l)); d.add(elm.Dot(open=True)); L(d, (xy[0] + l + .2, xy[1]), t, halign='left')

# 1) Dejenere CS ve küçük sinyal modeli
def rail(d, x1, x2, y, t='$V_{DD}$'):
    d.add(elm.Line().at((x1, y)).tox(x2).linewidth(3)); L(d, (x2 + .15, y + .05), t, halign='left')
import matplotlib.pyplot as plt
OA = lambda d, xy, a='in1', flip=False: d.add((elm.Opamp(leads=True).right().flip() if flip else elm.Opamp(leads=True).right()).anchor(a).at(xy))
PFet = lambda d, xy, a='gate': d.add(elm.AnalogPFet().theta(0).at(xy).anchor(a).reverse())
Npn = lambda d, xy, a='collector': d.add(elm.BjtNpn(circle=True).theta(0).at(xy).anchor(a))
Pnp = lambda d, xy, a='emitter': d.add(elm.BjtPnp(circle=True).theta(0).at(xy).anchor(a))
def bias(d, xy, lab):
    d.add(elm.Line().at(xy).left(.4)); L(d, (xy[0] - .5, xy[1]), lab, halign='right', fontsize=11)
def vin(d, xy):
    d.add(elm.Line().at(xy).left(.4)); d.add(elm.Dot(open=True)); L(d, (xy[0] - .6, xy[1]), '$V_{in}$', halign='right', fontsize=11, color=ACC)
def ncas(d, x, ytop, inp=True, labs=('$M_1$', '$M_2$')):
    """Üstte kaskod (M1), altta giriş (M2); ytop: M1 savağı."""
    M1 = Fet(d, (x, ytop), a='drain'); bias(d, M1.gate, '$V_{b1}$')
    M2 = Fet(d, (x, M1.source[1] - .5), a='drain'); d.add(elm.Line().at(M1.source).toy(M2.drain[1]))
    (vin if inp else (lambda d, xy: bias(d, xy, '$V_{b2}$')))(d, M2.gate); d.add(elm.Ground().at(M2.source))
    L(d, (x + .35, M1.drain[1] - .9), labs[0], halign='left', fontsize=11); L(d, (x + .35, M2.drain[1] - .9), labs[1], halign='left', fontsize=11)
    return M1, M2
def outd(d, xy, t='$V_{out}$', l=.9):
    d.add(elm.Dot().at(xy)); d.add(elm.Line().at(xy).right(l)); d.add(elm.Dot(open=True)); L(d, (xy[0] + l + .2, xy[1]), t, halign='left', fontsize=11)
def isrc(d, xy, ytop):
    d.add(elm.Line().at(xy).up(.3)); d.add(elm.SourceI().up().toy(ytop - .1).reverse().label('$I_1$', loc='bottom')); rail(d, xy[0] - .6, xy[0] + .6, ytop)

def pcas(d, x, ytop, ybot, inp=False):
    """VDD'de M4 (alt PMOS), altında M3 (kaskod); M3 savağı ybot'a iner."""
    P4 = PFet(d, (x, ytop), a='source'); rail(d, x - .6, x + .6, ytop)
    (vin if inp else (lambda d, xy: bias(d, xy, '$V_{b4}$')))(d, P4.gate)
    P3 = PFet(d, (P4.drain[0], P4.drain[1] - .5), a='source'); d.add(elm.Line().at(P4.drain).toy(P3.source[1])); bias(d, P3.gate, '$V_{b3}$')
    d.add(elm.Line().at(P3.drain).toy(ybot))
    L(d, (x + .35, P4.source[1] - .9), '$M_4$', halign='left', fontsize=11); L(d, (x + .35, P3.source[1] - .9), '$M_3$', halign='left', fontsize=11)
    return P3, P4

def diode(d, xy):
    """Diyot bağlı NMOS: savak xy'de, kapı savağa bağlı."""
    M = Fet(d, xy, a='drain'); G = M.gate
    d.add(elm.Line().at(G).left(.4)); d.add(elm.Line().toy(M.drain[1] + .35)); d.add(elm.Line().tox(M.drain[0])); d.add(elm.Line().toy(M.drain[1]))
    d.add(elm.Dot().at((M.drain[0], M.drain[1] + .35))); return M

# 1) Kutuplama sorunları
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
M = Fet(d, (1.6, 0), a='drain'); d.add(elm.Line().at(M.gate).left(.6)); d.add(elm.Battery().down(1.4).reverse().label('$V_B$', loc='top')); d.add(elm.Ground()); d.add(elm.Ground().at(M.source))
d.add(elm.Line().at(M.drain).up(.6)); L(d, (M.drain[0] + .2, M.drain[1] + .4), '$I_D$ ↓', fontsize=11, color=COB, halign='left')
L(d, (1.4, -4.0), T('(a) pil', '(a) battery'), fontsize=10, color=GRY)
M = Fet(d, (8.0, 0), a='drain'); d.add(elm.Ground().at(M.source)); X = (M.gate[0] - 1.0, M.gate[1])
d.add(elm.Line().at(M.gate).tox(X[0])); d.add(elm.Dot()); d.add(elm.Resistor().at(X).up().toy(2.4).label('$R_1$', loc='bottom')); rail(d, X[0] - .6, X[0] + .6, 2.4)
d.add(elm.Resistor().at(X).down(1.8).label('$R_2$', loc='bottom')); d.add(elm.Ground())
d.add(elm.Line().at(M.drain).up(.6)); L(d, (M.drain[0] + .2, M.drain[1] + .4), '$I_D$ ↓', fontsize=11, color=COB, halign='left')
L(d, (7.4, -4.0), T('(b) direnç bölücü', '(b) resistive divider'), fontsize=10, color=GRY)
M = Fet(d, (14.4, 0), a='drain'); d.add(elm.Ground().at(M.source)); X = (M.gate[0] - 1.0, M.gate[1])
d.add(elm.Line().at(M.gate).tox(X[0])); d.add(elm.Dot()); d.add(elm.Resistor().at(X).down(1.8).label('$R_1$', loc='bottom')); d.add(elm.Ground())
d.add(elm.Line().at(X).up(.9)); d.add(elm.SourceI().up(1.4).reverse().label('$I_{ref}$', loc='bottom', color=GRN).color(GRN)); rail(d, X[0] - .6, X[0] + .6, d.here[1])
d.add(elm.Line().at(M.drain).up(.6)); L(d, (M.drain[0] + .2, M.drain[1] + .4), '$I_{out}$ ↓', fontsize=11, color=COB, halign='left')
L(d, (13.8, -4.0), T('(c) $I_{ref}$ dirence', '(c) $I_{ref}$ into a resistor'), fontsize=10, color=GRY)
save_sd(d, str(OUT / f"e2-05-sorun{SUF}.svg"))

# 2) Duyarlılık: besleme ve sıcaklık
fig, ax = plt.subplots(1, 2, figsize=(9.6, 3.4)); VTH0 = .5; k = 2 * .5e-3 / .2**2
vdd = np.linspace(2.5, 3.3, 100); vb = .7 / 3.0 * vdd
ax[0].plot(vdd, k / 2 * np.clip(vb - VTH0, 0, None)**2 * 1e3, color=ACC, lw=2, label=T('bölücüyle kutuplama', 'divider bias'))
ax[0].plot(vdd, np.full_like(vdd, .5), color=COB, lw=2, label=T('akım aynası (ideal $I_{ref}$)', 'current mirror (ideal $I_{ref}$)'))
ax[0].axvline(2.7, color=GRY, lw=.8, ls=':'); ax[0].axvline(3.0, color=GRY, lw=.8, ls=':')
ax[0].set_xlabel('$V_{DD}$ (V)'); ax[0].set_ylabel('$I_D$ (mA)'); ax[0].legend(frameon=False, fontsize=9, loc='upper left'); clean(ax[0])
ax[0].set_title(DEC(T('pil 3,0 → 2,7 V: akım %58 düşer', 'battery 3.0 → 2.7 V: current drops 58%')), fontsize=10)
T_ = np.linspace(-20, 100, 100); Tk = T_ + 273.15; vth = VTH0 - 1.5e-3 * (T_ - 27); mu = (Tk / 300.15)**-1.5
ax[1].plot(T_, k / 2 * mu * (VTH0 + .2 - vth)**2 * 1e3, color=ACC, lw=2, label=T('sabit $V_B$', 'fixed $V_B$'))
ax[1].plot(T_, np.full_like(T_, .5), color=COB, lw=2, label=T('akım aynası (ideal $I_{ref}$)', 'current mirror (ideal $I_{ref}$)'))
ax[1].set_xlabel(T('sıcaklık (°C)', 'temperature (°C)')); ax[1].set_ylabel('$I_D$ (mA)'); ax[1].legend(frameon=False, fontsize=9, loc='upper left'); clean(ax[1])
ax[1].set_title(T('VARSAYIM: $dV_{TH}/dT$ = −1,5 mV/K, $\\mu \\propto T^{-1,5}$', 'ASSUMPTION: $dV_{TH}/dT$ = −1.5 mV/K, $\\mu \\propto T^{-1.5}$'), fontsize=10)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e2-05-duyarlilik{SUF}.svg"))

# 3) Diyot bağlı MOSFET: I-V ve ters
fig, ax = plt.subplots(1, 2, figsize=(9.6, 3.2)); v = np.linspace(0, 1.2, 200)
ax[0].plot(v, k / 2 * np.clip(v - VTH0, 0, None)**2 * 1e3, color=COB, lw=2); ax[0].axvline(VTH0, color=GRY, lw=.8, ls=':'); ax[0].text(VTH0 + .02, 4, '$V_{TH}$', color=GRY, fontsize=10)
ax[0].set_xlabel('$V_1$ (V)'); ax[0].set_ylabel('$I_1$ (mA)'); clean(ax[0]); ax[0].set_title(T('gerilim uygula: kare yasası', 'apply a voltage: square law'), fontsize=10)
i = np.linspace(0, 6e-3, 200)
ax[1].plot(i * 1e3, np.sqrt(2 * i / k) + VTH0, color=ACC, lw=2); ax[1].axhline(VTH0, color=GRY, lw=.8, ls=':'); ax[1].text(4.5, VTH0 + .03, '$V_{TH}$', color=GRY, fontsize=10)
ax[1].set_xlabel('$I_1$ (mA)'); ax[1].set_ylabel('$V_1$ (V)'); ax[1].set_ylim(0, 1.3); clean(ax[1]); ax[1].set_title(T('akım enjekte et: $V_1 = \\sqrt{2I_1/(\\mu_n C_{ox} W/L)} + V_{TH}$', 'inject a current: $V_1 = \\sqrt{2I_1/(\\mu_n C_{ox} W/L)} + V_{TH}$'), fontsize=10)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e2-05-diyot{SUF}.svg"))

# 4) Akım aynası ve çoklu çıkış
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
NF = lambda xy: d.add(elm.AnalogNFet().theta(0).at(xy).anchor('drain'))  # kapı sağda
M1 = NF((2.4, 0)); d.add(elm.Ground().at(M1.source)); L(d, (2.05, -.9), '$M_1$', halign='right', fontsize=11)
d.add(elm.Line().at(M1.drain).up(.5)); Dn = d.here; d.add(elm.Dot())
d.add(elm.SourceI().up(1.4).reverse().label('$I_{ref}$', loc='bottom', color=GRN).color(GRN)); rail(d, 1.8, 3.0, d.here[1])
M2 = Fet(d, (5.0, 0), a='drain'); d.add(elm.Ground().at(M2.source)); L(d, (5.35, -.9), '$M_2$', halign='left', fontsize=11)
M3 = NF((-1.0, 0)); d.add(elm.Ground().at(M3.source)); L(d, (-1.35, -.9), '$M_3$', halign='right', fontsize=11)
for M, n in ((M2, 2), (M3, 3)):
    d.add(elm.Line().at(M.drain).up(.8)); d.add(elm.Dot(open=True)); L(d, (M.drain[0] + .2, M.drain[1] + .45), f'$I_{{out{n}}}$ ↓', fontsize=11, color=COB, halign='left')
Gx = M1.gate[0] + .5
d.add(elm.Line().at(M1.gate).tox(M2.gate[0])); d.add(elm.Dot().at((Gx, M1.gate[1])))
d.add(elm.Line().at((Gx, M1.gate[1])).toy(Dn[1])); d.add(elm.Line().tox(Dn[0]))
d.add(elm.Line().at(M3.gate).right(.4)); d.add(elm.Line().toy(Dn[1])); d.add(elm.Line().tox(Dn[0]))
L(d, (Gx + .15, Dn[1] - .35), T('diyot bağlantısı', 'diode connection'), fontsize=9, color=GRY, halign='left')
L(d, (2.2, -3.2), '$I_{out,k} = (W/L)_k \\, / \\, (W/L)_1 \\cdot I_{ref}$', fontsize=13)
save_sd(d, str(OUT / f"e2-05-ayna{SUF}.svg"))

# 5) Altın akım kaynağı ve kopyalama
d = schemdraw.Drawing(show=False); d.config(fontsize=10, unit=2)
B0 = d.add(dsp.Box(w=2.6, h=1.4).at((0, 0)).anchor('W').label(T('bant aralığı\n(altın kaynak)', 'bandgap\n(golden source)'), fontsize=10))
d.add(dsp.Arrow().at(B0.E).right(1.2)); L(d, (B0.E[0] + .6, .35), '$I_{ref}$', fontsize=11, color=GRN)
B1 = d.add(dsp.Box(w=2.4, h=1.4).anchor('W').label(T('kopyalama\n(ayna)', 'copying\n(mirror)'), fontsize=10))
for j, y in enumerate((1.4, .0, -1.4)):
    d.add(dsp.Arrow().at((B1.E[0], y * .35)).to((B1.E[0] + 2.0, y))); L(d, (B1.E[0] + 2.2, y), [T('CS yükü', 'CS load'), T('izleyici', 'follower'), '…'][j], halign='left', fontsize=10)
save_sd(d, str(OUT / f"e2-05-kopya{SUF}.svg"))
