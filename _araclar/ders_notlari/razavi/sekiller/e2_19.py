"""E2-19 şekilleri: Miller teoremi, geri besleme direnci ve kapasitörünün ayrıştırılması, CS katmanında Miller çarpımı, bipolar transistörün kapasitansları ve yüksek frekans modeli."""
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
K, ISS, RD, VTH = 10e-3, 1e-3, 1e3, .4    # VARSAYIM: k = μnCox W/L (A/V²)
DVM = np.sqrt(2 * ISS / K)
def did(dv, valid=True):
    x = np.asarray(dv, float); r = .5 * K * x * np.sqrt(np.clip(4 * ISS / K - x**2, 0, None))
    return np.where(np.abs(x) <= DVM, r, np.sign(x) * ISS) if valid else r
def mospair(d, x0, mode='denge', W=3.0):
    YT = 2.6; M1 = Fet(d, (x0, 0), a='drain'); M2 = NF(d, (x0 + W, 0))
    d.add(elm.Resistor().at(M1.drain).up().toy(YT).label('$R_D$', loc='top')); d.add(elm.Resistor().at(M2.drain).up().toy(YT).label('$R_D$', loc='bottom')); rail(d, x0 - .6, x0 + W + .6, YT)
    for M, s, o in ((M1, -1, 'X'), (M2, 1, 'Y')):
        d.add(elm.Dot().at(M.drain)); d.add(elm.Line().at(M.drain).right(.5) if s > 0 else elm.Line().at(M.drain).left(.5)); d.add(elm.Dot(open=True)); lab(d, (M.drain[0] + .7 * s, M.drain[1]), o, 'left' if s > 0 else 'right')
    lab(d, (x0 + .25, -1.2), '$M_1$'); lab(d, (x0 + W - .25, -1.2), '$M_2$', 'right')
    P = (x0 + W / 2, M1.source[1] - .4)
    d.add(elm.Line().at(M1.source).toy(P[1])); d.add(elm.Line().tox(M2.source[0])); d.add(elm.Line().toy(M2.source[1])); d.add(elm.Dot().at(P)); lab(d, (P[0] + .2, P[1] + .3), 'P', fs=10)
    d.add(elm.SourceI().at(P).down(1.3).label('$I_{SS}$', loc='bottom')); d.add(elm.Ground())
    if mode == 'denge':
        xl = M1.gate[0] - .4; d.add(elm.Line().at(M1.gate).tox(xl)); d.add(elm.Dot())
        d.add(elm.Line().at((xl, M1.gate[1])).left(.6)); d.add(elm.Battery().down(1.4).reverse().label('$V_{CM,in}$', loc='top')); d.add(elm.Ground())
        yb = P[1] - 2.3; d.add(elm.Line().at((xl, M1.gate[1])).toy(yb)); d.add(elm.Line().tox(M2.gate[0] + .4)); d.add(elm.Line().toy(M2.gate[1])); d.add(elm.Line().tox(M2.gate[0]))
        lab(d, (x0 + .12, .5), '$I_{SS}/2$ ↓', c=COB, fs=10); lab(d, (x0 + W - .12, .5), '$I_{SS}/2$ ↓', 'right', c=COB, fs=10)
    else:
        d.add(elm.Line().at(M1.gate).left(.4)); d.add(elm.Dot(open=True)); lab(d, (M1.gate[0] - .6, M1.gate[1]), '$V_{in1}$', 'right', c=ACC)
        d.add(elm.Line().at(M2.gate).right(.4)); d.add(elm.Dot(open=True)); lab(d, (M2.gate[0] + .6, M2.gate[1]), '$V_{in2}$', c=ACC)
        if mode == 'kesim':
            lab(d, (x0 + .12, .5), '$I_{SS}$ ↓', c=COB, fs=10); lab(d, (x0 + W - .12, .5), '→ 0', 'right', c=ACC, fs=10)
            lab(d, (x0 - .5, -2.0), '$V_{GS1} = \\sqrt{2I_{SS}/k} + V_{TH}$', 'right', c=GRY, fs=10); lab(d, (x0 + W + .5, -2.0), '$V_{GS2} = V_{TH}$', c=GRY, fs=10)
    return P

def cs(d, x, rg=False, cg=False, cl=False, cm=False):
    YT = 2.6; M = Fet(d, (x, 0), a='drain'); d.add(elm.Ground().at(M.source))
    d.add(elm.Resistor().at(M.drain).up().toy(YT).label('$R_D$', loc='bottom')); rail(d, x - .6, x + .6, YT)
    d.add(elm.Dot().at(M.drain)); d.add(elm.Line().at(M.drain).right(1.6 if cl else .8)); d.add(elm.Dot(open=True)); lab(d, (M.drain[0] + (1.8 if cl else 1.0), M.drain[1]), '$V_{out}$')
    if cl: d.add(elm.Capacitor().at((x + .9, 0)).down(1.3).label('$C_L$', loc='bottom')); d.add(elm.Ground()); d.add(elm.Dot().at((x + .9, 0)))
    g = M.gate
    if rg:
        d.add(elm.Line().at(g).left(.3)); G = d.here; d.add(elm.Dot())
        d.add(elm.Resistor().left(1.8).label('$R_G$', loc='top')); RE = d.here
        if cg: d.add(elm.Capacitor().at(G).down(1.3).label('$C_G$', loc='bottom')); d.add(elm.Ground())
        if cm: d.add(elm.Line().at(G).toy(0)); d.add(elm.Capacitor().tox(x).label('$C_1$', loc='top'))
    else: d.add(elm.Line().at(g).left(1.0)); RE = d.here
    d.add(elm.Dot(open=True).at(RE)); lab(d, (RE[0] - .35, RE[1]), '$V_{in}$', 'right', c=ACC)
    return M

# 1) Miller teoremi
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
for x0, eq in ((0, False), (7.5, True)):
    d.add(elm.Line().at((x0, 0)).right(4.4)); d.add(elm.Line().down(1.8)); d.add(elm.Line().left(4.4)); d.add(elm.Line().up(1.8))
    lab(d, (x0 + 2.2, -.9), T('devrenin geri kalanı', 'rest of the circuit'), 'center', c=GRY, fs=10)
    P, Q = (x0 + .9, 0), (x0 + 3.5, 0)
    for N, n in ((P, 'P'), (Q, 'Q')): d.add(elm.Line().at(N).up(.8)); d.add(elm.Dot()); lab(d, (N[0] - .25 if n == 'P' else N[0] + .25, N[1] + .9), n, 'right' if n == 'P' else 'left', fs=11)
    if not eq:
        d.add(elm.Line().at((P[0], .8)).up(.6)); d.add(elm.ResistorIEC().right().tox(Q[0]).label('$Z_{PQ}$', loc='top')); d.add(elm.Line().down(.6))
    else:
        d.add(elm.Line().at((P[0], .8)).tox(x0 - .7)); d.add(elm.ResistorIEC().down().toy(-1.4).label('$Z_P$', loc='top')); d.add(elm.Ground())
        d.add(elm.Line().at((Q[0], .8)).tox(x0 + 5.1)); d.add(elm.ResistorIEC().down().toy(-1.4).label('$Z_Q$', loc='bottom')); d.add(elm.Ground())
    lab(d, (x0 + .9, .55), '$V_P$', 'right', c=ACC, fs=10); lab(d, (x0 + 3.5, .55), '$V_Q$', 'left', c=ACC, fs=10)
lab(d, (2.2, -3.2), T('(a) P ile Q arasında yüzen empedans', '(a) floating impedance between P and Q'), 'center', c=GRY, fs=10)
lab(d, (9.7, -3.2), '(b) $Z_P = Z_{PQ}/(1 - V_Q/V_P)$, $Z_Q = Z_{PQ}/(1 - V_P/V_Q)$', 'center', c=GRY, fs=10)
save_sd(d, str(OUT / f"e2-19-teorem{SUF}.svg"))

# 2) Geri besleme elemanlı kuvvetlendirici ve Miller eşdeğeri
def amp(d, x0, el, lbl, eq, y0=0):
    A = d.add(dsp.Amp().at((x0, y0)).right().label('$-10$', 'center', fontsize=10))
    d.add(elm.Line().at(A.input).left(.9)); d.add(elm.Dot(open=True)); lab(d, (A.input[0] - 1.1, y0), '$V_{in}$', 'right', c=ACC)
    d.add(elm.Line().at(A.out).right(.9)); d.add(elm.Dot(open=True)); lab(d, (A.out[0] + 1.1, y0), '$V_{out}$')
    P, Q = (A.input[0] - .5, y0), (A.out[0] + .5, y0); d.add(elm.Dot().at(P)); d.add(elm.Dot().at(Q))
    if not eq:
        d.add(elm.Line().at(P).up(1.2)); d.add((elm.Resistor() if el == 'R' else elm.Capacitor()).right().tox(Q[0]).label(lbl[0], loc='top')); d.add(elm.Line().toy(y0))
    else:
        for N, t, lc in ((P, lbl[1], 'top'), (Q, lbl[2], 'bottom')):
            d.add((elm.Resistor() if el == 'R' else elm.Capacitor()).at(N).down(1.4).label(t, loc=lc)); d.add(elm.Ground())
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
amp(d, 0, 'R', ('$R_F$',), False); amp(d, 7.0, 'R', (None, '$R_F/11$', '$R_F/1{,}1$' if LANG == 'tr' else '$R_F/1.1$'), True)
amp(d, 0, 'C', ('$C_F$',), False, -5.0); amp(d, 7.0, 'C', (None, '$11\\,C_F$', '$1{,}1\\,C_F$' if LANG == 'tr' else '$1.1\\,C_F$'), True, -5.0)
lab(d, (4.8, -2.6), T('(a) geri besleme direnci → girişte $R_F/11$', '(a) feedback resistor → $R_F/11$ at the input'), 'center', c=GRY, fs=10)
lab(d, (4.8, -7.6), T('(b) geri besleme kapasitörü → girişte $11\\,C_F$', '(b) feedback capacitor → $11\\,C_F$ at the input'), 'center', c=GRY, fs=10)
save_sd(d, str(OUT / f"e2-19-geribesleme{SUF}.svg"))

# 3) CS katmanında Miller
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
YT = 2.6; M = Fet(d, (0, 0), a='drain'); d.add(elm.Ground().at(M.source)); d.add(elm.Resistor().at(M.drain).up().toy(YT).label('$R_D$', loc='bottom')); rail(d, -.6, .6, YT)
d.add(elm.Dot().at(M.drain)); d.add(elm.Line().at(M.drain).right(.8)); d.add(elm.Dot(open=True)); lab(d, (1.0, 0), '$V_{out}$')
d.add(elm.Line().at(M.gate).left(.5)); G = d.here; d.add(elm.Dot()); d.add(elm.Line().left(.6)); d.add(elm.Dot(open=True)); lab(d, (G[0] - .8, G[1]), '$V_{in}$', 'right', c=ACC)
d.add(elm.Line().at(G).toy(.9)); d.add(elm.Capacitor().tox(0).label('$C_F$', loc='top')); d.add(elm.Line().toy(0))
x = 8.0; M = Fet(d, (x, 0), a='drain'); d.add(elm.Ground().at(M.source)); d.add(elm.Resistor().at(M.drain).up().toy(YT).label('$R_D$', loc='bottom')); rail(d, x - .6, x + .6, YT)
d.add(elm.Dot().at(M.drain)); d.add(elm.Line().at(M.drain).right(2.0)); d.add(elm.Dot(open=True)); lab(d, (x + 2.2, 0), '$V_{out}$')
d.add(elm.Capacitor().at((x + 1.1, 0)).down(1.3).label('$C_F(1 + 1/(g_m R_D))$', loc='bottom', color=GRN).color(GRN)); d.add(elm.Ground()); d.add(elm.Dot().at((x + 1.1, 0)))
d.add(elm.Line().at(M.gate).left(.5)); G = d.here; d.add(elm.Dot()); d.add(elm.Line().left(.8)); d.add(elm.Dot(open=True)); lab(d, (G[0] - 1.0, G[1]), '$V_{in}$', 'right', c=ACC)
d.add(elm.Capacitor().at(G).down(1.3).color(ACC)); d.add(elm.Ground()); lab(d, (G[0], -3.4), '$C_F(1 + g_m R_D)$', 'center', c=ACC, fs=11)
save_sd(d, str(OUT / f"e2-19-cs{SUF}.svg"))

# 4) Bipolar kapasitansları: yapı ve baz yükü
fig, ax = plt.subplots(1, 2, figsize=(8.4, 2.8))
a = ax[0]
for x0, w, c, t in ((0, 1.2, '#b9c8f7', 'n⁺ (E)'), (1.2, 1.0, '#f7c4b5', 'p (B)'), (2.2, 2.0, '#b9c8f7', 'n (C)')):
    a.add_patch(plt.Rectangle((x0, 0), w, 1.2, fc=c, ec='k', lw=1)); a.text(x0 + w / 2, .6, t, ha='center', va='center', fontsize=10)
for xj, n in ((1.2, '$C_{je}$'), (2.2, '$C_{jc}$')):
    a.add_patch(plt.Rectangle((xj - .1, 0), .2, 1.2, fc='none', ec=ACC, lw=1.5, ls='--')); a.text(xj, 1.35, n, ha='center', color=ACC, fontsize=11)
a.set_xlim(-.2, 4.4); a.set_ylim(-.2, 1.7); a.axis('off'); a.set_title(T('(a) iki jonksiyon kapasitansı', '(a) two junction capacitances'), fontsize=10)
a = ax[1]; xb = np.linspace(0, 1, 50)
a.fill_between(xb, 1 - xb, color=COB, alpha=.25); a.plot(xb, 1 - xb, color=COB, lw=2)
a.axvline(0, color='k', lw=.8); a.axvline(1, color='k', lw=.8); a.text(-.05, -.12, T('E tarafı', 'E side'), ha='center', fontsize=9); a.text(1.0, -.12, T('C tarafı', 'C side'), ha='center', fontsize=9)
a.text(.35, .35, T('depolanan\nelektronlar → $C_b$', 'stored\nelectrons → $C_b$'), color=COB, fontsize=10)
a.set_xlim(-.2, 1.2); a.set_ylim(-.2, 1.1); a.set_xticks([]); a.set_yticks([]); a.set_ylabel(T('elektron yoğunluğu', 'electron density'), fontsize=9); clean(a)
a.set_title(T('(b) bazda difüzyon profili', '(b) diffusion profile in the base'), fontsize=10)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e2-19-yapi{SUF}.svg"))

# 5) Yüksek frekans modeli
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
Y = 2.4; xr, xc, xg, xo, xs = 1.0, 2.6, 4.6, 6.4, 7.8
d.add(elm.Dot(open=True).at((0, Y))); lab(d, (-.2, Y), 'B', 'right')
d.add(elm.Line().at((0, Y)).tox(xc)); d.add(elm.Dot().at((xr, Y))); d.add(elm.Dot().at((xc, Y)))
d.add(elm.Resistor().at((xr, Y)).down().toy(0).label('$r_\\pi$', loc='top'))
d.add(elm.Capacitor().at((xc, Y)).down().toy(0).label('$C_\\pi$', loc='bottom'))
d.add(elm.Line().at((xc, Y)).up(1.2)); d.add(elm.Capacitor().right().tox(xg).label('$C_\\mu$', loc='top')); d.add(elm.Line().toy(Y))
d.add(elm.Line().at((xg, Y)).tox(xs + 1.0)); d.add(elm.Dot(open=True)); lab(d, (xs + 1.2, Y), 'C')
for x in (xg, xo, xs): d.add(elm.Dot().at((x, Y)))
d.add(elm.SourceControlledI().at((xg, Y)).down().toy(0).label('$g_m v_\\pi$', loc='bottom'))
d.add(elm.Resistor().at((xo, Y)).down().toy(0).label('$r_o$', loc='bottom'))
d.add(elm.Line().at((xr, 0)).tox(xo)); d.add(elm.Dot().at((3.6, 0))); d.add(elm.Line().at((3.6, 0)).down(.6)); d.add(elm.Dot(open=True)); lab(d, (3.6, -.95), 'E', 'center')
d.add(elm.Capacitor().at((xs, Y)).down().toy(0).label('$C_{CS}$', loc='bottom')); d.add(elm.Ground())
lab(d, (xr + .35, 1.2), '$v_\\pi$', c=ACC, fs=10)
save_sd(d, str(OUT / f"e2-19-model{SUF}.svg"))

# 6) Kendi notumuz: Miller çarpımıyla giriş kutbu (VARSAYIM: R_S = 1 kΩ, C_F = 10 fF)
av = np.linspace(0, 50, 300); Cin = 10e-15 * (1 + av); fp = 1 / (2 * np.pi * 1e3 * Cin) / 1e9
fig, ax = plt.subplots(figsize=(5.6, 3.0))
ax.plot(av, fp, color=COB, lw=2)
for a in (10, 50):
    f_ = 1 / (2 * np.pi * 1e3 * 10e-15 * (1 + a)) / 1e9; ax.plot(a, f_, 'o', color=ACC); ax.annotate(DEC(f'{f_:.2f} GHz'), (a, f_), xytext=(6, 8), textcoords='offset points', color=ACC, fontsize=9)
ax.set_xlabel(T('kazanç büyüklüğü $g_m R_D$', 'gain magnitude $g_m R_D$')); ax.set_ylabel(T('giriş kutbu (GHz)', 'input pole (GHz)')); ax.set_yscale('log'); F(ax)
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, p: DEC(f'{v:g}')))
fig.tight_layout(); save_mpl(fig, str(OUT / f"e2-19-kutup{SUF}.svg"))
