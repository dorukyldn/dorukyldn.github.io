"""Razavi Elektronik 2, Ders 45: uc kutuplu dongu, faz payi ve frekans kompanzasyonu"""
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

# 1) Üç katlı CS kuvvetlendirici geri besleme döngüsünde
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=2)
YT = 5.8; xs = 0; prev = None
for k in range(3):
    M = Fet(d, (xs, 0)) if k == 0 else Fet(d, (xs, prev[1]), a='gate')
    if k == 0: vin(d, M.gate)
    d.add(elm.Ground().at(M.source))
    d.add(elm.Resistor().at(M.drain).up().toy(YT).label(f'$R_{k+1}$', loc='bottom')); X = M.drain; d.add(elm.Dot().at(X))
    xc = X[0] + 1.6; d.add(elm.Line().at(X).tox(xc)); d.add(elm.Capacitor().down(1.4).label(f'$C_{k+1}$', loc='bottom', color=COB).color(COB)); d.add(elm.Ground())
    lab(d, (M.center[0] + .45, M.center[1] - .2), f'$M_{k+1}$', fs=10)
    if k < 2: d.add(elm.Line().at((xc, X[1])).tox(xc + 1.2)); xs = xc + 1.2; prev = X
    else: outd(d, (xc, X[1]), '$V_{out}$', .8); xe = xc
rail(d, -.8, xe + 1.0, YT)
save_sd(d, str(OUT / f"e2-45-ucKat{SUF}.svg"))

w = np.logspace(-2, 3, 1000)
def bodeax(ax0, ax1, L, c=COB, ls='-', lbl=None):
    ax0.semilogx(w, 20 * np.log10(np.abs(L)), color=c, lw=1.7, ls=ls, label=lbl)
    ax1.semilogx(w, np.degrees(np.unwrap(np.angle(L))), color=c, lw=1.7, ls=ls)
def gcpc(L):
    m = 20 * np.log10(np.abs(L)); ph = np.degrees(np.unwrap(np.angle(L)))
    return w[np.argmin(np.abs(m))], w[np.argmin(np.abs(ph + 180))], ph[np.argmin(np.abs(m))]
p = (1, 10, 20)
L3 = lambda A, p1=1: A / ((1 + 1j * w / p1) * (1 + 1j * w / p[1]) * (1 + 1j * w / p[2]))
def frame(ax0, ax1):
    ax0.axhline(0, color=GRY, lw=.6, ls='--'); ax1.axhline(-180, color=GRY, lw=.6, ls='--')
    ax0.set_ylabel(T('$|KH|$ (dB)', '$|KH|$ (dB)')); ax1.set_ylabel(T('faz (°)', 'phase (°)')); ax1.set_yticks([0, -90, -180, -270])
    ax1.set_xlabel('$\\omega/\\omega_{p1}$'); F(ax0); F(ax1)

# 2) Üç kutup: kararsız
fig, (a0, a1) = plt.subplots(2, 1, figsize=(6.0, 4.2), sharex=True)
L = L3(1000); bodeax(a0, a1, L); gc, pc, _ = gcpc(L); frame(a0, a1)
for a in (a0, a1): a.axvline(gc, color=GRN, lw=.9, ls=':'); a.axvline(pc, color=ACC, lw=.9, ls=':')
a0.text(gc * 1.1, 30, '$\\omega_{GC}$', color=GRN, fontsize=9); a1.text(pc * .55, -60, '$\\omega_{PC}$', color=ACC, fontsize=9)
a0.text(0.012, 66, '$g_{m1}R_1 g_{m2}R_2 g_{m3}R_3$', color=COB, fontsize=8)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e2-45-ucbode{SUF}.svg"))

# 3) K düşürülünce / C1 büyütülünce
fig, axs = plt.subplots(2, 2, figsize=(8.2, 4.4), sharex=True)
L1 = L3(1000); L2 = L3(20); Lc = L3(1000, 0.003)
for col, (La, Lb, ttl) in enumerate(((L1, L2, T('(a) $K$ küçültülür', '(a) $K$ reduced')), (L1, Lc, T('(b) $C_1$ büyütülür (ilk kutup sola)', '(b) $C_1$ increased (first pole moves left)')))):
    a0, a1 = axs[0, col], axs[1, col]
    bodeax(a0, a1, La, GRY, '--', T('önce', 'before')); bodeax(a0, a1, Lb, COB, '-', T('sonra', 'after')); frame(a0, a1)
    gc, pc, _ = gcpc(Lb); a0.axvline(gc, color=GRN, lw=.9, ls=':'); a1.axvline(pc, color=ACC, lw=.9, ls=':')
    a0.text(gc * 1.1, 30, '$\\omega_{GC}$', color=GRN, fontsize=8); a1.text(pc * 1.1, -60, '$\\omega_{PC}$', color=ACC, fontsize=8)
    a0.set_title(ttl, fontsize=9); a0.legend(fontsize=7, frameon=False, loc='lower left')
fig.tight_layout(); save_mpl(fig, str(OUT / f"e2-45-dengele{SUF}.svg"))

# 4) Basamak cevabı: faz payına göre (üç özdeş kutup, K = 1)
def step(A, tmax=30, dt=.002):
    s = np.zeros(3); out = []
    def fdot(s):
        e = 1 - s[2]
        return np.array([A * e - s[0], s[0] - s[1], s[1] - s[2]])
    for _ in range(int(tmax / dt)):
        k1 = fdot(s); k2 = fdot(s + dt / 2 * k1); k3 = fdot(s + dt / 2 * k2); k4 = fdot(s + dt * k3)
        s = s + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4); out.append(s[2])
    return np.arange(1, len(out) + 1) * dt, np.array(out) * (1 + A) / A
fig, ax = plt.subplots(figsize=(6.4, 2.8))
for A, c, lbl in ((8.0, ACC, T('PM = 0°: salınım', 'PM = 0°: oscillation')), (4.69, GRY, T('PM ≈ 20°: çınlama', 'PM ≈ 20°: ringing')), (2.22, COB, T('PM ≈ 60°: düzgün', 'PM ≈ 60°: well behaved'))):
    t, y = step(A); ax.plot(t, y, color=c, lw=1.5, label=lbl)
ax.axhline(1, color=GRY, lw=.5, ls=':'); ax.set_xlabel(T('zaman ($1/\\omega_p$)', 'time ($1/\\omega_p$)')); ax.set_ylabel(T('$y$ / son değer', '$y$ / final value'))
ax.legend(fontsize=8, frameon=False, loc='upper right'); ax.set_ylim(-.2, 2.4); F(ax)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e2-45-basamak{SUF}.svg"))

# 5) Faz payı tanımı (üç özdeş kutup, KA = 2,22)
fig, (a0, a1) = plt.subplots(2, 1, figsize=(5.8, 4.0), sharex=True)
L = 2.224 / (1 + 1j * w) ** 3; bodeax(a0, a1, L); frame(a0, a1); a1.set_xlabel('$\\omega/\\omega_p$')
gc, pc, phg = gcpc(L)
for a in (a0, a1): a.axvline(gc, color=GRN, lw=.9, ls=':')
a1.annotate('', (gc, -180), (gc, phg), arrowprops=dict(arrowstyle='<->', color=ACC, lw=1.2))
a1.text(gc * 1.4, -150, T('faz payı ≈ 60°', 'phase margin ≈ 60°'), color=ACC, fontsize=9)
a0.text(gc * 1.1, 3, '$\\omega_{GC}$', color=GRN, fontsize=9); a0.set_xlim(0.01, 100); a0.set_ylim(-60, 15)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e2-45-pm{SUF}.svg"))
