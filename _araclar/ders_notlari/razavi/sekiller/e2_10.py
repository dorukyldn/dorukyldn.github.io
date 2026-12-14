"""E2-10 şekilleri: küçük diferansiyel değişimle kazanç, kuyruk düğümünün sabit kalması (AC toprak), küçük sinyal modeli ve yarım devre, V_P kaymasının ikinci dereceden olması."""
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

# 1) Küçük ±ΔV ile kazanç
fig, ax = plt.subplots(figsize=(5.6, 3.3))
dv = np.linspace(-.15, .15, 801)
ax.plot(dv * 1e3, dout(dv), color=COB, lw=2)
d0 = .012; y0 = dout(np.array([2 * d0]))[0]
ax.plot([0, 2 * d0 * 1e3], [0, 0], color=ACC, lw=2); ax.plot([2 * d0 * 1e3] * 2, [0, y0], color=GRN, lw=2)
ax.annotate(T('giriş: $2\\Delta V$', 'input: $2\\Delta V$'), (d0 * 1e3, 0), (35, .15), color=ACC, fontsize=10, arrowprops=dict(arrowstyle='->', color=ACC))
ax.annotate(T('çıkış: $-R_C I_{EE}\\,2\\Delta V/(2V_T)$', 'output: $-R_C I_{EE}\\,2\\Delta V/(2V_T)$'), (2 * d0 * 1e3, y0 / 2), (45, -.12), color=GRN, fontsize=10, arrowprops=dict(arrowstyle='->', color=GRN))
ax.axhline(0, color=GRY, lw=.5); ax.axvline(0, color=GRY, lw=.5)
ax.set_xlabel('$V_{in1} - V_{in2}$ (mV)'); ax.set_ylabel('$V_X - V_Y$ (V)'); F(ax)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e2-10-kazanc{SUF}.svg"))

# 2) Kuyruk düğümü sabit
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
YT = 2.6; Q1 = Npn(d, (0, 0)); Q2 = Nr(d, (2.4, 0))
d.add(elm.Resistor().at(Q1.collector).up().toy(YT).label('$R_C$', loc='top')); d.add(elm.Resistor().at(Q2.collector).up().toy(YT).label('$R_C$', loc='bottom')); rail(d, -.6, 3.0, YT, '$V_{CC}$')
for Q, s, o in ((Q1, -1, 'X'), (Q2, 1, 'Y')):
    d.add(elm.Dot().at(Q.collector)); d.add(elm.Line().at(Q.collector).right(.5) if s > 0 else elm.Line().at(Q.collector).left(.5)); d.add(elm.Dot(open=True)); lab(d, (Q.collector[0] + .7 * s, Q.collector[1]), o, 'left' if s > 0 else 'right')
P = (1.2, Q1.emitter[1] - .4)
d.add(elm.Line().at(Q1.emitter).toy(P[1])); d.add(elm.Line().tox(Q2.emitter[0])); d.add(elm.Line().toy(Q2.emitter[1])); d.add(elm.Dot().at(P))
d.add(elm.SourceI().at(P).down(1.4).label('$I_{EE}$', loc='bottom')); d.add(elm.Ground())
d.add(elm.Line().at(Q1.base).left(.4)); d.add(elm.Dot(open=True)); lab(d, (Q1.base[0] - .6, Q1.base[1]), '$V_0 + \\Delta V$', 'right', c=ACC)
d.add(elm.Line().at(Q2.base).right(.4)); d.add(elm.Dot(open=True)); lab(d, (Q2.base[0] + .6, Q2.base[1]), '$V_0 - \\Delta V$', c=ACC)
lab(d, (P[0] - .65, P[1] - .45), T('P: sabit', 'P: constant'), 'right', c=GRN, fs=10)
lab(d, (-.2, .45), '$I_{EE}/2 + \\Delta I$', 'right', fs=10, c=COB); lab(d, (2.6, .45), '$I_{EE}/2 - \\Delta I$', fs=10, c=COB)
save_sd(d, str(OUT / f"e2-10-vp{SUF}.svg"))

# 3) Küçük sinyal modeli: P AC toprakta, iki yarım
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
def half(x, s, n):
    """s=-1 sol yarım (giriş solda), s=+1 sağ yarım."""
    B = (x + 2.2 * s, 0); C = (x, 0)
    d.add(elm.Dot(open=True).at((B[0] + .9 * s, 0))); lab(d, (B[0] + 1.1 * s, 0), f'$v_{{in{n}}}$', 'right' if s < 0 else 'left', c=ACC)
    d.add(elm.Line().at((B[0] + .9 * s, 0)).tox(B[0])); d.add(elm.Dot().at(B))
    d.add(elm.Resistor().at(B).down(2.0).label(f'$r_{{\\pi{n}}}$', loc='top' if s < 0 else 'bottom'))
    lab(d, (B[0] - .55 * s, -.55), '+', 'center', fs=10); lab(d, (B[0] - .55 * s, -1.45), '−', 'center', fs=10); lab(d, (B[0] - .85 * s, -1.0), f'$v_{{\\pi{n}}}$', 'center', fs=10)
    d.add(elm.SourceControlledI().at(C).down(2.0).label(f'$g_{{m{n}}} v_{{\\pi{n}}}$', loc='bottom' if s < 0 else 'top'))
    d.add(elm.Resistor().at(C).up(1.8).label('$R_C$', loc='bottom' if s < 0 else 'top')); d.add(elm.Ground().theta(180) if False else elm.Line().left(.3)); d.add(elm.Line().right(.6))
    d.add(elm.Dot().at(C)); d.add(elm.Line().at(C).right(.6 * -s)); d.add(elm.Dot(open=True)); lab(d, (C[0] - .8 * s, 0), 'X' if n == 1 else 'Y', 'right' if s > 0 else 'left')
    return B
B1 = half(0, -1, 1); B2 = half(4.6, 1, 2)
d.add(elm.Line().at((B1[0], -2.0)).tox(B2[0])); d.add(elm.Dot().at((2.3, -2.0))); d.add(elm.Line().at((2.3, -2.0)).down(.3)); d.add(elm.Ground())
lab(d, (2.3, -1.65), T('P (AC toprak)', 'P (AC ground)'), 'center', c=GRN, fs=10)
lab(d, (2.3, 2.15), T('her iki $R_C$ AC toprağa ($V_{CC}$)', 'both $R_C$ to AC ground ($V_{CC}$)'), 'center', c=GRY, fs=9)
save_sd(d, str(OUT / f"e2-10-ssm{SUF}.svg"))

# 4) Yarım devre
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
Q = Npn(d, (0, 0)); d.add(elm.Ground().at(Q.emitter)); d.add(elm.Resistor().at(Q.collector).up(1.8).label('$R_C$', loc='bottom')); rail(d, -.6, .6, d.here[1], '$V_{CC}$')
d.add(elm.Dot().at(Q.collector)); d.add(elm.Line().at(Q.collector).right(.6)); d.add(elm.Dot(open=True)); lab(d, (.8, 0), '$v_X$')
d.add(elm.Line().at(Q.base).left(.4)); d.add(elm.Dot(open=True)); lab(d, (Q.base[0] - .6, Q.base[1]), '$v_{in1}$', 'right', c=ACC)
lab(d, (0, -2.6), '$v_X / v_{in1} = -g_m R_C$', 'center')
save_sd(d, str(OUT / f"e2-10-yarim{SUF}.svg"))

# 5) V_P kayması ikinci derecedendir
fig, ax = plt.subplots(figsize=(5.4, 3.0))
d1 = np.linspace(0, .03, 300); dvbe = VT * np.log(2 / (1 + np.exp(-2 * d1 / VT)))
ax.plot(d1 * 1e3, (d1 - dvbe) * 1e3, color=COB, lw=2, label=T('tam', 'exact'))
ax.plot(d1 * 1e3, d1**2 / (2 * VT) * 1e3, color=ACC, lw=1.4, ls='--', label='$\\Delta V^2/(2V_T)$')
ax.set_xlabel('$\\Delta V$ (mV)'); ax.set_ylabel(T('$V_P$ değişimi (mV)', 'change in $V_P$ (mV)')); ax.legend(frameon=False); F(ax)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e2-10-vpkayma{SUF}.svg"))
