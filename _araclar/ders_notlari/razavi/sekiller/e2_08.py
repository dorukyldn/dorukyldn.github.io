"""E2-08 şekilleri: ideal kuvvetlendiricinin giriş-çıkış karakteristiği, bipolar diferansiyel çift: girişler kısa devre (ortak mod), yük uyumsuzluğu, farklı girişler (Q2 kesimde), V_X ve V_Y karakteristiği."""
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

# 1) İdeal kuvvetlendiricinin giriş-çıkış karakteristiği
fig, ax = plt.subplots(1, 2, figsize=(6.6, 2.8))
v = np.linspace(-1, 1, 3)
for a, sgn, t in ((ax[0], 1, '$+A_0$'), (ax[1], -1, '$-A_0$')):
    a.plot(v, sgn * 2 * v, color=COB, lw=2); a.axhline(0, color=GRY, lw=.8); a.axvline(0, color=GRY, lw=.8)
    a.set_xticks([]); a.set_yticks([]); a.set_xlabel('$V_{in}$'); a.set_ylabel('$V_{out}$'); clean(a)
    a.set_title(T('kazanç ', 'gain ') + t + T(' (eğim)', ' (slope)'), fontsize=11)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e2-08-io{SUF}.svg"))

# 2) Bipolar diferansiyel çift: üç durum
def dp(d, x0, mode):
    YT = 2.6; Q1 = Npn(d, (x0, 0)); Q2 = Nr(d, (x0 + 2.4, 0))
    rl = '$R_C + \\Delta R$' if mode == 'uyumsuz' else '$R_C$'
    d.add(elm.Resistor().at(Q1.collector).up().toy(YT).label('$R_C$', loc='top'))
    d.add(elm.Resistor().at(Q2.collector).up().toy(YT).label(rl, loc='bottom'))
    rail(d, x0 - .6, x0 + 3.0, YT, '$V_{CC}$ = 3 V')
    for Q, s, o in ((Q1, -1, 'X'), (Q2, 1, 'Y')):
        d.add(elm.Dot().at(Q.collector)); d.add(elm.Line().at(Q.collector).right(.5) if s > 0 else elm.Line().at(Q.collector).left(.5)); d.add(elm.Dot(open=True)); lab(d, (Q.collector[0] + .7 * s, Q.collector[1]), o, 'left' if s > 0 else 'right')
    lab(d, (x0 + .55, -1.3), '$Q_1$'); lab(d, (x0 + 1.85, -1.3), '$Q_2$', 'right')
    P = (x0 + 1.2, Q1.emitter[1] - .4)
    d.add(elm.Line().at(Q1.emitter).toy(P[1])); d.add(elm.Line().tox(Q2.emitter[0])); d.add(elm.Line().toy(Q2.emitter[1])); d.add(elm.Dot().at(P)); lab(d, (P[0] + .15, P[1] + .25), 'P', fs=10)
    d.add(elm.SourceI().at(P).down(1.4).label('$I_{EE}$', loc='bottom')); d.add(elm.Ground())
    if mode in ('ortak', 'uyumsuz'):
        xl = Q1.base[0] - .5; d.add(elm.Line().at(Q1.base).tox(xl)); d.add(elm.Dot())
        d.add(elm.Line().at((xl, Q1.base[1])).left(.6)); d.add(elm.Battery().down(1.6).reverse().label('$V_{CM,in}$', loc='top')); d.add(elm.Ground())
        yb = P[1] - 2.6; d.add(elm.Line().at((xl, Q1.base[1])).toy(yb)); d.add(elm.Line().tox(Q2.base[0] + .5)); d.add(elm.Line().toy(Q2.base[1])); d.add(elm.Line().tox(Q2.base[0]))
        lab(d, (x0 + .12, Q1.collector[1] + .5), '$I_{EE}/2$ ↓', c=COB, fs=10); lab(d, (x0 + 2.28, Q2.collector[1] + .5), '$I_{EE}/2$ ↓', 'right', c=COB, fs=10)
    else:
        for Q, s, vv in ((Q1, -1, '2,5 V' if LANG == 'tr' else '2.5 V'), (Q2, 1, '1,5 V' if LANG == 'tr' else '1.5 V')):
            d.add(elm.Line().at(Q.base).right(.5 * s)); d.add(elm.Battery().down(1.6).reverse().label(vv, loc='top' if s < 0 else 'bottom')); d.add(elm.Ground())
        lab(d, (x0 + .12, Q1.collector[1] + .5), '$I_{EE}$ ↓', c=COB, fs=10); lab(d, (x0 + 2.28, Q2.collector[1] + .5), T('0 (kesim)', '0 (off)'), 'right', c=ACC, fs=10)
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
dp(d, 0, 'ortak'); dp(d, 8.0, 'fark')
lab(d, (1.2, -5.4), T('(a) girişler birleşik: $V_X = V_Y$', '(a) inputs tied: $V_X = V_Y$'), 'center', c=GRY, fs=10)
lab(d, (9.2, -5.4), T('(b) $V_{in1} - V_{in2}$ = 1 V: tüm akım $Q_1$\'den', '(b) $V_{in1} - V_{in2}$ = 1 V: all current through $Q_1$'), 'center', c=GRY, fs=10)
save_sd(d, str(OUT / f"e2-08-durumlar{SUF}.svg"))

d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
dp(d, 0, 'uyumsuz')
save_sd(d, str(OUT / f"e2-08-uyumsuz{SUF}.svg"))

# 3) V_X ve V_Y karakteristiği
dv = np.linspace(-1.1, 1.1, 2001)
ic1 = IEE / (1 + np.exp(-dv / VT)); vx = VCC - RC * ic1; vy = VCC - RC * (IEE - ic1)
fig, ax = plt.subplots(1, 2, figsize=(7.6, 3.2))
for a, lim in ((ax[0], 1.1), (ax[1], .2)):
    m = np.abs(dv) <= lim
    a.plot(dv[m], vx[m], color=COB, lw=2, label='$V_X$'); a.plot(dv[m], vy[m], color=ACC, lw=2, ls='--', label='$V_Y$')
    a.set_xlabel('$V_{in1} - V_{in2}$ (V)'); a.set_ylabel('V'); clean(a); a.set_ylim(2.4, 3.1)
    if LANG == 'tr':
        a.xaxis.set_major_formatter(plt.FuncFormatter(lambda v, p: DEC(f'{v:g}'))); a.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, p: DEC(f'{v:g}')))
ax[0].plot([-1, 0, 1], [3.0, 2.75, 2.5], 'o', color=COB, ms=5); ax[0].plot([-1, 0, 1], [2.5, 2.75, 3.0], 'o', color=ACC, ms=5)
ax[0].set_title(T('üç durum (noktalar) ve tam eğri', 'three cases (dots) and full curve'), fontsize=10); ax[1].set_title(T('yakın bakış: ±200 mV', 'zoom: ±200 mV'), fontsize=10)
ax[1].axvspan(-.12, .12, color=GRY, alpha=.15); ax[1].text(0, 2.45, T('%1–%99 geçişi ≈ ±120 mV', '1%–99% transition ≈ ±120 mV'), ha='center', fontsize=9, color=GRY)
ax[0].legend(frameon=False, loc='center right')
fig.tight_layout(); save_mpl(fig, str(OUT / f"e2-08-karakteristik{SUF}.svg"))
