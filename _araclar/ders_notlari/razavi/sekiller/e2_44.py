"""Razavi Elektronik 2, Ders 44: kararlilik kosulu, kazanc ve faz gecis frekanslari"""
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


def T2(d, p, q): d.add(elm.Line().at(p).to(q))

# 1) |KH| > 1 ve 180°: büyüme daha hızlı
N = 200; tau = N // 2; n = np.arange(8 * N)
x = np.sin(2 * np.pi * n / N)
def run(G):
    y = np.zeros_like(x)
    for i in range(tau, len(n)): y[i] = G * (x[i - tau] - y[i - tau])
    return y
fig, ax = plt.subplots(figsize=(6.4, 2.6))
ax.plot(n / N, run(1.0), color=GRY, lw=1.2, label='$|KH| = 1$')
ax.plot(n / N, run(1.3), color=COB, lw=1.5, label='$|KH| = 1{,}3$' if LANG == 'tr' else '$|KH| = 1.3$')
ax.set_ylim(-60, 60); ax.set_xlabel(T('zaman (giriş periyodu)', 'time (input periods)')); ax.legend(fontsize=8, frameon=False, loc='upper left'); F(ax)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e2-44-buyuk{SUF}.svg"))

# 2) İki katlı CS: şema
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=2)
YT = 4.4
M1 = Fet(d, (0, 0)); vin(d, M1.gate); d.add(elm.Ground().at(M1.source))
d.add(elm.Resistor().at(M1.drain).up().toy(YT).label('$R_1$', loc='bottom')); X = M1.drain; d.add(elm.Dot().at(X))
xc = X[0] + 1.6; d.add(elm.Line().at(X).tox(xc)); d.add(elm.Capacitor().down(1.4).label('$C_1$', loc='bottom', color=COB).color(COB)); d.add(elm.Ground())
x2 = xc + 1.2; d.add(elm.Line().at((xc, X[1])).tox(x2))
M2 = Fet(d, (x2, X[1]), a='gate'); d.add(elm.Ground().at(M2.source))
d.add(elm.Resistor().at(M2.drain).up().toy(YT).label('$R_2$', loc='bottom')); O = M2.drain; d.add(elm.Dot().at(O))
xo = O[0] + 1.6; d.add(elm.Line().at(O).tox(xo)); d.add(elm.Capacitor().down(1.4).label('$C_2$', loc='bottom', color=COB).color(COB)); d.add(elm.Ground())
outd(d, (xo, O[1]), '$V_{out}$', .8)
rail(d, -.8, xo + 1.0, YT)
lab(d, (M1.center[0] + .45, M1.center[1] - .2), '$M_1$', fs=10); lab(d, (M2.center[0] + .45, M2.center[1] - .2), '$M_2$', fs=10)
save_sd(d, str(OUT / f"e2-44-ikikat{SUF}.svg"))

# 3) İki kutuplu Bode: faz yalnızca sonsuzda -180°
w = np.logspace(-2, 4, 800); H2 = 100 / ((1 + 1j * w) * (1 + 1j * w / 100))
fig, axs = plt.subplots(2, 1, figsize=(6.0, 4.2), sharex=True)
axs[0].semilogx(w, 20 * np.log10(np.abs(H2)), color=COB, lw=1.8); axs[0].axhline(0, color=GRY, lw=.6, ls='--')
axs[0].text(1.3, 42, '−20 dB/dek' if LANG == 'tr' else '−20 dB/dec', fontsize=8, color=ACC); axs[0].text(150, 0, '−40 dB/dek' if LANG == 'tr' else '−40 dB/dec', fontsize=8, color=ACC)
axs[0].set_ylabel(T('genlik (dB)', 'magnitude (dB)')); F(axs[0])
axs[1].semilogx(w, np.degrees(np.unwrap(np.angle(H2))), color=COB, lw=1.8); axs[1].axhline(-180, color=ACC, lw=.8, ls='--')
for wc in (1, 100): axs[0].axvline(wc, color=GRY, lw=.6, ls=':'); axs[1].axvline(wc, color=GRY, lw=.6, ls=':')
axs[1].text(0.012, -172, T('−180°: yalnızca $\\omega \\to \\infty$', '−180°: only as $\\omega \\to \\infty$'), fontsize=8, color=ACC)
axs[1].set_yticks([0, -45, -90, -135, -180]); axs[1].set_ylabel(T('faz (°)', 'phase (°)'))
axs[1].set_xlabel(T('$\\omega$ ($\\omega_{p1}$ = 1, $\\omega_{p2}$ = 100)', '$\\omega$ ($\\omega_{p1}$ = 1, $\\omega_{p2}$ = 100)')); F(axs[1])
fig.tight_layout(); save_mpl(fig, str(OUT / f"e2-44-ikibode{SUF}.svg"))

# 4) Üç senaryo: kazanç ve faz geçiş frekansları
w = np.logspace(-1, 2, 400)
def loop(A, p):
    return A / ((1 + 1j * w / p[0]) * (1 + 1j * w / p[1]) * (1 + 1j * w / p[2]))
cases = [(8.0, T('(a) $\\omega_{GC} = \\omega_{PC}$: kararsız', '(a) $\\omega_{GC} = \\omega_{PC}$: unstable')),
         (30.0, T('(b) $\\omega_{GC} > \\omega_{PC}$: kararsız', '(b) $\\omega_{GC} > \\omega_{PC}$: unstable')),
         (2.0, T('(c) $\\omega_{GC} < \\omega_{PC}$: kararlı', '(c) $\\omega_{GC} < \\omega_{PC}$: stable'))]
fig, axs = plt.subplots(2, 3, figsize=(8.4, 4.0), sharex=True)
for k, (A, ttl) in enumerate(cases):
    L = loop(A, (1, 1, 1)); mag = 20 * np.log10(np.abs(L)); ph = np.degrees(np.unwrap(np.angle(L)))
    gc = w[np.argmin(np.abs(mag))]; pc = w[np.argmin(np.abs(ph + 180))]
    a0, a1 = axs[0, k], axs[1, k]
    a0.semilogx(w, mag, color=COB, lw=1.6); a0.axhline(0, color=GRY, lw=.6, ls='--'); a0.axvline(gc, color=GRN, lw=.9, ls=':')
    a1.semilogx(w, ph, color=COB, lw=1.6); a1.axhline(-180, color=GRY, lw=.6, ls='--'); a1.axvline(pc, color=ACC, lw=.9, ls=':'); a1.axvline(gc, color=GRN, lw=.9, ls=':')
    a0.set_title(ttl, fontsize=8.5); a0.set_ylim(-40, 35); a1.set_ylim(-270, 0); a1.set_yticks([0, -90, -180, -270])
    a1.text(pc * 1.15, -30, '$\\omega_{PC}$', color=ACC, fontsize=8); a0.text(gc * 1.15, 22, '$\\omega_{GC}$', color=GRN, fontsize=8)
    if k == 0: a0.set_ylabel(T('$|KH|$ (dB)', '$|KH|$ (dB)')); a1.set_ylabel(T('faz (°)', 'phase (°)'))
    a1.set_xlabel('$\\omega/\\omega_p$'); F(a0); F(a1)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e2-44-senaryo{SUF}.svg"))

# 5) Tek kutuplu CS + birim geri besleme: her zaman kararlı
w = np.logspace(-2, 3, 600); H1 = 20 / (1 + 1j * w)
fig, axs = plt.subplots(2, 1, figsize=(5.6, 3.8), sharex=True)
axs[0].semilogx(w, 20 * np.log10(np.abs(H1)), color=COB, lw=1.8); axs[0].axhline(0, color=GRY, lw=.6, ls='--')
axs[0].text(0.012, 29, '$g_m R_1$', color=COB, fontsize=9); axs[0].set_ylabel(T('genlik (dB)', 'magnitude (dB)')); F(axs[0])
axs[1].semilogx(w, np.degrees(np.angle(H1)), color=COB, lw=1.8); axs[1].axhline(-180, color=ACC, lw=.8, ls='--'); axs[1].set_ylim(-190, 5)
axs[1].set_yticks([0, -45, -90, -180]); axs[1].text(0.012, -170, T('−180°\'ye hiç ulaşılmaz', '−180° is never reached'), fontsize=8, color=ACC)
axs[1].set_ylabel(T('faz (°)', 'phase (°)')); axs[1].set_xlabel('$\\omega R_1 C_1$'); F(axs[1])
fig.tight_layout(); save_mpl(fig, str(OUT / f"e2-44-tek{SUF}.svg"))
