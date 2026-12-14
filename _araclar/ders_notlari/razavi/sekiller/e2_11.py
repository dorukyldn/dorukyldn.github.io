"""E2-11 şekilleri: sayısal örnek (I_EE = 1 mA, R_C = 1 kΩ), iki eş direncin orta noktası, emetör dejenerasyonlu çift ve karakteristiği, X–Y arasına R_L, yarım devreler."""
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
I1 = 1e-3
def ic1(dv, RE, I=I1):
    lo, hi = 0.0, I
    for _ in range(70):
        m = (lo + hi) / 2; f = VT * np.log(m / (I - m)) + RE * (2 * m - I) - dv
        lo, hi = (m, hi) if f < 0 else (lo, m)
    return m
def pair(d, x0, RE=False, RL=None, half=None, W=3.0):
    """Bipolar çift; RE: emetör dirençleri; RL: 'tek' ya da 'bol' (X–Y arası)."""
    YT = 2.6; Q1 = Npn(d, (x0, 0)); Q2 = Nr(d, (x0 + W, 0))
    d.add(elm.Resistor().at(Q1.collector).up().toy(YT).label('$R_C$', loc='top')); d.add(elm.Resistor().at(Q2.collector).up().toy(YT).label('$R_C$', loc='bottom')); rail(d, x0 - .6, x0 + W + .6, YT, '$V_{CC}$')
    for Q, s, o in ((Q1, -1, 'X'), (Q2, 1, 'Y')):
        d.add(elm.Dot().at(Q.collector)); d.add(elm.Line().at(Q.collector).right(.5) if s > 0 else elm.Line().at(Q.collector).left(.5)); d.add(elm.Dot(open=True)); lab(d, (Q.collector[0] + .7 * s, Q.collector[1]), o, 'left' if s > 0 else 'right')
    e1, e2 = Q1.emitter, Q2.emitter
    if RE:
        d.add(elm.Resistor().at(e1).down(1.4).label('$R_E$', loc='top')); e1 = d.here; d.add(elm.Resistor().at(e2).down(1.4).label('$R_E$', loc='bottom')); e2 = d.here
    P = (x0 + W / 2, e1[1] - .4)
    d.add(elm.Line().at(e1).toy(P[1])); d.add(elm.Line().tox(e2[0])); d.add(elm.Line().toy(e2[1])); d.add(elm.Dot().at(P)); lab(d, (P[0] + .2, P[1] + .3), 'P', fs=10)
    d.add(elm.SourceI().at(P).down(1.3).label('$I_{EE}$', loc='bottom')); d.add(elm.Ground())
    d.add(elm.Line().at(Q1.base).left(.4)); d.add(elm.Dot(open=True)); lab(d, (Q1.base[0] - .6, Q1.base[1]), '$V_{in1}$', 'right', c=ACC)
    d.add(elm.Line().at(Q2.base).right(.4)); d.add(elm.Dot(open=True)); lab(d, (Q2.base[0] + .6, Q2.base[1]), '$V_{in2}$', c=ACC)
    if RL == 'tek':
        d.add(elm.Resistor().at(Q1.collector).to(Q2.collector).label('$R_L$', loc='top'))
    elif RL == 'bol':
        A = (x0 + W / 2, 0)
        d.add(elm.Resistor().at(Q1.collector).to(A).label('$R_L/2$', loc='top', fontsize=10)); d.add(elm.Resistor().at(A).to(Q2.collector).label('$R_L/2$', loc='top', fontsize=10))
        d.add(elm.Dot().at(A)); lab(d, (A[0], -.45), T('A (AC toprak)', 'A (AC ground)'), 'center', c=GRN, fs=9)
    return P

# 1) Sayısal örnek: karakteristik ve eğim
dv = np.linspace(-.2, .2, 801)
fig, ax = plt.subplots(figsize=(5.6, 3.2))
ax.plot(dv * 1e3, dout(dv, R=1e3, I=I1), color=COB, lw=2)
ax.plot(dv * 1e3, np.clip(-19.23 * dv, -1.15, 1.15), color=ACC, lw=1.3, ls='--', label=T('eğim ≈ −19,2', 'slope ≈ −19.2'))
for yy in (1, -1): ax.axhline(yy, color=GRY, lw=.6, ls=':')
ax.text(-195, .86, '+1 V', fontsize=9, color=GRY); ax.text(150, -1.15, '−1 V', fontsize=9, color=GRY)
ax.set_ylim(-1.3, 1.3); ax.set_xlabel('$V_{in1} - V_{in2}$ (mV)'); ax.set_ylabel('$V_X - V_Y$ (V)'); ax.legend(frameon=False, loc='upper right'); F(ax)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e2-11-ornek{SUF}.svg"))

# 2) İki eş direnç: orta nokta sabit
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
d.add(elm.Dot(open=True).at((0, 0))); lab(d, (-.2, 0), '$V_0 + \\Delta V$', 'right', c=ACC)
d.add(elm.Resistor().at((0, 0)).right(2.4).label('$R$', loc='top')); d.add(elm.Dot()); lab(d, (2.4, -.45), T('P: sabit', 'P: constant'), 'center', c=GRN, fs=10)
d.add(elm.Resistor().right(2.4).label('$R$', loc='top')); d.add(elm.Dot(open=True)); lab(d, (5.0, 0), '$V_0 - \\Delta V$', c=ACC)
lab(d, (2.4, .9), '$I = \\Delta V / R$ →', 'center', c=COB, fs=10)
save_sd(d, str(OUT / f"e2-11-direnc{SUF}.svg"))

# 3) Emetör dejenerasyonlu çift ve yarım devre
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
pair(d, 0, RE=True)
Q = Npn(d, (9.0, 0)); d.add(elm.Resistor().at(Q.collector).up(1.8).label('$R_C$', loc='bottom')); rail(d, 8.4, 9.6, d.here[1], '$V_{CC}$')
d.add(elm.Dot().at(Q.collector)); d.add(elm.Line().at(Q.collector).right(.6)); d.add(elm.Dot(open=True)); lab(d, (9.8, 0), '$v_X$')
d.add(elm.Line().at(Q.base).left(.4)); d.add(elm.Dot(open=True)); lab(d, (Q.base[0] - .6, Q.base[1]), '$v_{in1}$', 'right', c=ACC)
d.add(elm.Resistor().at(Q.emitter).down(1.4).label('$R_E$', loc='bottom')); d.add(elm.Ground())
lab(d, (1.5, -5.6), T('(a) emetör dejenerasyonlu çift', '(a) pair with emitter degeneration'), 'center', c=GRY, fs=10)
lab(d, (9.0, -5.6), T('(b) yarım devre', '(b) half circuit'), 'center', c=GRY, fs=10)
save_sd(d, str(OUT / f"e2-11-dejenere{SUF}.svg"))

# 4) Dejenerasyonun karakteristiğe etkisi
dv = np.linspace(-.4, .4, 401)
fig, ax = plt.subplots(figsize=(5.8, 3.3))
for RE, c, ls in ((0, COB, '-'), (200, ACC, '--'), (500, GRN, '-.')):
    y = np.array([1e3 * (I1 - 2 * ic1(v, RE)) for v in dv]); ax.plot(dv * 1e3, y, color=c, lw=2, ls=ls, label=f'$R_E$ = {RE} Ω')
ax.axhline(0, color=GRY, lw=.5); ax.axvline(0, color=GRY, lw=.5)
ax.set_xlabel('$V_{in1} - V_{in2}$ (mV)'); ax.set_ylabel('$V_X - V_Y$ (V)'); ax.legend(frameon=False, loc='upper right', fontsize=9); F(ax)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e2-11-dejkar{SUF}.svg"))

# 5) X–Y arasına R_L
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
pair(d, 0, RL='tek', W=3.6); pair(d, 10.0, RL='bol', W=3.6)
lab(d, (1.8, -4.4), T('(a) X ile Y arasında $R_L$', '(a) $R_L$ between X and Y'), 'center', c=GRY, fs=10)
lab(d, (11.8, -4.4), T('(b) $R_L = R_L/2 + R_L/2$: orta nokta A AC toprak', '(b) $R_L = R_L/2 + R_L/2$: midpoint A is AC ground'), 'center', c=GRY, fs=10)
save_sd(d, str(OUT / f"e2-11-rl{SUF}.svg"))

# 6) R_L yarım devresi ve r_o
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
Q = Npn(d, (0, 0)); d.add(elm.Ground().at(Q.emitter)); d.add(elm.Resistor().at(Q.collector).up(1.8).label('$R_C$', loc='top')); rail(d, -.6, .6, d.here[1], '$V_{CC}$')
d.add(elm.Dot().at(Q.collector)); d.add(elm.Line().at(Q.collector).right(1.2)); d.add(elm.Dot()); d.add(elm.Resistor().down(1.8).label('$R_L/2$', loc='bottom')); d.add(elm.Ground())
d.add(elm.Line().at((1.2, 0)).right(.6)); d.add(elm.Dot(open=True)); lab(d, (2.0, 0), '$v_X$')
d.add(elm.Line().at(Q.base).left(.4)); d.add(elm.Dot(open=True)); lab(d, (Q.base[0] - .6, Q.base[1]), '$v_{in1}$', 'right', c=ACC)
lab(d, (.6, -2.8), '$A_v = -g_m (R_C \\parallel R_L/2)$', 'center')
save_sd(d, str(OUT / f"e2-11-rlyarim{SUF}.svg"))
