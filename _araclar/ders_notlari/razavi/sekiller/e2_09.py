"""E2-09 şekilleri: bipolar diferansiyel çiftin büyük sinyal analizi: sezgisel taslaklar, KVL/KCL devresi, tanh karakteristiği ve küçük sinyal eğimi, I_EE, R_C ve sıcaklığın etkisi."""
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

NF = lambda d, xy, a='drain': d.add(elm.AnalogNFet().theta(0).at(xy).anchor(a))  # kapı sağda
PFr = lambda d, xy, a='source': d.add(elm.AnalogPFet().theta(0).at(xy).anchor(a))  # kapı sağda
lab = lambda d, xy, t, h='left', c=None, fs=11: L(d, xy, t, halign=h, fontsize=fs, **({'color': c} if c else {}))
def iref(d, xy, ytop, t='$I_{ref}$'):
    d.add(elm.SourceI().at(xy).up().toy(ytop).reverse().label(t, loc='bottom', color=GRN).color(GRN)); rail(d, xy[0] - .6, xy[0] + .6, ytop)
def ndiode(d, x, y=0, name='$M_1$'):
    """Kapısı sağda diyot bağlı NMOS; savak düğümü Dn = (x, y+.5)."""
    M = NF(d, (x, y)); d.add(elm.Ground().at(M.source)); lab(d, (x - .35, y - .9), name, 'right')
    d.add(elm.Line().at(M.drain).up(.5)); Dn = d.here; d.add(elm.Dot())
    gx = M.gate[0] + .4; d.add(elm.Line().at(M.gate).tox(gx)); d.add(elm.Line().toy(Dn[1])); d.add(elm.Line().tox(x))
    d.add(elm.Dot().at((gx, M.gate[1]))); return M, Dn, gx

Nr = lambda d, xy, a='collector': d.add(elm.BjtNpn(circle=True).theta(0).at(xy).anchor(a).reverse())  # baz sağda

VCC, RC, IEE, VT = 3.0, 1e3, .5e-3, .026   # VARSAYIM (kendi notumuz)

def F(a):
    clean(a)
    if LANG == 'tr':
        a.xaxis.set_major_formatter(plt.FuncFormatter(lambda v, p: DEC(f'{v:g}'))); a.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, p: DEC(f'{v:g}')))
dv = np.linspace(-.25, .25, 1001)                     # V
def dout(dv, R=RC, I=IEE, vt=VT): return -R * I * np.tanh(dv / (2 * vt))

# 1) Taslaklar: V_X - V_Y ve kolektör akımları
fig, ax = plt.subplots(1, 2, figsize=(7.6, 3.0))
ax[0].plot(dv * 1e3, dout(dv), color=COB, lw=2); ax[0].axhline(0, color=GRY, lw=.6); ax[0].axvline(0, color=GRY, lw=.6)
ax[0].set_xlabel('$V_{in1} - V_{in2}$ (mV)'); ax[0].set_ylabel('$V_X - V_Y$ (V)'); ax[0].set_title(T('diferansiyel çıkış', 'differential output'), fontsize=10)
ic1 = IEE / (1 + np.exp(-dv / VT)); ax[1].plot(dv * 1e3, ic1 * 1e3, color=COB, lw=2, label='$I_{C1}$'); ax[1].plot(dv * 1e3, (IEE - ic1) * 1e3, color=ACC, lw=2, ls='--', label='$I_{C2}$')
ax[1].axhline(IEE / 2 * 1e3, color=GRY, lw=.6, ls=':'); ax[1].set_xlabel('$V_{in1} - V_{in2}$ (mV)'); ax[1].set_ylabel('mA'); ax[1].legend(frameon=False, loc='center right'); ax[1].set_title(T('kolektör akımları', 'collector currents'), fontsize=10)
for a in ax: F(a)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e2-09-taslak{SUF}.svg"))

# 2) KVL devresi
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
YT = 2.6; Q1 = Npn(d, (0, 0)); Q2 = Nr(d, (2.4, 0))
d.add(elm.Resistor().at(Q1.collector).up().toy(YT).label('$R_C$', loc='top')); d.add(elm.Resistor().at(Q2.collector).up().toy(YT).label('$R_C$', loc='bottom')); rail(d, -.6, 3.0, YT, '$V_{CC}$')
for Q, s, o in ((Q1, -1, 'X'), (Q2, 1, 'Y')):
    d.add(elm.Dot().at(Q.collector)); d.add(elm.Line().at(Q.collector).right(.5) if s > 0 else elm.Line().at(Q.collector).left(.5)); d.add(elm.Dot(open=True)); lab(d, (Q.collector[0] + .7 * s, Q.collector[1]), o, 'left' if s > 0 else 'right')
P = (1.2, Q1.emitter[1] - .4)
d.add(elm.Line().at(Q1.emitter).toy(P[1])); d.add(elm.Line().tox(Q2.emitter[0])); d.add(elm.Line().toy(Q2.emitter[1])); d.add(elm.Dot().at(P)); lab(d, (P[0] + .2, P[1] + .3), '$V_P$', fs=10)
d.add(elm.SourceI().at(P).down(1.4).label('$I_{EE}$', loc='bottom')); d.add(elm.Ground())
d.add(elm.Line().at(Q1.base).left(.4)); d.add(elm.Dot(open=True)); lab(d, (Q1.base[0] - .6, Q1.base[1]), '$V_{in1}$', 'right', c=ACC)
d.add(elm.Line().at(Q2.base).right(.4)); d.add(elm.Dot(open=True)); lab(d, (Q2.base[0] + .6, Q2.base[1]), '$V_{in2}$', c=ACC)
lab(d, (-.25, -1.55), '$V_{BE1}$', 'right', c=COB, fs=10); lab(d, (2.65, -1.55), '$V_{BE2}$', c=COB, fs=10)
lab(d, (-.2, .7), '$I_{C1}$ ↓', 'right', fs=10); lab(d, (2.6, .7), '$I_{C2}$ ↓', fs=10)
lab(d, (1.2, -4.2), '$V_{in1} - V_{BE1} = V_P = V_{in2} - V_{BE2}$', 'center', fs=11)
save_sd(d, str(OUT / f"e2-09-devre{SUF}.svg"))

# 3) tanh ve küçük sinyal eğimi
fig, ax = plt.subplots(figsize=(6.0, 3.4))
ax.plot(dv * 1e3, dout(dv), color=COB, lw=2, label=T('tam: $-R_C I_{EE} \\tanh[\\Delta V / (2V_T)]$', 'exact: $-R_C I_{EE} \\tanh[\\Delta V / (2V_T)]$'))
ax.plot(dv * 1e3, np.clip(-RC * IEE * dv / (2 * VT), -.6, .6), color=ACC, lw=1.4, ls='--', label=T('eğim: $-R_C I_{EE}/(2V_T)$', 'slope: $-R_C I_{EE}/(2V_T)$'))
ax.axhline(RC * IEE, color=GRY, lw=.6, ls=':'); ax.axhline(-RC * IEE, color=GRY, lw=.6, ls=':')
ax.text(-240, RC * IEE + .03, '$+R_C I_{EE}$', fontsize=9, color=GRY); ax.text(150, -RC * IEE - .09, '$-R_C I_{EE}$', fontsize=9, color=GRY)
ax.axvspan(-10, 10, color=COB, alpha=.12); ax.set_ylim(-.65, .65)
ax.set_xlabel('$\\Delta V = V_{in1} - V_{in2}$ (mV)'); ax.set_ylabel('$V_X - V_Y$ (V)'); ax.legend(frameon=False, fontsize=9, loc='lower left'); F(ax)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e2-09-tanh{SUF}.svg"))

# 4) I_EE, R_C ve sıcaklığın etkisi
fig, ax = plt.subplots(1, 3, figsize=(9.0, 2.9), sharey=True)
ax[0].plot(dv * 1e3, dout(dv), color=COB, lw=2, label=T('başlangıç', 'original')); ax[0].plot(dv * 1e3, dout(dv, I=2 * IEE), color=ACC, lw=2, ls='--', label='$2I_{EE}$')
ax[1].plot(dv * 1e3, dout(dv), color=COB, lw=2, label=T('başlangıç', 'original')); ax[1].plot(dv * 1e3, dout(dv, R=2 * RC), color=ACC, lw=2, ls='--', label='$2R_C$')
vt2 = VT * 223.15 / 300
ax[2].plot(dv * 1e3, dout(dv), color=COB, lw=2, label='27 °C'); ax[2].plot(dv * 1e3, dout(dv, vt=vt2), color=ACC, lw=2, ls='--', label='−50 °C')
for a, t in zip(ax, (T('(a) kuyruk akımı 2 kat', '(a) tail current ×2'), T('(b) yük direnci 2 kat', '(b) load resistor ×2'), T('(c) sıcaklık düşer', '(c) temperature drops'))):
    a.set_title(t, fontsize=10); a.legend(frameon=False, fontsize=8, loc='upper right'); a.set_xlabel('$\\Delta V$ (mV)'); a.axhline(0, color=GRY, lw=.5); a.axvline(0, color=GRY, lw=.5); a.set_xlim(-150, 150); F(a)
ax[0].set_ylabel('$V_X - V_Y$ (V)')
fig.tight_layout(); save_mpl(fig, str(OUT / f"e2-09-ornekler{SUF}.svg"))
