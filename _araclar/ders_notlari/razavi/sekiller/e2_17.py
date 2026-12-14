"""E2-17 şekilleri: hızlı ve yavaş kuvvetlendiricinin darbe cevabı, RC devresi ve basamak cevabı, farklı frekanslarda sinüs cevabı, karmaşık sayının kutupsal gösterimi, RC devresinin genlik cevabı."""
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

TAU = 1.0   # normalize zaman sabiti

def rc1(v, dt, tau):
    y = np.zeros_like(v); a = dt / tau
    for i in range(1, len(v)): y[i] = y[i - 1] + a * (v[i - 1] - y[i - 1])
    return y

# 1) Darbe cevabı: hızlı ve yavaş kuvvetlendirici
t = np.linspace(0, 10, 2001); dt = t[1] - t[0]
vin = ((t > 1) & (t < 5)).astype(float) * .1
fig, ax = plt.subplots(1, 2, figsize=(8.0, 2.9), sharey=True)
ax[0].plot(t, vin * 1e3, color=GRY, lw=1.5, label='$V_{in}$'); ax[1].plot(t, vin * 1e3, color=GRY, lw=1.5, label='$V_{in}$')
ax[0].plot(t, 2 * rc1(vin, dt, .08) * 1e3, color=COB, lw=2, label='$V_{out}$')
ax[1].plot(t, 2 * rc1(vin, dt, 2.5) * 1e3, color=ACC, lw=2, label='$V_{out}$')
ax[0].set_title(T('(a) hızlı kuvvetlendirici', '(a) fast amplifier'), fontsize=10); ax[1].set_title(T('(b) yavaş kuvvetlendirici', '(b) slow amplifier'), fontsize=10)
ax[0].set_ylabel('mV')
for a in ax: a.set_xlabel(T('zaman', 'time')); a.set_xticks([]); a.legend(frameon=False, fontsize=9); F(a)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e2-17-darbe{SUF}.svg"))

# 2) RC devresi
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
d.add(elm.SourceV().at((0, 0)).up(2.2).label('$V_{in}$', loc='bottom', color=ACC).color(ACC))
d.add(elm.Resistor().right(2.4).label('$R_1$', loc='top')); A = d.here; d.add(elm.Dot())
d.add(elm.Capacitor().down().toy(0).label('$C_1$', loc='bottom')); d.add(elm.Line().tox(0)); d.add(elm.Ground().at((1.2, 0)))
d.add(elm.Line().at(A).right(1.0)); d.add(elm.Dot(open=True)); lab(d, (A[0] + 1.2, A[1]), '$V_{out}$')
lab(d, (1.6, -1.2), '$\\tau = R_1 C_1$', 'center', c=COB, fs=11)
save_sd(d, str(OUT / f"e2-17-rc{SUF}.svg"))

# 3) Basamak cevabı
t = np.linspace(-.5, 5, 600)
fig, ax = plt.subplots(figsize=(5.4, 2.9))
ax.plot(t, (t >= 0).astype(float), color=GRY, lw=1.5, label='$V_{in}$')
ax.plot(t, np.where(t >= 0, 1 - np.exp(-np.clip(t, 0, None)), 0), color=COB, lw=2, label='$V_{out}$')
ax.plot([0, 1], [0, 1], color=ACC, lw=1, ls='--'); ax.axvline(1, color=ACC, lw=.7, ls=':'); ax.axhline(1 - np.exp(-1), color=ACC, lw=.7, ls=':')
ax.text(1.05, .05, '$t = \\tau$', color=ACC, fontsize=10); ax.text(3.2, 1 - np.exp(-1) - .1, T('%63', '63%'), color=ACC, fontsize=10)
ax.set_xlabel(T('$t / \\tau$', '$t / \\tau$')); ax.set_ylabel('$V / V_1$'); ax.legend(frameon=False, loc='lower right', fontsize=9); F(ax)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e2-17-basamak{SUF}.svg"))

# 4) Üç frekansta sinüs
fig, ax = plt.subplots(1, 3, figsize=(8.6, 2.6), sharey=True)
for a, wt in zip(ax, (.2, 1.0, 5.0)):
    tt = np.linspace(0, 3 * 2 * np.pi / wt, 600) ; h = 1 / np.sqrt(1 + wt**2); ph = -np.arctan(wt)
    a.plot(tt * wt / (2 * np.pi), np.sin(wt * tt), color=GRY, lw=1.3, label='$V_{in}$'); a.plot(tt * wt / (2 * np.pi), h * np.sin(wt * tt + ph), color=COB, lw=2, label='$V_{out}$')
    a.set_title(f'$\\omega \\tau$ = {DEC(f"{wt:g}")}' + T(f': genlik {DEC(f"{h:.2f}")}', f': amplitude {h:.2f}'), fontsize=10); a.set_xticks([]); a.set_xlabel(T('periyot', 'periods')); F(a)
ax[0].legend(frameon=False, fontsize=8, loc='lower left')
fig.tight_layout(); save_mpl(fig, str(OUT / f"e2-17-sinus{SUF}.svg"))

# 5) Karmaşık sayının kutupsal gösterimi
fig, ax = plt.subplots(figsize=(3.6, 3.0))
a_, b_ = 3, 2
ax.annotate('', xy=(a_, b_), xytext=(0, 0), arrowprops=dict(arrowstyle='->', color=COB, lw=2))
ax.plot([a_, a_], [0, b_], color=GRY, ls=':'); ax.plot([0, a_], [b_, b_], color=GRY, ls=':')
th = np.linspace(0, np.arctan2(b_, a_), 50); ax.plot(.9 * np.cos(th), .9 * np.sin(th), color=ACC)
ax.text(1.0, .22, '$\\theta$', color=ACC, fontsize=12); ax.text(1.0, 1.15, '$\\sqrt{a^2 + b^2}$', color=COB, fontsize=11, rotation=33)
ax.text(a_, -.35, '$a$', ha='center'); ax.text(-.35, b_, '$b$', va='center')
ax.plot(a_, b_, 'o', color=COB); ax.text(a_ + .1, b_ + .15, '$a + jb$', fontsize=11)
ax.axhline(0, color='k', lw=.8); ax.axvline(0, color='k', lw=.8); ax.set_xlim(-.6, 4.2); ax.set_ylim(-.6, 2.9)
ax.text(4.1, -.35, T('gerçel', 'real'), ha='right', fontsize=9); ax.text(.1, 2.75, T('sanal', 'imaginary'), fontsize=9)
ax.set_xticks([]); ax.set_yticks([]); [ax.spines[s].set_visible(False) for s in ax.spines]
fig.tight_layout(); save_mpl(fig, str(OUT / f"e2-17-karmasik{SUF}.svg"))

# 6) Genlik cevabı
w = np.logspace(-2, 2, 400)
fig, ax = plt.subplots(figsize=(5.6, 3.0))
ax.semilogx(w, 1 / np.sqrt(1 + w**2), color=COB, lw=2)
ax.axvline(1, color=ACC, lw=.8, ls='--'); ax.axhline(1 / np.sqrt(2), color=ACC, lw=.8, ls='--')
ax.text(1.15, .9, '$\\omega_{-3dB} = 1/(R_1 C_1)$', color=ACC, fontsize=10); ax.text(.012, 1 / np.sqrt(2) + .03, DEC('$1/\\sqrt{2}$ ≈ 0.707 (−3 dB)'), color=ACC, fontsize=9)
ax.set_xlabel('$\\omega R_1 C_1$'); ax.set_ylabel('$|H(j\\omega)|$'); F(ax)
if LANG == 'tr': ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda v, p: DEC(f'{v:g}')))
fig.tight_layout(); save_mpl(fig, str(OUT / f"e2-17-genlik{SUF}.svg"))
