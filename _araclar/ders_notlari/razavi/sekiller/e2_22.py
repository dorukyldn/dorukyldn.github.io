"""E2-22 şekilleri: baskın kutup yaklaşımı, kapasitör döngüsü, genişliği iki katına çıkarmanın etkisi, kazanç bant genişliği ödünleşimi."""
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

def voutl(d, xy, l=2.0):
    d.add(elm.Line().at(xy).right(l)); d.add(elm.Dot(open=True)); lab(d, (xy[0] + l + .2, xy[1]), '$V_{out}$', fs=11)
RG, RD, gm, Cgs, Cgd, Cdb = 1e3, 2e3, 5e-3, 20e-15, 5e-15, 10e-15
def coef(gm, Cgs, Cgd, Cdb):
    A = gm * RD; return A, RG * RD * (Cgs * Cgd + Cgs * Cdb + Cgd * Cdb), RG * ((1 + A) * Cgd + Cgs) + RD * (Cdb + Cgd)
def H(f, gm, Cgs, Cgd, Cdb):
    A, a, b = coef(gm, Cgs, Cgd, Cdb); s = 2j * np.pi * f; return abs((Cgd * s - gm) * RD / (a * s**2 + b * s + 1))
f = np.logspace(8, 11.3, 600)

# 1) Baskın kutup: kendi örneğimizde kesin cevap ve yaklaşık kutuplar
A, a, b = coef(gm, Cgs, Cgd, Cdb); r = sorted(np.abs(np.roots([a, b, 1])) / 2 / np.pi / 1e9)
p1, p2 = 1 / b / 2 / np.pi / 1e9, b / a / 2 / np.pi / 1e9
fig, ax = plt.subplots(figsize=(5.8, 3.0))
ax.semilogx(f / 1e9, 20 * np.log10(H(f, gm, Cgs, Cgd, Cdb)), color=ACC, lw=1.8, label=T('kesin $H(s)$', 'exact $H(s)$'))
asy = 20 * np.log10(A) - 20 * np.log10(np.maximum(1, f / 1e9 / p1)) - 20 * np.log10(np.maximum(1, f / 1e9 / p2))
ax.semilogx(f / 1e9, asy, color=COB, lw=1.3, ls='--', label=T('baskın kutup asimptotları', 'dominant-pole asymptotes'))
for p, t in ((p1, '$\\omega_{p1} \\approx 1/b$'), (p2, '$\\omega_{p2} \\approx b/a$')):
    ax.axvline(p, color=GRY, lw=.8, ls=':'); ax.text(p * 1.08, 23, t, fontsize=9, color=GRY)
ax.text(p1 * 2.2, 1, '−20 dB/dek' if LANG == 'tr' else '−20 dB/dec', fontsize=8, color=COB); ax.text(p2 * 1.6, -8, '−40', fontsize=8, color=COB)
ax.set_xlabel(T('frekans (GHz)', 'frequency (GHz)')); ax.set_ylabel('$|H|$ (dB)'); ax.set_ylim(-25, 28); ax.legend(fontsize=8, frameon=False, loc='lower left'); clean(ax); F(ax)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e2-22-baskin{SUF}.svg"))

# 2) Kapasitör döngüsü
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
d.add(elm.SourceV().at((0, 0)).up(2.4).label('$V_{in}$', loc='top', fontsize=11)); d.add(elm.Ground().at((0, 0)))
d.add(elm.Resistor().at((0, 2.4)).tox(2.6).label('$R_G$', loc='top')); d.add(elm.Dot()); lab(d, (2.6, 2.75), 'X', 'center', fs=10, c=GRY)
d.add(elm.Capacitor().at((2.6, 2.4)).down().toy(0).label('$C_{GS}$', loc='bottom', color=ACC).color(ACC))
d.add(elm.Line().at((2.6, 2.4)).up(1.2).color(ACC)); d.add(elm.Capacitor().tox(5.6).label('$C_{GD}$', loc='top', color=ACC).color(ACC)); d.add(elm.Line().toy(2.4).color(ACC))
d.add(elm.Dot().at((5.6, 2.4))); d.add(elm.SourceControlledI().at((5.6, 2.4)).down().toy(0).label('$g_m v_1$', loc='bottom'))
d.add(elm.Line().at((5.6, 2.4)).tox(10.0)); d.add(elm.Dot(open=True)); lab(d, (10.2, 2.4), '$V_{out}$', fs=11)
d.add(elm.Resistor().at((7.6, 2.4)).down().toy(0).label('$R_D$', loc='bottom')); d.add(elm.Dot().at((7.6, 2.4)))
d.add(elm.Capacitor().at((9.0, 2.4)).down().toy(0).label('$C_{DB}$', loc='bottom', color=ACC).color(ACC)); d.add(elm.Dot().at((9.0, 2.4)))
d.add(elm.Line().at((2.6, 0)).tox(9.0)); d.add(elm.Ground().at((5.6, 0)))
lab(d, (5.6, -1.4), T('$v_{GD} = v_{GS} - v_{DS}$: döngüdeki üç kapasitörün yalnız ikisi bağımsız', '$v_{GD} = v_{GS} - v_{DS}$: only two of the three capacitors in the loop are independent'), 'center', c=ACC, fs=10)
save_sd(d, str(OUT / f"e2-22-dongu{SUF}.svg"))

# 3) W -> 2W: paralel iki transistör ve frekans cevabı
fig, ax = plt.subplots(1, 2, figsize=(8.4, 3.0), gridspec_kw=dict(width_ratios=[1, 1.4]))
a0 = ax[0]
def topv(x0, w, t):
    a0.add_patch(plt.Rectangle((x0, 0), .5, w, fc='#b9c8f7', ec='k', lw=.8)); a0.add_patch(plt.Rectangle((x0 + .5, 0), .25, w, fc='#9a9a9a', ec='k', lw=.8)); a0.add_patch(plt.Rectangle((x0 + .75, 0), .5, w, fc='#b9c8f7', ec='k', lw=.8))
    a0.text(x0 + .625, -.35, t, ha='center', fontsize=9)
topv(0, 1, 'W'); topv(2.0, 2, '2W'); a0.plot([2.0, 3.25], [1, 1], color=ACC, lw=1, ls='--')
a0.text(.25, 1.1, 'S', fontsize=8, ha='center'); a0.text(.625, 1.1, 'G', fontsize=8, ha='center'); a0.text(1.0, 1.1, 'D', fontsize=8, ha='center')
a0.text(3.45, 1.0, T('= iki $W$\nparalel', '= two $W$\nin parallel'), fontsize=9, va='center', color=ACC)
a0.set_xlim(-.2, 4.6); a0.set_ylim(-.6, 2.3); a0.axis('off'); a0.set_title(T('(a) üstten görünüm', '(a) top view'), fontsize=9, color=GRY)
a1 = ax[1]
a1.semilogx(f / 1e9, 20 * np.log10(H(f, gm, Cgs, Cgd, Cdb)), color=COB, lw=1.6, label='$W$')
a1.semilogx(f / 1e9, 20 * np.log10(H(f, gm * np.sqrt(2), 2 * Cgs, 2 * Cgd, 2 * Cdb)), color=ACC, lw=1.6, label=T('$2W$, $I_D$ sabit', '$2W$, constant $I_D$'))
a1.set_xlabel(T('frekans (GHz)', 'frequency (GHz)')); a1.set_ylabel('$|H|$ (dB)'); a1.set_ylim(-20, 28); a1.legend(fontsize=8, frameon=False, loc='lower left'); clean(a1); F(a1)
a1.set_title(T('(b) kendi örneğimiz: +3 dB kazanç, bant ÷2,4', '(b) our example: +3 dB gain, bandwidth ÷2.4'), fontsize=9, color=GRY)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e2-22-genislik{SUF}.svg"))

# 4) Kazanç–bant genişliği: CE + CL şeması ve üç senaryo
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
Q = Npn(d, (0, 0)); d.add(elm.Ground().at(Q.emitter)); d.add(elm.Resistor().at(Q.collector).up().toy(2.6).label('$R_C$', loc='bottom')); rail(d, -.6, .6, 2.6, '$V_{CC}$')
d.add(elm.Dot().at(Q.collector)); voutl(d, Q.collector, 2.2)
d.add(elm.Capacitor().at((Q.collector[0] + 1.4, Q.collector[1])).down(1.6).label('$C_L$', loc='bottom', color=ACC).color(ACC)); d.add(elm.Ground()); d.add(elm.Dot().at((Q.collector[0] + 1.4, Q.collector[1])))
d.add(elm.Line().at(Q.base).left(1.0)); d.add(elm.Dot(open=True)); lab(d, (Q.base[0] - 1.2, Q.base[1]), '$V_{in}$', 'right', c=ACC, fs=11)
save_sd(d, str(OUT / f"e2-22-cecl{SUF}.svg"))
fig, ax = plt.subplots(figsize=(5.8, 3.0))
w = np.logspace(-1, 2, 400)
for g, p, c, ls, t in ((1, 1, COB, '-', T('başlangıç: $g_m R_C$, $1/(R_C C_L)$', 'start: $g_m R_C$, $1/(R_C C_L)$')),
                       (.5, 2, GRN, '--', T('$R_C/2$: kazanç ÷2, bant ×2', '$R_C/2$: gain ÷2, bandwidth ×2')),
                       (1, 2, ACC, '-.', T('$R_C/2$ ve $2I_C$: GBW ×2, güç ×2', '$R_C/2$ and $2I_C$: GBW ×2, power ×2'))):
    ax.loglog(w, g / np.sqrt(1 + (w / p)**2), color=c, lw=1.6, ls=ls, label=t)
ax.set_xlabel(T('$\\omega\\, R_C C_L$ (normalize)', '$\\omega\\, R_C C_L$ (normalized)')); ax.set_ylabel(T('$|A_v| / (g_m R_C)$', '$|A_v| / (g_m R_C)$'))
ax.set_ylim(.02, 1.6); ax.legend(fontsize=8, frameon=False, loc='lower left'); clean(ax); F(ax)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e2-22-gbw{SUF}.svg"))
print('p1', p1, 'p2', p2, r)
