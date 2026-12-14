"""E2-18 şekilleri: kapasitif yüklü CS katmanları ve düğümler arası kapasitör, Bode kuralları, RC devresinin tam ve asimptotik cevabı, iki kutuplu CS katmanının frekans cevabı."""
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

# 1) Devreler
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
cs(d, 0, cl=True); cs(d, 7.4, rg=True, cg=True); cs(d, 14.8, rg=True, cg=True, cl=True)
for x, t in ((0.4, T('(a) yük kapasitansı', '(a) load capacitance')), (6.8, T('(b) girişte RC', '(b) RC at the input')), (14.2, T('(c) ikisi birden', '(c) both'))):
    lab(d, (x, -3.9), t, 'center', c=GRY, fs=11)
save_sd(d, str(OUT / f"e2-18-devreler{SUF}.svg"))
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
cs(d, 0, rg=True, cm=True)
save_sd(d, str(OUT / f"e2-18-kopru{SUF}.svg"))

# 2) Bode kuralları
w = np.logspace(-2, 2, 300)
cases = ((0, -1, T('(a) kutup: eğim 0 → −20', '(a) pole: slope 0 → −20')), (1, -1, T('(b) kutup: +20 → 0', '(b) pole: +20 → 0')),
         (0, 1, T('(c) sıfır: 0 → +20', '(c) zero: 0 → +20')), (1, 1, T('(d) sıfır: +20 → +40', '(d) zero: +20 → +40')))
fig, ax = plt.subplots(1, 4, figsize=(9.0, 2.5))
for a, (s0, k, ti) in zip(ax, cases):
    y = 20 * s0 * np.log10(w) + 20 * k * np.maximum(np.log10(w), 0)
    a.plot(np.log10(w), y, color=COB if k < 0 else ACC, lw=2); a.axvline(0, color=GRY, lw=.7, ls=':')
    a.set_title(ti, fontsize=9); a.set_xticks([0]); a.set_xticklabels(['$\\omega_p$' if k < 0 else '$\\omega_z$']); a.set_yticks([]); clean(a)
ax[0].set_ylabel(T('$|H|$ (dB)', '$|H|$ (dB)'))
fig.tight_layout(); save_mpl(fig, str(OUT / f"e2-18-kurallar{SUF}.svg"))

# 3) RC: tam ve Bode
w = np.logspace(-2, 2, 400)
fig, ax = plt.subplots(figsize=(5.6, 3.0))
ax.semilogx(w, -10 * np.log10(1 + w**2), color=COB, lw=2, label=T('tam', 'exact'))
ax.semilogx(w, -20 * np.maximum(np.log10(w), 0), color=ACC, lw=1.5, ls='--', label='Bode')
ax.annotate('−3 dB', (1, -3), xytext=(.08, -18), color=ACC, fontsize=10, arrowprops=dict(arrowstyle='->', color=ACC))
ax.text(12, -16, '−20 dB/' + T('dekad', 'decade'), color=ACC, fontsize=10)
ax.set_xlabel('$\\omega R_1 C_1$'); ax.set_ylabel('$|H|$ (dB)'); ax.legend(frameon=False, loc='lower left', fontsize=9); F(ax)
if LANG == 'tr': ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda v, p: DEC(f'{v:g}')))
fig.tight_layout(); save_mpl(fig, str(OUT / f"e2-18-rc{SUF}.svg"))

# 4) İki kutuplu CS (VARSAYIM: g_m R_D = 10, R_G C_G = 1 ns, R_D C_L = 0,2 ns)
A0, w1, w2 = 10, 1e9, 5e9
f = np.logspace(6.5, 10.5, 500); wv = 2 * np.pi * f
H = A0 / np.sqrt(1 + (wv / w1)**2) / np.sqrt(1 + (wv / w2)**2)
B = 20 * np.log10(A0) - 20 * np.maximum(np.log10(wv / w1), 0) - 20 * np.maximum(np.log10(wv / w2), 0)
fig, ax = plt.subplots(figsize=(6.0, 3.2))
ax.semilogx(f, 20 * np.log10(H), color=COB, lw=2, label=T('tam', 'exact')); ax.semilogx(f, B, color=ACC, lw=1.5, ls='--', label='Bode')
for wp, t in ((w1, '$\\omega_{p1}$'), (w2, '$\\omega_{p2}$')): ax.axvline(wp / 2 / np.pi, color=GRY, lw=.7, ls=':'); ax.text(wp / 2 / np.pi * 1.08, 23, t, color=GRY, fontsize=10)
ax.text(3.2e8, 13, '−20 dB/' + T('dekad', 'decade'), color=ACC, fontsize=9); ax.text(1.5e9, -30, '−40 dB/' + T('dekad', 'decade'), color=ACC, fontsize=9)
ax.set_xlabel(T('frekans (Hz)', 'frequency (Hz)')); ax.set_ylabel('$|H|$ (dB)'); ax.set_ylim(-50, 28); ax.legend(frameon=False, loc='lower left', fontsize=9); F(ax)
ax.set_xticks([1e7, 1e8, 1e9, 1e10]); ax.set_xticklabels(['10 MHz', '100 MHz', '1 GHz', '10 GHz'])
fig.tight_layout(); save_mpl(fig, str(OUT / f"e2-18-ikikutup{SUF}.svg"))
