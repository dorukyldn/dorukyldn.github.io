"""E1-25 şekilleri: emetörün bazı izlemesi (küçük sinyal), tasarım örneği, baypas kondansatörü ve frekans tepkisi, öz kutuplamalı CE katı, üç kutuplama yönteminin besleme duyarlılığı."""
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
VT = .026; IS = 1e-3 / np.exp(.8 / VT); BETA = 100
def bis(f, lo=1e-9, hi=.1):
    for _ in range(300):
        m = (lo * hi) ** .5
        if f(m) > 0: hi = m
        else: lo = m
    return m
def deg(VCC, R1=6e3, R2=9e3, RE=100):
    Vth = VCC * R2 / (R1 + R2); Rth = R1 * R2 / (R1 + R2)
    return bis(lambda ic: ic / BETA * Rth + VT * np.log(ic / IS) + ic * (1 + 1 / BETA) * RE - Vth)
def selfb(VCC, RC=600, RF=6e3): return bis(lambda ic: VT * np.log(ic / IS) - (VCC - RC * ic * (1 + 1 / BETA) - RF * ic / BETA))
def plain(VCC): return bis(lambda ic: VT * np.log(ic / IS) - .8 * VCC / 1.5)
def bjt(d, x, y): return d.add(elm.BjtNpn(circle=False).theta(0).at((x, y)).anchor('base'))

# 1) Küçük sinyal: v_e / v_x
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
d.add(elm.SourceSin().at((0, 0)).up(4.5).label('$v_x$', loc='top'))
d.add(elm.Line().right(2.0)); d.add(elm.Dot()); L(d, (2.0, 4.85), 'B')
d.add(elm.Resistor().down(2.5).label('$r_\\pi$', loc='top')); L(d, (2.35, 4.1), '+'); L(d, (2.4, 3.25), '$v_\\pi$', halign='left'); L(d, (2.35, 2.35), '−')
d.add(elm.Line().right(2.2)); d.add(elm.Dot())
d.add(elm.SourceControlledI().at((4.2, 4.5)).down(2.5).label('$g_m v_\\pi$', loc='bottom', ofst=.15))
d.add(elm.Line().at((4.2, 2.0)).right(1.4)); d.add(elm.Dot(open=True)); L(d, (5.9, 2.0), '$v_e$', color=ACC, halign='left')
d.add(elm.Resistor().at((3.1, 2.0)).down(2.0).label('$R_E$', loc='bottom', color=ACC).color(ACC))
d.add(elm.Line().at((4.2, 4.5)).right(3.4)); d.add(elm.Resistor().down(4.5).label('$R_C$', loc='bottom'))
d.add(elm.Line().at((0, 0)).right(7.6))
L(d, (3.7, -.6), '$v_e/v_x \\approx R_E/(1/g_m + R_E)$', color=ACC)
save_sd(d, str(OUT / f"e1-25-izleme{SUF}.svg"))

# 2) Tasarım örneği (değerlerle)
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=2)
Q = bjt(d, 2.6, 2.0)
d.add(elm.Line().at(Q.base).left(1.2)); d.add(elm.Dot()); xb, yb = Q.base[0] - 1.2, Q.base[1]
d.add(elm.Resistor().at((xb, yb)).up(2.2).label('$R_1$ = 6 kΩ', loc='top')); yt = yb + 2.2
d.add(elm.Resistor().at((xb, yb)).down(2.6).label('$R_2$ = 9 kΩ', loc='top')); d.add(elm.Ground())
d.add(elm.Resistor().at(Q.emitter).down(1.4).label('$R_E$ = 100 Ω', loc='bottom', color=ACC).color(ACC)); d.add(elm.Ground())
d.add(elm.Resistor().at(Q.collector).up(yt - Q.collector[1]).label('$R_C$ = 600 Ω', loc='bottom'))
d.add(elm.Line().at((xb, yt)).to((Q.collector[0] + .6, yt))); L(d, ((xb + Q.collector[0]) / 2, yt + .35), DEC('$V_{CC}$ = 1.5 V'))
L(d, (xb - .25, yb + .35), DEC('0.9 V'), color=GRN, halign='right', fontsize=10)
L(d, (Q.emitter[0] + .3, Q.emitter[1] - .1), DEC('0.1 V'), color=GRN, halign='left', fontsize=10)
L(d, (Q.collector[0] + .3, Q.collector[1] + .25), DEC('0.9 V'), color=GRN, halign='left', fontsize=10)
save_sd(d, str(OUT / f"e1-25-tasarim{SUF}.svg"))

# 3) Baypas kondansatörü: devre
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
Q = bjt(d, 2.0, 2.0)
d.add(elm.Line().at(Q.base).left(.8)); d.add(elm.Dot(open=True)); L(d, (Q.base[0] - 1.05, Q.base[1]), '$v_{in}$', halign='right')
d.add(elm.Line().at(Q.emitter).down(.3)); xe, ye = Q.emitter[0], Q.emitter[1] - .3
d.add(elm.Line().at((xe, ye)).left(.7)); d.add(elm.Resistor().down(1.5).label('$R_E$', loc='top', color=ACC).color(ACC)); d.add(elm.Ground())
d.add(elm.Line().at((xe, ye)).right(.7)); d.add(elm.Capacitor().down(1.5).label('$C_E$', loc='bottom', color=COB).color(COB)); d.add(elm.Ground())
d.add(elm.Resistor().at(Q.collector).up(1.8).label('$R_C$', loc='top'))
d.add(elm.Line().left(.6)); d.add(elm.Line().right(1.2)); L(d, (Q.collector[0] + .9, Q.collector[1] + 2.15), '$V_{CC}$')
d.add(elm.Line().at(Q.collector).right(.9)); d.add(elm.Dot(open=True)); L(d, (Q.collector[0] + 1.2, Q.collector[1]), '$v_{out}$', halign='left')
save_sd(d, str(OUT / f"e1-25-baypas{SUF}.svg"))

# 4) Baypaslı kazancın frekans tepkisi
f = np.logspace(-1, 4, 400); w = 2 * np.pi * f; gm = 1 / 26
fig, ax = plt.subplots(figsize=(6.4, 2.9))
for C, c, lb in ((100e-6, ACC, '$C_E$ = 100 µF'), (1e-3, COB, '$C_E$ = 1 mF')):
    ZE = 1 / (1 / 100 + 1j * w * C)
    ax.semilogx(f, np.abs(600 / (1 / gm + ZE)), color=c, lw=2, label=lb)
ax.axhline(600 / 126, color=GRY, ls='--', lw=.8); ax.text(9000, 600 / 126 + .8, DEC(f'{600 / 126:.2f}') + T(' (baypassız)', ' (no bypass)'), fontsize=9, color=GRY, ha='right')
ax.axhline(600 * gm, color=GRY, ls=':', lw=.8); ax.text(.12, 600 * gm + .8, DEC(f'{600 * gm:.1f}') + ' ($g_m R_C$)', fontsize=9, color=GRY)
ax.axvline(20, color=GRY, ls=':', lw=.8); ax.text(21, 1, '20 Hz', fontsize=9, color=GRY)
ax.set_xlabel(T('frekans (Hz)', 'frequency (Hz)')); ax.set_ylabel('|$A_v$|'); ax.set_ylim(0, 27); ax.grid(alpha=.25, which='both'); ax.legend(fontsize=9, frameon=False, loc='center right'); clean(ax)
save_mpl(fig, str(OUT / f"e1-25-baypas-f{SUF}.svg"))

# 5) Öz kutuplamalı CE
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
Q = bjt(d, 2.6, 2.0); d.add(elm.Ground().at(Q.emitter))
d.add(elm.Line().at(Q.collector).up(.4)); d.add(elm.Dot()); xc, yc = Q.collector[0], Q.collector[1] + .4
rc = d.add(elm.Resistor().at((xc, yc)).up(1.8).label('$R_C$', loc='bottom'))
d.add(elm.Line().left(.6)); d.add(elm.Line().right(1.2)); L(d, (xc + .7, yc + 2.15), '$V_{CC}$')
d.add(elm.Line().at((xc, yc)).left(1.0)); rf = d.add(elm.Resistor().down(yc - Q.base[1]).label('$R_F$', loc='top', color=COB).color(COB)) if False else None
xb, yb = Q.base
d.add(elm.Line().at((xc, yc)).to((xb - 1.2, yc))); rf = d.add(elm.Resistor().at((xb - 1.2, yc)).down(yc - yb).label('$R_F$', loc='bottom', color=COB).color(COB))
d.add(elm.Line().at((xb - 1.2, yb)).to(Q.base)); d.add(elm.Dot().at((xb - 1.2, yb)))
d.add(elm.CurrentLabel(top=False, reverse=False, ofst=.3, length=.6).at(rf).label('$I_B$', color=COB))
d.add(elm.CurrentLabel(top=True, reverse=False, ofst=.3, length=.6).at(rc).label('$I_C$')) if False else None
d.add(elm.Line().at((xb - 1.2, yb)).left(.9)); d.add(elm.Dot(open=True)); L(d, (xb - 2.35, yb), '$v_{in}$', halign='right')
d.add(elm.Line().at((xc, yc)).right(1.0)); d.add(elm.Dot(open=True)); L(d, (xc + 1.3, yc), '$v_{out}$', halign='left')
L(d, (xc + .3, Q.emitter[1] + .3), T('$V_B = V_C - I_B R_F < V_C$\n→ doymaz', '$V_B = V_C - I_B R_F < V_C$\n→ no saturation'), color=GRN, halign='left', fontsize=10)
save_sd(d, str(OUT / f"e1-25-oz{SUF}.svg"))

# 6) Üç yöntemin besleme duyarlılığı
dv = np.linspace(-.05, .05, 81); V = 1.5 * (1 + dv)
fig, ax = plt.subplots(figsize=(6.4, 3.0))
for fn, c, lb in ((plain, 'black', T('basit bölücü', 'plain divider')), (deg, GRN, T('bölücü + $R_E$ = 100 Ω', 'divider + $R_E$ = 100 Ω')), (selfb, COB, T('öz kutuplama ($R_F$ = 6 kΩ)', 'self-biased ($R_F$ = 6 kΩ)'))):
    i0 = fn(1.5); y = np.array([fn(v) for v in V]) / i0
    ax.plot(dv * 100, y, color=c, lw=2, label=lb + f'  (+5%: {DEC(f"×{y[-1]:.2f}")})')
ax.set_xlabel(T('$V_{CC}$ değişimi (%)', 'change in $V_{CC}$ (%)')); ax.set_ylabel(T('$I_C$ / (nominal $I_C$)', '$I_C$ / (nominal $I_C$)')); ax.set_ylim(0, 5); ax.grid(alpha=.25)
ax.legend(fontsize=9, frameon=False, loc='upper left'); clean(ax)
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, p: DEC(f'{v:g}')))
save_mpl(fig, str(OUT / f"e1-25-karsilastirma{SUF}.svg"))
print(deg(1.5), selfb(1.5))
