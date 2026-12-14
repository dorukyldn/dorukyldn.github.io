"""E2-21 şekilleri: frekans cevabı hesaplama adımları, CE ve CS katmanlarının kapasitansları, ortak küçük sinyal modeli, Miller ile kutuplar ve Bode çizimi."""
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

from matplotlib.patches import FancyBboxPatch
def cg(d, xy, y2, t, c=COB, side='bottom'):
    d.add(elm.Dot().at(xy)); d.add(elm.Capacitor().at(xy).down().toy(y2).label(t, loc=side, color=c, fontsize=10).color(c)); d.add(elm.Ground())
def voutl(d, xy, l=2.0):
    d.add(elm.Line().at(xy).right(l)); d.add(elm.Dot(open=True)); lab(d, (xy[0] + l + .2, xy[1]), '$V_{out}$', fs=11)

# 1) Akış: frekans cevabı hesaplama adımları
fig, ax = plt.subplots(figsize=(8.6, 2.8))
W, H, G = 1.45, .9, .3
steps = [T('1. Devreyi\nçiz', '1. Draw the\ncircuit'), T('2. Transistör\nkapasitanslarını\nekle', '2. Add device\ncapacitances'),
         T('3. Kapasitansları\nat / birleştir', '3. Remove /\nmerge caps'), T('4. $H(s)$\ntransfer\nfonksiyonu', '4. Transfer\nfunction $H(s)$'),
         T('5. $|H(j\\omega)|$\nçiz', '5. Plot\n$|H(j\\omega)|$')]
for i, t in enumerate(steps):
    x = i * (W + G); ax.add_patch(FancyBboxPatch((x, 1.2), W, H, boxstyle='round,pad=0.03', fc='none', ec=COB if i < 4 else ACC, lw=1.5))
    ax.text(x + W / 2, 1.2 + H / 2, t, ha='center', va='center', fontsize=9)
    if i: ax.annotate('', (x - .02, 1.65), (x - G + .02, 1.65), arrowprops=dict(arrowstyle='->', lw=1.2))
x3 = 2 * (W + G) + W / 2; x5 = 4 * (W + G) + W / 2
ax.add_patch(FancyBboxPatch((x3 - W / 2, .0), x5 - x3 + W, .6, boxstyle='round,pad=0.03', fc='none', ec=GRN, lw=1.5, ls='--'))
ax.text((x3 + x5) / 2, .3, T('kısayol: Miller + kutupları bakarak bul (yaklaşık)', 'shortcut: Miller + poles by inspection (approximate)'), ha='center', va='center', fontsize=9, color=GRN)
ax.annotate('', (x3, .63), (x3, 1.17), arrowprops=dict(arrowstyle='->', lw=1.1, color=GRN))
ax.annotate('', (x5, 1.17), (x5, .63), arrowprops=dict(arrowstyle='->', lw=1.1, color=GRN))
ax.text(3 * (W + G) + W / 2, 2.3, T('kesin', 'exact'), ha='center', fontsize=9, color=COB)
ax.set_xlim(-.1, 5 * W + 4 * G + .1); ax.set_ylim(-.15, 2.5); ax.axis('off')
fig.tight_layout(); save_mpl(fig, str(OUT / f"e2-21-akis{SUF}.svg"))

# 2) CE ve CS katmanları, kaynak direnciyle
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
for x, mos in ((0, False), (8.4, True)):
    YT = 2.6
    if mos:
        M = Fet(d, (x, 0), a='drain'); d.add(elm.Ground().at(M.source)); top, g = M.drain, M.gate
        RL, RS, C1, C2, C3 = '$R_D$', '$R_G$', '$C_{GS}$', '$C_{GD}$', '$C_{DB}$'
    else:
        Q = Npn(d, (x, 0)); d.add(elm.Ground().at(Q.emitter)); top, g = Q.collector, Q.base
        RL, RS, C1, C2, C3 = '$R_C$', '$R_B$', '$C_\\pi$', '$C_\\mu$', '$C_{CS}$'
    d.add(elm.Resistor().at(top).up().toy(YT).label(RL, loc='bottom')); rail(d, x - .6, x + .6, YT, '$V_{DD}$' if mos else '$V_{CC}$')
    d.add(elm.Dot().at(top)); voutl(d, top)
    d.add(elm.Line().at(g).left(.6)); B = d.here; d.add(elm.Dot())
    d.add(elm.Resistor().at(B).left(2.0).label(RS, loc='top', color=ACC)); d.add(elm.Dot(open=True)); lab(d, (B[0] - 2.2, B[1]), '$V_{in}$', 'right', fs=11)
    cg(d, (B[0] - .0, B[1]), -2.6, C1, side='top') if False else None
    d.add(elm.Line().at(B).down(.0))
    d.add(elm.Capacitor().at(B).down().toy(-2.2).label(C1, loc='top', color=COB, fontsize=10).color(COB)); d.add(elm.Ground())
    d.add(elm.Line().at(B).toy(0).color(COB)) if False else None
    d.add(elm.Line().at(B).toy(top[1]).color(ACC)); d.add(elm.Capacitor().tox(top[0]).label(C2, loc='top', color=ACC, fontsize=10).color(ACC))
    cg(d, (top[0] + 1.5, top[1]), top[1] - 1.3, C3)
    lab(d, (x - .6, -3.6), T('(b) ortak kaynaklı ($C_{SB}$ kısa devre)', '(b) common source ($C_{SB}$ shorted)') if mos else T('(a) ortak emetörlü', '(a) common emitter'), 'center', c=GRY, fs=10)
save_sd(d, str(OUT / f"e2-21-cecs{SUF}.svg"))

# 3) Küçük sinyal modelleri: bipolar ve ortak model
def model(d, y0, rs, vs, c1, c2, c3, v1, rl, rpi=False, miller=False):
    xs, xn, xm, xr, xc = (0, 3.0, 6.4, 8.2, 9.8) if not miller else (0, 3.0, 8.4, 10.0, 11.6)
    d.add(elm.SourceV().at((xs, y0)).up(2.4).label(vs, loc='bottom' if False else 'top', fontsize=11)); d.add(elm.Ground().at((xs, y0)))
    d.add(elm.Resistor().at((xs, y0 + 2.4)).tox(xn).label(rs, loc='top')); d.add(elm.Dot())
    lab(d, (xn - .1, y0 + 2.75), v1, 'center', fs=10, c=GRY)
    xx = xn
    if rpi:
        d.add(elm.Resistor().at((xn, y0 + 2.4)).down().toy(y0).label('$r_\\pi$', loc='bottom')); d.add(elm.Ground())
        d.add(elm.Line().at((xn, y0 + 2.4)).right(1.4)); xx = xn + 1.4; d.add(elm.Dot())
    cin = c1 if not miller else c1
    d.add(elm.Capacitor().at((xx, y0 + 2.4)).down().toy(y0).label(cin, loc='bottom', color=COB if not miller else GRN)); d.add(elm.Ground())
    if not miller:
        d.add(elm.Line().at((xx, y0 + 2.4)).up(1.2)); d.add(elm.Capacitor().tox(xm).label(c2, loc='top', color=ACC).color(ACC)); d.add(elm.Line().toy(y0 + 2.4))
        d.add(elm.Line().at((xx, y0 + 2.4)).tox(xx + .01)) 
    d.add(elm.Dot().at((xm, y0 + 2.4)))
    d.add(elm.SourceControlledI().at((xm, y0 + 2.4)).down().toy(y0).label('$g_m %s$' % v1.strip('$'), loc='bottom')); d.add(elm.Ground())
    d.add(elm.Line().at((xm, y0 + 2.4)).tox(xc + .9)); d.add(elm.Dot(open=True)); lab(d, (xc + 1.1, y0 + 2.4), '$V_{out}$', fs=11)
    d.add(elm.Resistor().at((xr, y0 + 2.4)).down().toy(y0).label(rl, loc='bottom')); d.add(elm.Ground()); d.add(elm.Dot().at((xr, y0 + 2.4)))
    d.add(elm.Capacitor().at((xc, y0 + 2.4)).down().toy(y0).label(c3, loc='bottom', color=COB if not miller else GRN)); d.add(elm.Ground()); d.add(elm.Dot().at((xc, y0 + 2.4)))
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
model(d, 0, '$R_B$', '$V_{in}$', '$C_\\pi$', '$C_\\mu$', '$C_{CS}$', '$v_\\pi$', '$R_C$', rpi=True)
lab(d, (5, -1.6), T('(a) ortak emetörlü katmanın küçük sinyal modeli', '(a) small-signal model of the CE stage'), 'center', c=GRY, fs=10)
model(d, -6.2, '$R_G$', '$V_{in}$', '$C_{GS}$', '$C_{GD}$', '$C_{DB}$', '$v_1$', '$R_D$')
lab(d, (5, -7.8), T('(b) ortak kaynaklı katman; bipolar için $R_G \\to R_B \\| r_\\pi$, $V_{in} \\to V_{in}\\, r_\\pi/(r_\\pi + R_B)$', '(b) CS stage; for bipolar $R_G \\to R_B \\| r_\\pi$, $V_{in} \\to V_{in}\\, r_\\pi/(r_\\pi + R_B)$'), 'center', c=GRY, fs=10)
save_sd(d, str(OUT / f"e2-21-model{SUF}.svg"))

# 4) Miller sonrası model
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
model(d, 0, '$R_G$', '$V_{in}$', '$C_{GS} + (1 + g_m R_D)\\, C_{GD}$', '', '$C_{DB} + (1 + 1/(g_m R_D))\\, C_{GD}$', '$v_1$', '$R_D$', miller=True)
lab(d, (3.0, -1.6), T('$\\omega_{p,in}$ düğümü', '$\\omega_{p,in}$ node'), 'center', c=GRN, fs=10)
lab(d, (11.6, -1.6), T('$\\omega_{p,out}$ düğümü', '$\\omega_{p,out}$ node'), 'center', c=GRN, fs=10)
save_sd(d, str(OUT / f"e2-21-miller{SUF}.svg"))

# 5) Bode: bakarak bulunan kutuplar ve kesin cevap (kendi örneğimiz)
RG, RD, gm, Cgs, Cgd, Cdb = 1e3, 2e3, 5e-3, 20e-15, 5e-15, 10e-15
A = gm * RD; pin = 1 / (RG * (Cgs + (1 + A) * Cgd)); pout = 1 / (RD * (Cdb + (1 + 1 / A) * Cgd))
a = RG * RD * (Cgs * Cgd + Cgs * Cdb + Cgd * Cdb); b = RG * ((1 + A) * Cgd + Cgs) + RD * (Cdb + Cgd)
f = np.logspace(8, 11.3, 600); s = 2j * np.pi * f
He = abs((Cgd * s - gm) * RD / (a * s**2 + b * s + 1)); Hi = A / abs((1 + s / pin) * (1 + s / pout))
fig, ax = plt.subplots(figsize=(5.8, 3.0))
ax.semilogx(f / 1e9, 20 * np.log10(Hi), color=COB, lw=1.6, label=T('bakarak (Miller)', 'by inspection (Miller)'))
ax.semilogx(f / 1e9, 20 * np.log10(He), color=ACC, lw=1.6, ls='--', label=T('kesin $H(s)$', 'exact $H(s)$'))
for p, t in ((pin, '$f_{p,in}$'), (pout, '$f_{p,out}$')):
    ax.axvline(p / 2 / np.pi / 1e9, color=GRY, lw=.8, ls=':'); ax.text(p / 2 / np.pi / 1e9 * 1.06, -14, t, fontsize=9, color=GRY)
ax.text(.13, 21.5, '$g_m R_D$ = 20 dB', fontsize=9)
ax.set_xlabel(T('frekans (GHz)', 'frequency (GHz)')); ax.set_ylabel('$|H|$ (dB)'); ax.set_ylim(-20, 25); ax.legend(fontsize=8, frameon=False, loc='lower left'); clean(ax); F(ax)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e2-21-bode{SUF}.svg"))
