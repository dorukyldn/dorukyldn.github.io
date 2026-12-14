"""E2-24 şekilleri: tampon olarak izleyici, emetör ve kaynak izleyicinin kapasitansları, küçük sinyal modeli, giriş kapasitansı ve önyükleme (bootstrap), çıkış empedansı."""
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

def cg(d, xy, y2, t, c=COB, side='bottom'):
    d.add(elm.Dot().at(xy)); d.add(elm.Capacitor().at(xy).down().toy(y2).label(t, loc=side, color=c, fontsize=10).color(c)); d.add(elm.Ground())
def voutl(d, xy, l=2.0, t='$V_{out}$'):
    d.add(elm.Line().at(xy).right(l)); d.add(elm.Dot(open=True)); lab(d, (xy[0] + l + .2, xy[1]), t, fs=11)
RG, gm, Cgs, Cgd, Csb = 1e3, 5e-3, 20e-15, 5e-15, 10e-15

# 1) Tampon: CE katmanı + izleyici + 8 ohm hoparlör
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=2)
d.add(dsp.Box(w=3.4, h=1.4).at((-.6, 0)).anchor('W').label(T('CE katmanı\n$A_v = -10$\n$R_C$ = 1 kΩ', 'CE stage\n$A_v = -10$\n$R_C$ = 1 kΩ'), fontsize=10))
d.add(dsp.Arrow().at((2.8, 0)).right(1.4)); d.add(dsp.Box(w=2.2, h=1.4).anchor('W').label(T('tampon\n(izleyici)', 'buffer\n(follower)'), fontsize=10).color(ACC))
d.add(dsp.Arrow().at((6.4, 0)).right(1.4)); d.add(dsp.Box(w=1.8, h=1.4).anchor('W').label(T('hoparlör\n8 Ω', 'speaker\n8 Ω'), fontsize=10))
lab(d, (5.3, -1.3), T('tampon girişi: 8 Ω yerine çok yüksek empedans\ntampon çıkışı: 1 kΩ yerine çok düşük empedans', 'buffer input: much higher impedance than 8 Ω\nbuffer output: much lower impedance than 1 kΩ'), 'center', c=GRY, fs=9)
save_sd(d, str(OUT / f"e2-24-tampon{SUF}.svg"))

# 2) Emetör ve kaynak izleyici: kapasitanslar
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
for x, mos in ((0, False), (9.4, True)):
    if mos:
        M = Fet(d, (x, 0), a='drain'); top, src, gt = M.drain, M.source, M.gate
        RS, Cb, Cbr, Cout, Cx = '$R_G$', '$C_{GD}$', '$C_{GS}$', '$C_{SB}$', '$C_{DB}$'
    else:
        Q = Npn(d, (x, 0)); top, src, gt = Q.collector, Q.emitter, Q.base
        RS, Cb, Cbr, Cout, Cx = '$R_B$', '$C_\\mu$', '$C_\\pi$', '$C_L$', '$C_{CS}$'
    d.add(elm.Line().at(top).toy(1.6)); rail(d, x - .6, x + .6, 1.6, '$V_{DD}$' if mos else '$V_{CC}$')
    lab(d, (x + .3, 1.0), Cx + T(' gider', ' drops out'), fs=9, c=GRY)
    On = (x, src[1] - .5); d.add(elm.Line().at(src).toy(On[1])); d.add(elm.Dot().at(On)); voutl(d, On, 2.8)
    d.add(elm.SourceI().at(On).down(1.6).label('$I_1$', loc='bottom')); d.add(elm.Ground())
    d.add(elm.Line().at(gt).left(.6)); G = d.here; d.add(elm.Dot())
    d.add(elm.Line().at(G).left(1.1)); d.add(elm.Resistor().left(2.0).label(RS, loc='top')); d.add(elm.Dot(open=True)); lab(d, (G[0] - 3.3, G[1]), '$V_{in}$', 'right', c=ACC, fs=11)
    cg(d, (G[0] - .8, G[1]), G[1] - 2.6, Cb, side='top')
    d.add(elm.Line().at(G).toy(On[1]).color(ACC)); d.add(elm.Capacitor().tox(x).label(Cbr, loc='bottom', color=ACC, fontsize=10).color(ACC))
    cg(d, (x + 1.6, On[1]), On[1] - 1.4, Cout)
    lab(d, (x - .6, -5.0), T('(b) kaynak izleyici', '(b) source follower') if mos else T('(a) emetör izleyici; $C_L$: sürülen yük', '(a) emitter follower; $C_L$: driven load'), 'center', c=GRY, fs=10)
save_sd(d, str(OUT / f"e2-24-izleyici{SUF}.svg"))

# 3) Kaynak izleyicinin küçük sinyal modeli
def sfmodel(d, out='$V_{out}$', vx=False, cgd=True, csb=True):
    if not vx:
        d.add(elm.SourceV().at((0, 0)).up(2.4).label('$V_{in}$', loc='top', fontsize=11)); d.add(elm.Ground().at((0, 0)))
    else:
        d.add(elm.Ground().at((0, 0))); d.add(elm.Line().at((0, 0)).up(2.4))
    d.add(elm.Resistor().at((0, 2.4)).tox(2.6).label('$R_G$', loc='top')); d.add(elm.Dot())
    if cgd:
        d.add(elm.Capacitor().at((2.6, 2.4)).down().toy(0).label('$C_{GD}$', loc='bottom', color=COB).color(COB)); d.add(elm.Ground())
    d.add(elm.Line().at((2.6, 2.4)).tox(4.4)); d.add(elm.Capacitor().down(2.0).label('$C_{GS}$', loc='top', color=ACC).color(ACC))
    lab(d, (4.9, 1.6), '+', 'center', fs=10, c=GRY); lab(d, (4.9, .6), '−', 'center', fs=10, c=GRY); lab(d, (5.25, 1.1), '$v_1$', 'center', fs=10, c=GRY)
    S = d.here; d.add(elm.Dot()); d.add(elm.Line().at(S).tox(6.4)); d.add(elm.Dot())
    d.add(elm.SourceControlledI().at((6.4, S[1])).up(2.4).label('$g_m v_1$', loc='bottom')); lab(d, (6.4, S[1] + 2.75), T('AC toprak', 'AC ground'), 'center', fs=9, c=GRY)
    d.add(elm.Line().at(S).down(.6)); Sb = d.here
    if csb:
        d.add(elm.Capacitor().at(Sb).down(1.4).label('$C_{SB}$', loc='bottom', color=COB).color(COB)); d.add(elm.Ground())
    d.add(elm.Line().at(Sb).tox(8.4)); return (8.4, Sb[1])
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
o = sfmodel(d); d.add(elm.Dot(open=True).at(o)); lab(d, (o[0] + .2, o[1]), '$V_{out}$', fs=11)
save_sd(d, str(OUT / f"e2-24-model{SUF}.svg"))

# 4) Önyükleme (bootstrap)
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
for i, (g, t) in enumerate(((None, '$Q = C_1 \\Delta V$'), ('+1', '$Q = 0$'), (T('+0,9', '+0.9'), '$Q = 0{,}1\\, C_1 \\Delta V$'))):
    x = i * 5.6
    d.add(elm.Line().at((x, 0)).right(1.0)); d.add(elm.Dot()); P = d.here
    lab(d, (x - .2, 0), '$\\Delta V$', 'right', c=ACC, fs=11)
    if g is None:
        d.add(elm.Capacitor().at(P).down(1.6).label('$C_1$', loc='bottom')); d.add(elm.Ground())
    else:
        A = d.add(elm.Opamp(leads=False).right().at(P).anchor('in1') if False else dsp.Amp().at(P).anchor('input').right()); lab(d, (P[0] + .75, -.85), g, 'center', fs=10)
        d.add(elm.Line().at(P).up(1.3)); d.add(elm.Capacitor().right(2.0).label('$C_1$', loc='top')); d.add(elm.Line().toy(0)); d.add(elm.Dot())
        d.add(elm.Line().right(.6)); lab(d, (P[0] + 2.8, -.45), ('$\\Delta V$' if g == '+1' else '$0{,}9\\,\\Delta V$').replace('{,}', T('{,}', '.')), 'left', c=ACC, fs=10)
    lab(d, (x + 1.8, -2.4), t.replace('{,}', T('{,}', '.')), 'center', c=COB, fs=11)
save_sd(d, str(OUT / f"e2-24-bootstrap{SUF}.svg"))

# 5) Giriş kapasitansı: Miller ile ayrıştırma
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
M = Fet(d, (0, 0), a='drain'); d.add(elm.Line().at(M.drain).up(.6)); rail(d, -.6, .6, M.drain[1] + .6)
On = (0, M.source[1] - .5); d.add(elm.Line().at(M.source).toy(On[1])); d.add(elm.Dot().at(On)); voutl(d, On, 2.4)
d.add(elm.Resistor().at(On).down(1.6).label('$R_L$', loc='bottom')); d.add(elm.Ground())
d.add(elm.Line().at(M.gate).left(1.2)); G = d.here; d.add(elm.Dot()); d.add(elm.Line().left(.8)); d.add(elm.Dot(open=True)); lab(d, (G[0] - 1.0, G[1]), '$V_{in}$', 'right', c=ACC, fs=11)
d.add(elm.Capacitor().at(G).down().toy(On[1] - 1.6).label('$C_{GD}$', loc='top', color=COB)); d.add(elm.Ground())
cg(d, (G[0] + .6, G[1]), G[1] - 1.6, '', c=GRN)
lab(d, (G[0] + .9, G[1] - 1.0), '$\\dfrac{C_{GS}}{1 + g_m R_L}$'.replace('\\dfrac', '\\frac'), 'left', c=GRN, fs=11)
lab(d, (1.2, -3.4), T('$A_v = \\frac{g_m R_L}{1 + g_m R_L}$ (pozitif, < 1)', '$A_v = \\frac{g_m R_L}{1 + g_m R_L}$ (positive, < 1)'), 'left', c=GRY, fs=10)
save_sd(d, str(OUT / f"e2-24-cin{SUF}.svg"))

# 6) Çıkış empedansı modeli
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
o = sfmodel(d, vx=True, cgd=False, csb=False)
d.add(elm.Dot(open=True).at(o)); d.add(elm.SourceV().at((o[0], o[1] - 2.0)).up().to(o).label('$V_X$', loc='bottom', fontsize=11)); d.add(elm.Ground().at((o[0], o[1] - 2.0)))
d.add(elm.CurrentLabelInline(direction='in').at((o[0] - .8, o[1])).label('$I_X$') ) if False else lab(d, (o[0] - .9, o[1] + .35), '$I_X \\leftarrow$', 'center', fs=10, c=ACC)
save_sd(d, str(OUT / f"e2-24-zout{SUF}.svg"))

# 7) Kendi örneğimiz: kaynak izleyicinin cevabı ve çıkış empedansı
xi = Cgs * Cgd + Cgs * Csb + Cgd * Csb; a = RG * xi / gm; b = RG * Cgd + (Cgs + Csb) / gm
f = np.logspace(8, 11.6, 600); s = 2j * np.pi * f
Hsf = (1 + Cgs * s / gm) / (a * s**2 + b * s + 1)
fig, ax = plt.subplots(1, 2, figsize=(8.4, 3.0))
ax[0].semilogx(f / 1e9, 20 * np.log10(abs(Hsf)), color=COB, lw=1.6)
ax[0].axvline(1 / b / 2 / np.pi / 1e9, color=GRY, lw=.8, ls=':'); ax[0].text(1 / b / 2 / np.pi / 1e9 * .5, -14, T('$1/b$\n(baskın kutup\ntahmini)', '$1/b$\n(dominant-pole\nestimate)'), fontsize=8, color=GRY, ha='right')
ax[0].set_ylim(-20, 3); ax[0].set_xlabel(T('frekans (GHz)', 'frequency (GHz)')); ax[0].set_ylabel('$|V_{out}/V_{in}|$ (dB)'); clean(ax[0]); F(ax[0])
ax[0].set_title(T('(a) gerilim kazancı, $R_G$ = 1 kΩ', '(a) voltage gain, $R_G$ = 1 kΩ'), fontsize=9, color=GRY)
for R, c in ((50, COB), (2000, ACC)):
    Z = (1 + R * Cgs * s) / (gm + Cgs * s); ax[1].loglog(f / 1e9, abs(Z), color=c, lw=1.6, label='$R_G$ = %d Ω' % R)
ax[1].axhline(1 / gm, color=GRY, lw=.8, ls=':'); ax[1].text(.13, 1 / gm * 1.12, '$1/g_m$', fontsize=9, color=GRY)
ax[1].set_xlabel(T('frekans (GHz)', 'frequency (GHz)')); ax[1].set_ylabel('$|Z_{out}|$ (Ω)'); ax[1].legend(fontsize=8, frameon=False); clean(ax[1]); F(ax[1])
ax[1].set_title(T('(b) çıkış empedansı', '(b) output impedance'), fontsize=9, color=GRY)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e2-24-ornek{SUF}.svg"))
