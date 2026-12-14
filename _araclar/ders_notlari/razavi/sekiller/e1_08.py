"""E1-08 şekilleri: diyotlu regülatör ve bölücü karşılaştırması, açılma eşiği, iki örnek devre, seri elemanların yer değiştirmesi."""
import pathlib, sys, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
import schemdraw, schemdraw.elements as elm
schemdraw.use('matplotlib')
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/razavi/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
def num(s): return s.replace('.', ',') if LANG == 'tr' else s
def plane(ax, xl, yl):
    ax.axhline(0, color='black', lw=.9); ax.axvline(0, color='black', lw=.9)
    ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values(): s.set_visible(False)
    ax.text(1.0, -.02, xl, transform=ax.transAxes, ha='right', va='top', fontsize=11, color='black')
    ax.text(.0, 1.0, yl, transform=ax.transAxes, ha='left', va='top', fontsize=11, color='black')

# 1) Regülatör ve bölücü devreleri
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2.0)
d += (B := elm.Battery().up().reverse().label('3 V', loc='bottom'))
d += elm.Resistor().right().label('$R_1$')
d += (N := elm.Dot())
d += elm.Diode().down(1.0).label('$D_1$', loc='bottom'); d += elm.Diode().down(1.0).label('$D_2$', loc='bottom')
d += elm.Line().left().to(B.start)
d += elm.Line().right(1.8).at(N.center); d += elm.RBox(w=1.3, h=1.1).down(2.0).label('BT', loc='center', fontsize=10); d += elm.Line().left(1.8)
d += elm.Label().at((2.6, -.8)).label(T('(a) diyotlu', '(a) with diodes'), fontsize=12)
x0 = 7.0
d += (B2 := elm.Battery().up().reverse().at((x0, 0)).label('3 V', loc='bottom'))
d += elm.Resistor().right().label('$R_1$')
d += (N2 := elm.Dot())
d += elm.Resistor().down(2.0).label('$R_2$', loc='bottom')
d += elm.Line().left().to(B2.start)
d += elm.Line().right(1.8).at(N2.center); d += elm.RBox(w=1.3, h=1.1).down(2.0).label('BT', loc='center', fontsize=10); d += elm.Line().left(1.8)
d += elm.Label().at((x0 + 2.6, -.8)).label(T('(b) dirençli bölücü', '(b) resistive divider'), fontsize=12)
save_sd(d, str(OUT / f"e1-08-regulator-devre{SUF}.svg"))

# 2) Karşılaştırma (bu notlara ait): yük akımı ve pil gerilimi değişirken çıkış
IS = 1e-16; VT = .026
Id = lambda V: IS * np.exp(V / 2 / VT)
R1 = 1.4 / (1e-3 + Id(1.6)); R2 = 1.6 / Id(1.6)
def vreg(IL, Vb=3.0):
    a, b = .5, Vb
    for _ in range(100):
        m = (a + b) / 2
        if ((Vb - m) / R1 - IL - Id(m)) > 0: a = m
        else: b = m
    return m
def vdiv(IL, Vb=3.0): return Vb * R2 / (R1 + R2) - IL * R1 * R2 / (R1 + R2)
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.2, 2.8))
IL = np.linspace(0, 2.2e-3, 60)
a1.plot(IL * 1e3, [vreg(i) for i in IL], color=COB, lw=2.3, label=T('iki diyot', 'two diodes'))
a1.plot(IL * 1e3, [vdiv(i) for i in IL], color=ACC, lw=2.3, ls='--', label=T('bölücü', 'divider'))
a1.set_xlabel(T('yük akımı (mA)', 'load current (mA)')); a1.set_ylabel(T('çıkış (V)', 'output (V)')); a1.grid(alpha=.25); a1.legend(frameon=False, fontsize=9.5)
a1.set_title(T('pil 3 V', 'battery 3 V'), fontsize=10.5)
Vb = np.linspace(2.5, 3.2, 40)
a2.plot(Vb, [vreg(1e-3, v) for v in Vb], color=COB, lw=2.3); a2.plot(Vb, [vdiv(1e-3, v) for v in Vb], color=ACC, lw=2.3, ls='--')
a2.set_xlabel(T('pil gerilimi (V)', 'battery voltage (V)')); a2.grid(alpha=.25); a2.set_title(T('yük 1 mA', 'load 1 mA'), fontsize=10.5)
for a in (a1, a2): a.set_ylim(1.2, 1.8)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-08-regulator-egri{SUF}.svg"))

# 3) Açılma eşiği: sabit gerilim modelinde köşe
fig, ax = plt.subplots(figsize=(4.6, 2.9))
ax.plot([-.5, .75, .75], [0, 0, 2.2], color=COB, lw=2.4)
ax.plot(.75, 0, 'o', color=ACC, ms=8)
ax.annotate(T('açılmanın eşiğinde:\n$V_D = V_{D,on}$, $I_D \\approx 0$', 'at the edge of turning on:\n$V_D = V_{D,on}$, $I_D \\approx 0$'), (.75, 0), (-.45, 1.1), fontsize=10, color='black', arrowprops=dict(arrowstyle='->', color='black'))
ax.text(.8, 1.6, T('açık', 'on'), fontsize=10, color='black'); ax.text(.0, -.35, T('kapalı', 'off'), fontsize=10, color='black')
ax.set_xlim(-.55, 1.1); ax.set_ylim(-.5, 2.3); plane(ax, '$V_D$', '$I_D$')
ax.text(.75, -.12, '$V_{D,on}$', ha='center', va='top', fontsize=10, color=ACC)
save_mpl(fig, str(OUT / f"e1-08-esik{SUF}.svg"))

# 4) Örnek devreler
def ex(d, x0, swap, lab):
    d += (S := elm.SourceV().up().at((x0, 0)).label('$V_X$', loc='bottom'))
    d += (L := elm.Line().right(.9)); d += elm.CurrentLabel(top=True, ofst=.2).at(L).label('$I_X$')
    if swap: d += elm.Diode().right().label('$D_1$')
    else: d += elm.Resistor().right().label('$R_1$')
    d += (N := elm.Dot()); d += elm.Label().at((N.center[0] + .1, N.center[1] + .45)).label('N', fontsize=12)
    if swap: d += elm.Resistor().down(1.0).label('$R_1$', loc='bottom')
    else: d += elm.Diode().down(1.0).label('$D_1$', loc='bottom')
    d += elm.Battery().down(1.0).reverse().label('$V_B$', loc='bottom')
    d += elm.Line().left().to(S.start)
    d += elm.Label().at((x0 + 1.6, -.8)).label(lab, fontsize=12)
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2.0)
ex(d, 0, False, T('(a) Örnek 1', '(a) Example 1')); ex(d, 6.5, True, T('(b) Örnek 2', '(b) Example 2'))
save_sd(d, str(OUT / f"e1-08-ornek-devre{SUF}.svg"))
VX1 = 1.0; VON = .7; VB = .3
x = np.array([-1.5, VX1, 3.0])
fig, axs = plt.subplots(1, 3, figsize=(6.8, 2.5))
plane(axs[0], '$V_X$', '$I_X$ (a, b)'); axs[0].plot([-1.5, VX1], [0, 0], color=COB, lw=2.4); axs[0].plot([VX1, 3], [0, 2.0 * .5], color=COB, lw=2.4)
axs[0].text(2.0, .2, '$1/R_1$', fontsize=10.5, color='black')
plane(axs[1], '$V_X$', T('$V_N$ (Örnek 1)', '$V_N$ (Example 1)')); axs[1].plot([-1.5, VX1], [-1.5, VX1], color=ACC, lw=2.4); axs[1].plot([VX1, 3], [VX1, VX1], color=ACC, lw=2.4)
axs[1].text(1.2, 1.12, '$V_{D,on}+V_B$', fontsize=10, color='black'); axs[1].set_ylim(-1.6, 1.8)
plane(axs[2], '$V_X$', T('$V_N$ (Örnek 2)', '$V_N$ (Example 2)')); axs[2].plot([-1.5, VX1], [VB, VB], color='#1f9e5a', lw=2.4); axs[2].plot([VX1, 3], [VB, 3 - VON], color='#1f9e5a', lw=2.4)
axs[2].text(-1.4, VB + .12, '$V_B$', fontsize=10.5, color='black'); axs[2].text(1.6, 1.85, '$V_X - V_{D,on}$', fontsize=10, color='black'); axs[2].set_ylim(-1.6, 2.6)
for a in axs:
    a.axvline(VX1, color='black', lw=.7, ls=':'); a.text(VX1, a.get_ylim()[0] if a is not axs[0] else -.12, '$V_{X1}$', ha='center', va='top' if a is axs[0] else 'bottom', fontsize=10, color='black')
axs[0].set_ylim(-.4, 1.2)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-08-ornek-egri{SUF}.svg"))

# 5) Seri iki uçlu elemanların yer değiştirmesi
fig, ax = plt.subplots(figsize=(6.6, 1.9)); ax.axis('off'); ax.set_xlim(0, 13); ax.set_ylim(0, 2.4)
def chain(x0, order):
    ax.plot([x0, x0 + .5], [1.2, 1.2], color='black', lw=1.4)
    for i, k in enumerate(order):
        xx = x0 + .5 + i * 1.6
        ax.add_patch(FancyBboxPatch((xx, .8), 1.0, .8, boxstyle='round,pad=0.02', fc='none', ec='black', lw=1.4))
        ax.text(xx + .5, 1.2, k, ha='center', va='center', fontsize=12, color='black')
        ax.plot([xx + 1.0, xx + 1.6], [1.2, 1.2], color='black', lw=1.4)
    ax.plot(x0, 1.2, 'o', color='black', ms=5); ax.plot(x0 + .5 + 3 * 1.6 - .6 + .6, 1.2, 'o', color='black', ms=5)
chain(.3, '123'); ax.text(6.5, 1.2, '≡', fontsize=22, ha='center', va='center', color='black'); chain(7.4, '213')
ax.text(6.5, .1, T('dışarıdan bakınca (aynı iki uç, aynı akım) iki kutu ayırt edilemez', 'seen from the two outer terminals, the two boxes are indistinguishable'), fontsize=10, ha='center', color='black')
save_mpl(fig, str(OUT / f"e1-08-seri{SUF}.svg"))
