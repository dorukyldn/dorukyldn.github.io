"""E2-23 şekilleri: yüksek hızlı devre uygulamaları, ortak bazlı ve ortak kapılı katmanın kapasitansları, akım kaynağı yüklü CG örneği, dejenere transistörün çıkış direnci ve kutup frekansları."""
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
def voutl(d, xy, l=2.0):
    d.add(elm.Line().at(xy).right(l)); d.add(elm.Dot(open=True)); lab(d, (xy[0] + l + .2, xy[1]), '$V_{out}$', fs=11)

# 1) Uygulamalar: kablolu ve kablosuz yüksek hızlı bağlantılar
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=2)
d.add(dsp.Box(w=2.4, h=1.2).at((0, 0)).anchor('W').label(T('çip A\n(verici)', 'chip A\n(transmitter)'), fontsize=10))
d.add(dsp.Arrow().at((2.4, 0)).right(3.6).color(ACC)); lab(d, (4.2, .75), T('kart yolu / kablo (kayıplı, bozucu)', 'board trace / cable (lossy, distorting)'), 'center', c=ACC, fs=9)
d.add(dsp.Box(w=2.4, h=1.2).at((6.0, 0)).anchor('W').label(T('çip B\n(alıcı)', 'chip B\n(receiver)'), fontsize=10))
lab(d, (4.2, -1.3), T('(a) kablolu: 50–112 Gb/s, işlemci–bellek, veri merkezi rafları', '(a) wireline: 50–112 Gb/s, processor–memory, data-center racks'), 'center', c=GRY, fs=10)
y = -4.0
d.add(dsp.Box(w=2.4, h=1.2).at((0, y)).anchor('W').label(T('baz istasyonu\nya da konsol', 'base station\nor console'), fontsize=10)); A1 = d.here
d.add(dsp.Antenna().at((1.2, y + .6)))
d.add(dsp.Box(w=2.4, h=1.2).at((6.0, y)).anchor('W').label(T('ev ya da\nVR başlığı', 'home or\nVR headset'), fontsize=10)); d.add(dsp.Antenna().at((7.2, y + .6)))
d.add(elm.Arc2(arrow='<->', k=.25).at((2.0, y + 1.6)).to((6.4, y + 1.6)).color(ACC)); lab(d, (4.2, y + 2.3), T('60 GHz taşıyıcı, çok yüksek veri hızı', '60 GHz carrier, very high data rate'), 'center', c=ACC, fs=9)
lab(d, (4.2, y - 1.3), T('(b) kablosuz: yüksek çözünürlüklü video, sanal gerçeklik', '(b) wireless: high-definition video, virtual reality'), 'center', c=GRY, fs=10)
save_sd(d, str(OUT / f"e2-23-uygulama{SUF}.svg"))

# 2) CB ve CG: kapasitanslar ve düğüm dirençleri
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
for x, mos in ((0, False), (9.0, True)):
    if mos:
        M = Fet(d, (x, 0), a='drain'); top, src, gt = M.drain, M.source, M.gate
        RL, RS, Cin, Cout, Rin = '$R_D$', '$R_S$', '$C_{SB} + C_{GS}$', '$C_{DB} + C_{GD}$', '$R_S \\| (1/g_m)$'
    else:
        Q = Npn(d, (x, 0)); top, src, gt = Q.collector, Q.emitter, Q.base
        RL, RS, Cin, Cout, Rin = '$R_C$', '$R_E$', '$C_\\pi$', '$C_\\mu + C_{CS}$', '$R_E \\| (1/g_m)$'
    d.add(elm.Line().at(gt).left(.5)); lab(d, (gt[0] - .6, gt[1]), '$V_b$', 'right', fs=11)
    d.add(elm.Resistor().at(top).up().toy(2.6).label(RL, loc='bottom')); rail(d, x - .6, x + .6, 2.6, '$V_{DD}$' if mos else '$V_{CC}$')
    d.add(elm.Dot().at(top)); voutl(d, top, 2.4)
    Sn = (x, src[1] - .6); d.add(elm.Line().at(src).toy(Sn[1])); d.add(elm.Dot().at(Sn))
    d.add(elm.Resistor().at(Sn).left(2.6).label(RS, loc='top')); d.add(elm.Dot(open=True)); lab(d, (Sn[0] - 2.8, Sn[1]), '$V_{in}$', 'right', c=ACC, fs=11)
    cg(d, (Sn[0] + 1.0, Sn[1]), Sn[1] - 1.5, Cin, c=GRN)
    d.add(elm.Line().at(Sn).toy(Sn[1] - 1.5)); lab(d, (x, Sn[1] - 1.8), T('kutuplama', 'bias'), 'center', c=GRY, fs=9)
    cg(d, (top[0] + 1.4, top[1]), top[1] - 1.3, Cout, c=GRN)
    lab(d, (Sn[0] - 1.3, Sn[1] - .75), T('girişte $R = $', 'input: $R = $') + Rin, 'center', c=COB, fs=10)
    lab(d, (x + .2, -5.0), T('(b) ortak kapılı', '(b) common gate') if mos else T('(a) ortak bazlı', '(a) common base'), 'center', c=GRY, fs=10)
save_sd(d, str(OUT / f"e2-23-cbcg{SUF}.svg"))

# 3) Akım kaynağı yüklü CG örneği (sadeleştirilmiş)
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
M = Fet(d, (0, 0), a='drain'); bias(d, M.gate, '$V_{b1}$'); lab(d, (.9, -.3), '$M_1$', fs=11)
P = PFet(d, (0, 2.8), a='source'); rail(d, -.6, .6, 2.8); d.add(elm.Line().at(P.drain).toy(0)); bias(d, P.gate, '$V_{b2}$'); lab(d, (.9, 2.4), '$M_2$', fs=11)
d.add(elm.Dot().at(M.drain)); voutl(d, M.drain, 5.0)
d.add(elm.Line().at((.6, 2.8)).tox(2.0).color(ACC)); d.add(elm.Resistor().down().toy(M.drain[1]).label('$r_{o2}$', loc='bottom', color=ACC).color(ACC)); d.add(elm.Dot().at((2.0, M.drain[1])))
d.add(elm.Resistor().at((2.0, M.drain[1])).down().toy(M.source[1] - .3).label('$r_{o1}$', loc='bottom', color=ACC).color(ACC)); d.add(elm.Line().tox(0).color(ACC))
cg(d, (3.6, M.drain[1]), M.drain[1] - 1.4, '$C_{DB1} + C_{GD1} + C_{DB2} + C_{GD2}$', c=GRN)
Sn = (0, M.source[1] - .3); d.add(elm.Dot().at(Sn))
d.add(elm.Resistor().at(Sn).left(2.6).label('$R_S$', loc='top')); d.add(elm.Dot(open=True)); lab(d, (-2.8, Sn[1]), '$V_{in}$', 'right', c=ACC, fs=11)
d.add(elm.Line().at(Sn).toy(Sn[1] - .7)); d.add(elm.Line().right(1.0)); cg(d, (1.0, Sn[1] - .7), Sn[1] - 2.0, '$C_{SB1} + C_{GS1}$', c=GRN); Sn = (0, Sn[1] - .7)
d.add(elm.Line().at(Sn).toy(Sn[1] - 1.5)); lab(d, (0, Sn[1] - 1.8), T('kutuplama', 'bias'), 'center', c=GRY, fs=9)
lab(d, (8.6, 1.4), T('$C_{GS2}$, $C_{SB2}$: iki ucu da AC toprak', '$C_{GS2}$, $C_{SB2}$: both ends AC ground'), 'center', c=GRY, fs=10)
save_sd(d, str(OUT / f"e2-23-cgornek{SUF}.svg"))

# 4) Çıkış düğümünden aşağı bakış: dejenere transistör
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
M = Fet(d, (0, 0), a='drain'); bias(d, M.gate, '$V_{b1}$')
d.add(elm.Line().at(M.drain).up(.8)); d.add(elm.Dot(open=True)); T0 = d.here
d.add(elm.Arrow().at((T0[0] + 1.6, T0[1] + .2)).down(1.0).color(COB)); lab(d, (T0[0] + 1.9, T0[1] - .2), '$R_{out1} = (1 + g_{m1} r_{o1}) R_S + r_{o1}$', fs=11, c=COB)
Sn = (0, M.source[1] - .5); d.add(elm.Line().at(M.source).toy(Sn[1])); d.add(elm.Dot().at(Sn))
d.add(elm.Resistor().at(Sn).down(1.6).label('$R_S$', loc='bottom')); d.add(elm.Ground())
d.add(elm.Line().at(Sn).right(1.4).color(GRY)); d.add(elm.Capacitor().down(1.6).label('$C_{SB1} + C_{GS1}$', loc='bottom', color=GRY, fontsize=10).color(GRY)); d.add(elm.Ground().color(GRY))
lab(d, (2.2, Sn[1] - 2.6), T('gri: ihmal edilen kapasitans (yaklaşım)', 'gray: capacitance neglected (approximation)'), 'left', c=GRY, fs=9)
save_sd(d, str(OUT / f"e2-23-rout{SUF}.svg"))

# 5) Kendi örneğimiz: çıkış kutbu R_S ile
gm, ro, Ci, Co = 5e-3, 10e3, 30e-15, 30e-15
RS = np.logspace(0, 4, 300)
Rin = 1 / (1 / RS + gm); R1 = (1 + gm * ro) * RS + ro; Ro = 1 / (1 / R1 + 1 / ro)
fig, ax = plt.subplots(figsize=(5.8, 3.0))
ax.loglog(RS, 1 / (2 * np.pi * Rin * Ci) / 1e9, color=COB, lw=1.6, label=T('giriş kutbu', 'input pole'))
ax.loglog(RS, 1 / (2 * np.pi * Ro * Co) / 1e9, color=ACC, lw=1.6, label=T('çıkış kutbu', 'output pole'))
ax.axvline(50, color=GRY, lw=.8, ls=':'); ax.text(56, 300, '$R_S$ = 50 Ω', fontsize=9, color=GRY)
ax.set_xlabel('$R_S$ (Ω)'); ax.set_ylabel(T('kutup frekansı (GHz)', 'pole frequency (GHz)')); ax.legend(fontsize=8, frameon=False, loc='center right'); clean(ax); F(ax)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e2-23-kutup{SUF}.svg"))
