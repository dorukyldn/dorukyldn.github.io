"""E2-01 şekilleri: akım kaynağı testi, MOS akım kaynağı ve sınırları, dejenere ve kaskod akım kaynağı, I–V eğrileri ve çıkış direnci–gerilim payı karşılaştırması."""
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
def brentq(f, a, b, n=80):
    """Basit ikiye bölme (scipy gerektirmesin)."""
    fa = f(a)
    for _ in range(n):
        m = (a + b) / 2; fm = f(m)
        if (fa <= 0) == (fm <= 0): a, fa = m, fm
        else: b = m
    return (a + b) / 2

def vbat(d, xy, lab, l=.9, h=1.4):
    d.add(elm.Line().at(xy).left(l)); d.add(elm.Battery().down(h).reverse().label(lab, loc='top')); d.add(elm.Ground())
def test(d, xy, h=2.2, w=1.4):
    """Üstteki düğüme V_A test kaynağı ve I_A oku."""
    d.add(elm.Line().at(xy).up(.6)); d.add(elm.Line().right(w)); top = d.here
    d.add(elm.Battery().down(h).label('$V_A$', loc='bottom', color=ACC).color(ACC)); d.add(elm.Ground())
    L(d, (xy[0] + .7, xy[1] + .95), '$I_A$ ↓', fontsize=11, color=COB)

# 1) İdeal akım kaynağı ve testi
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
d.add(elm.SourceI().at((0, 0)).down(2.0).label('$I_1$', loc='top')); d.add(elm.Ground())
d.add(elm.Line().at((0, 0)).up(.4)); d.add(elm.Line().right(1.8)); d.add(elm.Battery().down(2.4).label('$V_A$', loc='bottom', color=ACC).color(ACC)); d.add(elm.Ground())
L(d, (.9, .75), '$I_A$ →', fontsize=11, color=COB)
L(d, (.9, -3.6), T('(a) ideal kaynak', '(a) ideal source'), fontsize=11, color=GRY)
M = Fet(d, (6.4, -.6), a='drain'); vbat(d, M.gate, '$V_{b1}$', h=1.2); d.add(elm.Ground().at(M.source))
test(d, M.drain); L(d, (M.drain[0] + .3, M.drain[1] - .9), '$M_1$', halign='left')
L(d, (6.4, -3.6), T('(b) doymada MOSFET', '(b) MOSFET in saturation'), fontsize=11, color=GRY)
save_sd(d, str(OUT / f"e2-01-test{SUF}.svg"))

# Basit kare yasası modeli
k = 25e-3; VTH = .5; lam = .5; Vov = .2; I0 = k / 2 * Vov**2
def idm(vgs, vds):
    vo = vgs - VTH
    if vo <= 0: return 0.0
    if vds < vo: return k * (vo * vds - vds**2 / 2)
    return k / 2 * vo**2 * (1 + lam * (vds - vo))
def i_single(va): return idm(VTH + Vov, va)
RS = 1e3; VBd = VTH + Vov + RS * I0
def i_deg(va):
    f = lambda i: i - idm(VBd - i * RS, va - i * RS)
    return brentq(f, 0, min(va / RS, 2e-3) + 1e-12) if va > 0 else 0.0
VB2 = VTH + Vov; VB1 = VTH + 2 * Vov
def i_cas(va):
    if va <= 1e-6: return 0.0
    f = lambda vx: idm(VB2, vx) - idm(VB1 - vx, va - vx)
    vx = brentq(f, 0, va); return idm(VB2, vx)

# 2) I–V: ideal, tek MOSFET
fig, ax = plt.subplots(1, 2, figsize=(9.6, 3.4)); va = np.linspace(0, 2, 300)
ax[0].plot(va, np.full_like(va, I0 * 1e3), color=GRY, lw=1.6, ls='--', label=T('ideal', 'ideal'))
ax[0].plot(va, [i_single(v) * 1e3 for v in va], color=ACC, lw=2, label=T('tek MOSFET', 'single MOSFET'))
ax[0].axvspan(0, Vov, color=GRY, alpha=.15); ax[0].text(Vov / 2, .1, T('triyot', 'triode'), ha='center', fontsize=9, color=GRY, rotation=90)
ax[0].annotate(T('eğim: $1/r_o$\n(kanal boyu modülasyonu)', 'slope: $1/r_o$\n(channel-length modulation)'), xy=(1.5, i_single(1.5) * 1e3), xytext=(.55, .9), fontsize=9, color=ACC, arrowprops=dict(arrowstyle='->', color=ACC))
ax[0].set_xlabel('$V_A$ (V)'); ax[0].set_ylabel('$I_A$ (mA)'); ax[0].set_ylim(0, 1.1); ax[0].legend(frameon=False, fontsize=9, loc='lower right'); clean(ax[0])
ax[0].set_title(DEC(T('iki sınır: eğim ve $V_{b1} - V_{TH}$ altı', 'two limits: slope, and below $V_{b1} - V_{TH}$')), fontsize=10)
# 3) üç yapı
for f_, c, lbl, knee in ((i_single, ACC, T('tek: $r_o$ = 4 kΩ', 'single: $r_o$ = 4 kΩ'), Vov), (i_deg, GRN, T('$R_S$ = 1 kΩ: 25 kΩ', '$R_S$ = 1 kΩ: 25 kΩ'), Vov + RS * I0), (i_cas, COB, T('kaskod: 88 kΩ', 'cascode: 88 kΩ'), 2 * Vov)):
    ax[1].plot(va, [f_(v) * 1e3 for v in va], color=c, lw=2, label=lbl); ax[1].plot(knee, f_(knee) * 1e3, 'o', color=c, ms=5)
ax[1].set_xlabel('$V_A$ (V)'); ax[1].set_ylabel('$I_A$ (mA)'); ax[1].set_ylim(0, 1.1); ax[1].legend(frameon=False, fontsize=9, loc='upper left'); clean(ax[1])
ax[1].set_title(DEC(T('noktalar: doyma kenarı ($g_m$ = 5 mS)', 'dots: edge of saturation ($g_m$ = 5 mS)')), fontsize=10)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e2-01-iv{SUF}.svg"))

# 4) Dejenere ve kaskod akım kaynağı
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
M = Fet(d, (1.6, 0), a='drain'); vbat(d, M.gate, '$V_{b1}$', h=1.0)
d.add(elm.Resistor().at(M.source).down(1.6).label('$R_S$', loc='bottom', color=GRN).color(GRN)); d.add(elm.Ground())
test(d, M.drain, h=3.4); L(d, (M.drain[0] + .3, M.drain[1] - .9), '$M_1$', halign='left')
L(d, (1.8, -5.0), T('(a) dejenere', '(a) degenerated'), fontsize=11, color=GRY)
M1 = Fet(d, (9.4, 0), a='drain'); vbat(d, M1.gate, '$V_{b1}$', l=1.8, h=1.0)
M2 = Fet(d, (M1.source[0], M1.source[1] - .5), a='drain'); d.add(elm.Line().at(M1.source).toy(M2.drain[1]))
vbat(d, M2.gate, '$V_{b2}$', l=.4, h=.9); d.add(elm.Ground().at(M2.source))
test(d, M1.drain, h=4.0, w=3.8); L(d, (M1.drain[0] + .3, M1.drain[1] - .9), T('$M_1$ (kaskod)', '$M_1$ (cascode)'), halign='left')
L(d, (M2.drain[0] + .3, M2.drain[1] - .9), T('$M_2$ (dejenere eden)', '$M_2$ (degenerating)'), halign='left')
L(d, (10.4, -5.0), T('(b) kaskod', '(b) cascode'), fontsize=11, color=GRY)
save_sd(d, str(OUT / f"e2-01-yapilar{SUF}.svg"))

# 5) Çıkış direnci - gerilim payı
fig, ax = plt.subplots(figsize=(6.2, 3.4)); gm = 5e-3; ro = 4e3
rs = np.linspace(0, 5e3, 200)
ax.plot(Vov + rs * I0, ((1 + gm * ro) * rs + ro) / 1e3, color=GRN, lw=2, label=T('direnç dejenerasyonu ($R_S$: 0…5 kΩ)', 'resistor degeneration ($R_S$: 0…5 kΩ)'))
ax.plot(Vov, ro / 1e3, 'o', color=ACC, ms=7, label=T('tek MOSFET', 'single MOSFET'))
ax.plot(2 * Vov, ((1 + gm * ro) * ro + ro) / 1e3, 's', color=COB, ms=7, label=T('kaskod', 'cascode'))
ax.annotate('', xy=(2 * Vov, 88), xytext=(2.2, 88), arrowprops=dict(arrowstyle='<->', color=GRY))
ax.text(1.3, 93, T('aynı 88 kΩ için\n1,8 V daha az pay', '1.8 V less headroom\nfor the same 88 kΩ'), ha='center', fontsize=9, color=GRY)
ax.set_xlabel(T('en küçük $V_A$ (V)', 'minimum $V_A$ (V)')); ax.set_ylabel(T('$R_{out}$ (kΩ)', '$R_{out}$ (kΩ)')); ax.set_ylim(0, 120); ax.legend(frameon=False, fontsize=9, loc='lower right'); clean(ax)
ax.set_title(DEC(T('$g_m$ = 5 mS, $r_o$ = 4 kΩ, $I_D$ = 0,5 mA', '$g_m$ = 5 mS, $r_o$ = 4 kΩ, $I_D$ = 0.5 mA')), fontsize=10)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e2-01-pay{SUF}.svg"))
