"""E2-06 şekilleri: iki kaynak izleyiciyi kutuplayan akım aynası, paralel transistörlerle kat ve kesir alma, PMOS akım aynası (birim transistörler), bipolar akım aynası ve baz akımı hatası, ödev sorusu."""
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

# 1) İki kaynak izleyiciyi kutuplayan ayna
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
YT = 4.4
M1, Dn, gx = ndiode(d, 3.0); iref(d, Dn, 2.6, '$I_{ref}$ = 50 µA')
M2 = Fet(d, (6.4, 0), a='drain'); d.add(elm.Ground().at(M2.source)); lab(d, (6.75, -.9), '$M_2$')
d.add(elm.Line().at(M1.gate).tox(M2.gate[0]))
M3 = NF(d, (-.4, 0)); d.add(elm.Ground().at(M3.source)); lab(d, (-.75, -.9), '$M_3$', 'right')
d.add(elm.Line().at(M3.gate).right(.4)); d.add(elm.Line().toy(Dn[1] - .0)); d.add(elm.Line().tox(Dn[0]))
for M, x, n, I, side in ((M2, 6.4, 1, '100', 1), (M3, -.4, 2, '200', -1)):
    S = Fet(d, (x, 1.9), a='source'); d.add(elm.Line().at(M.drain).toy(S.source[1])); d.add(elm.Line().at(S.drain).toy(YT)); rail(d, x - .5, x + .5, YT)
    vin(d, S.gate); o = (x, 1.2); d.add(elm.Dot().at(o)); d.add(elm.Line().at(o).right(.7)); d.add(elm.Dot(open=True)); lab(d, (x + .9, 1.2), f'$V_{{out{n}}}$')
    lab(d, (x + .2, .55), f'{I} µA', c=COB, fs=10)
lab(d, (6.75, -1.5), '$(W/L)_2 = 2(W/L)_1$', fs=10, c=GRY); lab(d, (-.75, -1.5), '$(W/L)_3 = 4(W/L)_1$', 'right', fs=10, c=GRY)
save_sd(d, str(OUT / f"e2-06-sf{SUF}.svg"))

# 2) Paralel transistörler: (a) 2 I_ref, (b) I_ref / 2
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
M1, Dn, gx = ndiode(d, 0); iref(d, Dn, 2.4)
M2 = Fet(d, (3.2, 0), a='drain'); d.add(elm.Ground().at(M2.source)); lab(d, (3.55, -.9), '$M_2$')
M3 = Fet(d, (5.4, 0), a='drain'); d.add(elm.Ground().at(M3.source)); lab(d, (5.75, -.9), '$M_3$')
d.add(elm.Line().at(M1.gate).tox(M2.gate[0]))
yb = M2.source[1] - 1.0; x0 = M2.gate[0] - .35
d.add(elm.Dot().at((x0, M1.gate[1]))); d.add(elm.Line().at((x0, M1.gate[1])).toy(yb)); d.add(elm.Line().tox(M3.gate[0] - .35)); d.add(elm.Line().toy(M3.gate[1])); d.add(elm.Line().tox(M3.gate[0]))
d.add(elm.Line().at(M2.drain).up(.6)); d.add(elm.Line().tox(M3.drain[0])); d.add(elm.Line().at(M3.drain).up(.6))
d.add(elm.Line().at((4.3, .6)).up(.6)); d.add(elm.Dot(open=True)); lab(d, (4.5, 1.35), '$I_{out} = 2I_{ref}$ ↓', c=COB)
d.add(elm.Dot().at((4.3, .6)))
lab(d, (2.6, -3.7), T('(a) eş $M_2$ ve $M_3$ paralel: $2I_{ref}$', '(a) identical $M_2$ and $M_3$ in parallel: $2I_{ref}$'), 'center', c=GRY, fs=10)
X = .8; Y = -7.0
A, Dn, _ = ndiode(d, X, Y, name="$M_1'$"); B, Dn2, gx2 = ndiode(d, X + 2.9, Y, name='$M_1$')
d.add(elm.Line().at(Dn).tox(Dn2[0])); iref(d, (X + 1.45, Dn[1]), Y + 2.4); d.add(elm.Dot().at((X + 1.45, Dn[1])))
C = Fet(d, (X + 5.6, Y), a='drain'); d.add(elm.Ground().at(C.source)); lab(d, (X + 5.95, Y - .9), '$M_2$')
d.add(elm.Line().at(B.gate).tox(C.gate[0])); d.add(elm.Line().at(C.drain).up(.6)); d.add(elm.Dot(open=True)); lab(d, (X + 5.8, Y + .85), '$I_{ref}/2$ ↓', c=COB)
lab(d, (2.6, Y - 3.7), T('(b) iki eş diyot bağlı transistör paralel: $I_{ref}/2$', '(b) two identical diode-connected devices in parallel: $I_{ref}/2$'), 'center', c=GRY, fs=10)
save_sd(d, str(OUT / f"e2-06-paralel{SUF}.svg"))

# 3) PMOS akım aynası ve CS yükü, birim transistörlerle
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
YT = 2.0
def pdiode(d, x, name):
    P = PFr(d, (x, YT)); lab(d, (x - .35, YT - .9), name, 'right')
    d.add(elm.Line().at(P.drain).down(.5)); Dp = d.here; d.add(elm.Dot())
    gx = P.gate[0] + .4; d.add(elm.Line().at(P.gate).tox(gx)); d.add(elm.Line().toy(Dp[1])); d.add(elm.Line().tox(x)); d.add(elm.Dot().at((gx, P.gate[1])))
    return P, Dp
Pa, Da = pdiode(d, 0, ''); Pb, Db = pdiode(d, 2.2, ''); rail(d, -.6, 7.0, YT)
d.add(elm.Line().at(Da).tox(Db[0])); d.add(elm.Dot().at((1.1, Da[1])))
d.add(elm.SourceI().at((1.1, Da[1])).down(1.6).label('$I_{ref}$ = 400 µA', loc='bottom', color=GRN).color(GRN)); d.add(elm.Ground())
P2 = PFet(d, (5.4, YT), a='source')
d.add(elm.Line().at(Pb.gate).tox(P2.gate[0]))
d.add(elm.Line().at(P2.drain).down(.6)); o = d.here; lab(d, (5.2, o[1] + .3), '200 µA ↓', 'right', c=COB, fs=10)
N = Fet(d, (5.4, o[1] - .6), a='drain'); d.add(elm.Line().at(o).toy(N.drain[1])); d.add(elm.Ground().at(N.source)); vin(d, N.gate); outd(d, o)
lab(d, (5.75, N.drain[1] - .9), '$M_3$')
for x, m in ((0, '1a'), (2.2, '1b'), (5.4, '2')): lab(d, (x + (.45 if x < 5 else -.45), YT + .4), f'$M_{{{m}}}$' + T(': 1 birim', ': 1 unit'), 'center', fs=10)
lab(d, (2.7, -3.4), T('her birim: W/L = 4 µm / 0,1 µm', 'each unit: W/L = 4 µm / 0.1 µm'), 'center', c=GRY, fs=10)
save_sd(d, str(OUT / f"e2-06-pmos{SUF}.svg"))

# 4) Bipolar akım aynası ve baz akımları
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
Q1 = d.add(elm.BjtNpn(circle=True).theta(0).at((0, 0)).anchor('collector').reverse()); d.add(elm.Ground().at(Q1.emitter)); lab(d, (-.5, -.7), '$Q_1$', 'right')
d.add(elm.Line().at(Q1.collector).up(.6)); Dn = d.here; d.add(elm.Dot()); iref(d, Dn, 2.6)
bx = Q1.base[0] + .5; d.add(elm.Line().at(Q1.base).tox(bx)); d.add(elm.Line().toy(Dn[1])); d.add(elm.Line().tox(0)); d.add(elm.Dot().at((bx, Q1.base[1])))
Q2 = Npn(d, (3.6, 0)); d.add(elm.Ground().at(Q2.emitter)); lab(d, (4.1, -.7), '$Q_2$')
d.add(elm.Line().at(Q1.base).tox(Q2.base[0])); d.add(elm.Line().at(Q2.collector).up(.8)); d.add(elm.Dot(open=True)); lab(d, (3.8, .55), '$I_{C2}$ ↓', c=COB)
lab(d, (bx + .9, Q1.base[1] + .35), '← $I_{B1}$', 'center', c=ACC, fs=10); lab(d, (Q2.base[0] - .35, Q2.base[1] - .35), '$I_{B2}$ →', 'center', c=ACC, fs=10)
lab(d, (1.8, -2.6), '$I_{C2} / I_{C1} = I_{S2} / I_{S1}$', 'center')
save_sd(d, str(OUT / f"e2-06-bjt{SUF}.svg"))

# 5) Baz akımı hatası
fig, ax = plt.subplots(figsize=(6.2, 3.4))
beta = np.linspace(20, 300, 300)
for n, c in ((1, COB), (4, ACC)):
    ax.plot(beta, 100 * (1 / (1 + (1 + n) / beta) - 1), color=c, lw=2, label=f'$n = {n}$')
ax.set_xlabel(r'$\beta$'); ax.set_ylabel(T('$I_{C2}$ hatası (%)', '$I_{C2}$ error (%)'))
ax.axvline(100, color=GRY, lw=.8, ls=':'); ax.set_ylim(-22, 0); ax.legend(frameon=False, title=T('oran $n = I_{S2}/I_{S1}$', 'ratio $n = I_{S2}/I_{S1}$'))
ax.set_title(T(r'$I_{C2} = n I_{ref} / [1 + (1+n)/\beta]$', r'$I_{C2} = n I_{ref} / [1 + (1+n)/\beta]$'), fontsize=11)
if LANG == 'tr': ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, p: DEC(f'{v:g}')))
clean(ax); save_mpl(fig, str(OUT / f"e2-06-beta{SUF}.svg"))

# 6) Ödev: toprağa akan referans ile kaynak izleyiciyi kutuplamak
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
d.add(elm.Dot(open=True).at((0, 1.4))); d.add(elm.SourceI().at((0, 1.4)).down(1.6).label('$I_{ref}$', loc='bottom', color=GRN).color(GRN)); d.add(elm.Ground())
lab(d, (0, 1.9), '?', 'center', c=ACC, fs=16)
S = Fet(d, (3.6, 2.2), a='drain'); rail(d, 3.1, 4.1, 2.2); vin(d, S.gate)
d.add(elm.Line().at(S.source).down(.3)); o = d.here; outd(d, o)
d.add(elm.SourceI().at(o).down(1.6).label('$I_1 = ?$', loc='bottom')); d.add(elm.Ground())
save_sd(d, str(OUT / f"e2-06-odev{SUF}.svg"))
