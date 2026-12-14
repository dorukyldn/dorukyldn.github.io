"""E1-22 şekilleri: kaskat katlar (blok, devre, küçük sinyal), kazanç değişimi ve sinyal genliğiyle bozulma, emetör dejenerasyonlu CE katı ve küçük sinyal eşdeğeri, kazancın I_C ile duyarlılığı."""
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
VT = .026; IS = 1e-3 / np.exp(.75 / VT)
def solve(vin, RE):
    lo, hi = 1e-9, 1e-1
    for _ in range(200):
        m = (lo * hi) ** .5
        if VT * np.log(m / IS) + m * RE - vin > 0: hi = m
        else: lo = m
    return m

# 1) Kaskat blok diyagramı
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
d.add(dsp.Line().at((0, 0)).right(1.2).label('$v_{in}$', loc='left'))
d.add(dsp.Amp().right().label('$A_{v1}$', loc='top'))
d.add(dsp.Line().right(1.4)); d.add(elm.Dot()); L(d, (4.25, .45), 'X')
d.add(dsp.Amp().right().label('$A_{v2}$', loc='top'))
d.add(dsp.Line().right(1.2).label('$v_{out}$', loc='right'))
L(d, (3.9, -1.0), '$v_{out}/v_{in} = (v_X/v_{in})(v_{out}/v_X) = A_{v1} A_{v2}$', fontsize=12)
save_sd(d, str(OUT / f"e1-22-kaskat-blok{SUF}.svg"))

# 2) İki katlı CE devresi
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
Q1 = d.add(elm.BjtNpn(circle=False).theta(0).at((1.5, 2.0)).anchor('base')); L(d, (Q1.base[0] + 1.25, Q1.base[1] - .1), '$Q_1$', halign='left')
d.add(elm.Ground().at(Q1.emitter)); d.add(elm.Line().at(Q1.base).left(.8)); d.add(elm.Dot(open=True)); L(d, (Q1.base[0] - 1.05, Q1.base[1]), '$v_{in}$', halign='right')
d.add(elm.Resistor().at(Q1.collector).up(1.8).label('$R_{C1}$', loc='top'))
x1, y1 = Q1.collector
d.add(elm.Line().at((x1, y1)).right(1.6)); d.add(elm.Dot()); L(d, (x1 + .9, y1 + .35), 'X')
Q2 = d.add(elm.BjtNpn(circle=False).theta(0).at((x1 + 1.6, y1)).anchor('base')); L(d, (x1 + 2.85, y1 - .1), '$Q_2$', halign='left')
d.add(elm.Ground().at(Q2.emitter))
d.add(elm.Resistor().at(Q2.collector).up(1.8).label('$R_{C2}$', loc='top'))
d.add(elm.Line().at((x1, y1 + 1.8)).to((Q2.collector[0] + .6, y1 + 1.8 + Q2.collector[1] - y1))) if False else None
yt = Q2.collector[1] + 1.8
d.add(elm.Line().at((x1, y1 + 1.8)).to((x1, yt))) if abs(yt - y1 - 1.8) > 1e-3 else None
d.add(elm.Line().at((x1, yt)).to((Q2.collector[0] + .6, yt))); L(d, ((x1 + Q2.collector[0]) / 2, yt + .35), '$V_{CC}$')
d.add(elm.Line().at(Q2.collector).right(.9)); d.add(elm.Dot(open=True)); L(d, (Q2.collector[0] + 1.2, Q2.collector[1]), '$v_{out}$', halign='left')
save_sd(d, str(OUT / f"e1-22-kaskat{SUF}.svg"))

# 3) Kaskatın küçük sinyal eşdeğeri (r_o kesikli)
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=2)
d.add(elm.SourceSin().at((0, 0)).up(3).label('$v_{in}$', loc='top'))
d.add(elm.Line().right(1.4)); d.add(elm.Resistor().down(3).label('$r_{\\pi1}$', loc='bottom'))
d.add(elm.SourceControlledI().at((3.2, 3)).down(3).label('$g_{m1} v_{\\pi1}$', loc='bottom', ofst=.15))
d.add(elm.Line().at((3.2, 3)).right(2.2)); d.add(elm.Resistor().down(3).color(GRY).linestyle('--').label('$r_{o1}$', loc='bottom', color=GRY))
d.add(elm.Line().at((5.4, 3)).right(1.4)); d.add(elm.Resistor().down(3).label('$R_{C1}$', loc='bottom'))
d.add(elm.Line().at((6.8, 3)).right(1.4)); d.add(elm.Dot()); L(d, (8.2, 3.35), 'X')
d.add(elm.Resistor().down(3).color(ACC).label('$r_{\\pi2}$', loc='bottom', color=ACC))
d.add(elm.SourceControlledI().at((10.0, 3)).down(3).label('$g_{m2} v_{\\pi2}$', loc='bottom', ofst=.15))
d.add(elm.Line().at((8.2, 3)).to((10.0, 3)))
d.add(elm.Line().at((10.0, 3)).right(2.2)); d.add(elm.Resistor().down(3).color(GRY).linestyle('--').label('$r_{o2}$', loc='bottom', color=GRY))
d.add(elm.Line().at((12.2, 3)).right(1.4)); d.add(elm.Resistor().down(3).label('$R_{C2}$', loc='bottom'))
d.add(elm.Line().at((12.2, 3)).up(.7)); d.add(elm.Dot(open=True)); L(d, (12.55, 3.7), '$v_{out}$', halign='left')
d.add(elm.Line().at((0, 0)).right(13.6))
L(d, (6.0, -.6), T('1. katın yükü: $R_{C1} \\parallel r_{o1} \\parallel r_{\\pi2}$', 'load of stage 1: $R_{C1} \\parallel r_{o1} \\parallel r_{\\pi2}$'), color=ACC)
save_sd(d, str(OUT / f"e1-22-kaskat-ks{SUF}.svg"))

# 4) Sinyal genliğiyle kazanç değişimi: ±18 mV
t = np.linspace(0, 2, 600); s = np.sin(2 * np.pi * t)
ic0 = 1e-3 * np.exp(.018 * s / VT); vout0 = 5 - 1000 * ic0
ic1 = np.array([solve(.95 + .155 * x, 200) for x in s]); vout1 = 5 - 1000 * ic1
fig, axs = plt.subplots(1, 3, figsize=(8.4, 2.7))
axs[0].plot(t, 750 + 18 * s, color=COB, lw=2); axs[0].axhline(750, color=GRY, ls='--', lw=.8); axs[0].set_title('$V_{BE}$ (mV)', fontsize=10.5)
axs[0].text(.25, 772, '+18', ha='center', fontsize=9, color=COB); axs[0].text(.75, 722, '−18', ha='center', fontsize=9, color=COB); axs[0].set_ylim(715, 785)
axs[1].plot(t, ic0 * 1e3, color=ACC, lw=2); axs[1].axhline(1, color=GRY, ls='--', lw=.8); axs[1].set_title('$I_C$ (mA)', fontsize=10.5)
axs[1].text(.25, 2.05, T('2 mA: $A_v$ ≈ −77', '2 mA: $A_v$ ≈ −77'), ha='center', fontsize=8.5, color=ACC); axs[1].text(.75, .3, DEC('0.5 mA: $A_v$ ≈ −19'), ha='center', fontsize=8.5, color=ACC); axs[1].set_ylim(0, 2.4)
axs[2].plot(t, vout0, color='black', lw=2, label='$R_E$ = 0'); axs[2].plot(t, vout1, color=GRN, lw=1.6, ls='--', label=T('$R_E$ = 200 Ω (±155 mV giriş)', '$R_E$ = 200 Ω (±155 mV input)'))
axs[2].axhline(4, color=GRY, ls='--', lw=.8); axs[2].set_title('$V_{out}$ (V)', fontsize=10.5); axs[2].set_ylim(2.6, 5.2); axs[2].legend(fontsize=7.5, frameon=False, loc='upper right')
for ax in axs: ax.set_xticks([]); ax.set_xlabel(T('zaman', 'time'), fontsize=9.5); clean(ax); ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, p: DEC(f'{v:g}')))
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-22-bozulma{SUF}.svg"))

# 5) Emetör dejenerasyonlu CE
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
Q = d.add(elm.BjtNpn(circle=False).theta(0).at((2.0, 2.0)).anchor('base'))
d.add(elm.Line().at(Q.base).left(.8)); d.add(elm.Dot(open=True)); L(d, (Q.base[0] - 1.05, Q.base[1]), '$v_{in}$', halign='right')
d.add(elm.Resistor().at(Q.emitter).down(1.5).label('$R_E$', loc='bottom', color=ACC).color(ACC)); d.add(elm.Ground())
d.add(elm.Resistor().at(Q.collector).up(1.8).label('$R_C$', loc='top'))
d.add(elm.Line().left(.6)); d.add(elm.Line().right(1.2)); L(d, (Q.collector[0] + .9, Q.collector[1] + 2.15), '$V_{CC}$')
d.add(elm.Line().at(Q.collector).right(.9)); d.add(elm.Dot(open=True)); L(d, (Q.collector[0] + 1.2, Q.collector[1]), '$v_{out}$', halign='left')
save_sd(d, str(OUT / f"e1-22-dejen{SUF}.svg"))

# 6) Dejenerasyonlu CE küçük sinyal eşdeğeri
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
d.add(elm.SourceSin().at((0, 0)).up(4.5).label('$v_{in}$', loc='top'))
d.add(elm.Line().right(2.0)); d.add(elm.Dot()); L(d, (2.0, 4.85), 'B')
d.add(elm.Resistor().down(2.5).label('$r_\\pi$', loc='top')); L(d, (2.35, 4.1), '+'); L(d, (2.4, 3.25), '$v_\\pi$', halign='left'); L(d, (2.35, 2.35), '−')
d.add(elm.Line().right(2.2)); d.add(elm.Dot()); L(d, (4.55, 1.7), 'E', halign='left')
d.add(elm.SourceControlledI().at((4.2, 4.5)).down(2.5).label('$g_m v_\\pi$', loc='bottom', ofst=.15))
d.add(elm.Resistor().at((3.1, 2.0)).down(2.0).label('$R_E$', loc='bottom', color=ACC).color(ACC))
d.add(elm.Line().at((4.2, 4.5)).right(1.8)); d.add(elm.Resistor().down(4.5).label('$R_C$', loc='bottom'))
d.add(elm.Line().at((6.0, 4.5)).up(.6)); d.add(elm.Dot(open=True)); L(d, (6.35, 5.15), '$v_{out}$', halign='left')
d.add(elm.Line().at((0, 0)).right(6.0))
save_sd(d, str(OUT / f"e1-22-dejen-ks{SUF}.svg"))

# 7) Duyarlılık: kazancın I_C ile değişimi
fig, ax = plt.subplots(figsize=(6.4, 3.0))
ic = np.linspace(.5e-3, 1.5e-3, 200)
for RE, c in ((0, 'black'), (100, COB), (200, GRN), (500, ACC)):
    a = 1000 / (VT / ic + RE); a0 = 1000 / (VT / 1e-3 + RE)
    ax.plot(ic * 1e3, a / a0, color=c, lw=2, label=f'$R_E$ = {RE} Ω  (|$A_v$| = {DEC(f"{a0:.1f}")})')
ax.axvline(1, color=GRY, ls=':', lw=.8)
ax.set_xlabel('$I_C$ (mA)'); ax.set_ylabel(T('kazanç / (1 mA\'deki kazanç)', 'gain / (gain at 1 mA)')); ax.grid(alpha=.25)
ax.legend(fontsize=8.5, frameon=False, loc='upper left'); clean(ax)
ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda v, p: DEC(f'{v:g}'))); ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, p: DEC(f'{v:g}')))
save_mpl(fig, str(OUT / f"e1-22-duyarlilik{SUF}.svg"))
