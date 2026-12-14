"""E1-05 şekilleri: ileri kutuplama, I-V karakteristiği, diyot sembolü, dekad/60 mV, VB-R1-D1 devresi ve grafik çözüm."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
from matplotlib.patches import FancyArrowPatch
import schemdraw, schemdraw.elements as elm
schemdraw.use('matplotlib')
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/razavi/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
def arrow(ax, a, b, c='black', lw=1.6, ms=13):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle='-|>', mutation_scale=ms, color=c, lw=lw))
def num(s): return s.replace('.', ',') if LANG == 'tr' else s

# 1) İleri kutuplama: p'ye +, n'ye -; elektronlar sağa, boşluklar sola, akım sağdan sola
fig, ax = plt.subplots(figsize=(7.0, 3.9))
ax.add_patch(plt.Rectangle((0, 0), 4, 2, fc='#9db4f5', ec='black', lw=1.3, alpha=.35))
ax.add_patch(plt.Rectangle((4, 0), 4, 2, fc='#ffb59e', ec='black', lw=1.3, alpha=.35))
ax.add_patch(plt.Rectangle((3.75, 0), .5, 2, fc='#fefefe', ec='none', alpha=.85))
ax.plot([4, 4], [0, 2], color='black', lw=.8, ls=':')
ax.text(.35, 1.55, 'n', fontsize=14, ha='center', color=COB, weight='bold')
ax.text(7.65, 1.55, 'p', fontsize=14, ha='center', color=ACC, weight='bold')
for x in np.arange(.9, 3.5, .55):
    ax.plot(x, .55, 'o', ms=6, color=COB)
for x in np.arange(4.6, 7.4, .55):
    ax.plot(x, 1.45, 'o', ms=7, mfc='none', mec=ACC, mew=1.6)
arrow(ax, (1.0, .25), (6.8, .25), COB); ax.text(4, -.25, T('elektronlar →', 'electrons →'), ha='center', fontsize=10, color=COB)
arrow(ax, (7.0, 1.75), (1.2, 1.75), ACC); ax.text(4, 2.15, T('← boşluklar', '← holes'), ha='center', fontsize=10, color=ACC)
ax.plot([0, -.6, -.6, 3.4], [1, 1, 3.4, 3.4], color='black', lw=1.5)
ax.plot([8, 8.6, 8.6, 4.6], [1, 1, 3.4, 3.4], color='black', lw=1.5)
ax.plot([3.4, 3.4], [3.1, 3.7], color='black', lw=1.5); ax.plot([4.6, 4.6], [2.9, 3.9], color='black', lw=2.6)
ax.plot([3.4, 4.6], [3.4, 3.4], alpha=0)
ax.text(3.15, 3.75, '−', fontsize=15, ha='center', color='black'); ax.text(4.85, 3.85, '+', fontsize=15, ha='center', color='black')
ax.text(4.0, 4.0, '$V_F$', fontsize=13, ha='center', color='black')
arrow(ax, (8.6, 2.6), (8.6, 1.6), 'black'); ax.text(8.8, 2.1, '$I$', fontsize=13, color='black')
ax.text(4, -.8, T('eklemin içinden geleneksel akım: p → n (sağdan sola); iki taşıyıcı da katkı yapar', 'conventional current through the junction: p → n (right to left); both carriers contribute'), ha='center', fontsize=9.5, color='black')
ax.set_xlim(-1, 9.4); ax.set_ylim(-1.1, 4.4); ax.set_aspect('equal'); ax.axis('off')
save_mpl(fig, str(OUT / f"e1-05-ileri-kutuplama{SUF}.svg"))

# 2) I-V karakteristiği (doğrusal eksen) + ters bölge büyütmesi
IS = 1e-16; VT = .026
V = np.linspace(-.6, .84, 600); I = IS * (np.exp(V / VT) - 1)
fig, ax = plt.subplots(figsize=(6.4, 3.8))
ax.plot(V, I * 1e3, color=COB, lw=2.3)
ax.axhline(0, color='black', lw=.8); ax.axvline(0, color='black', lw=.8)
ax.set_xlim(-.6, .86); ax.set_ylim(-1, 12)
ax.set_xlabel('$V_D$ (V)'); ax.set_ylabel('$I_D$ (mA)')
ax.text(-.3, 9.3, T('ters kutuplama\n$I_D \\approx -I_S$', 'reverse bias\n$I_D \\approx -I_S$'), ha='center', fontsize=10.5, color='black')
ax.text(.42, 7, T('ileri kutuplama\n$I_D = I_S(e^{V_D/V_T}-1)$', 'forward bias\n$I_D = I_S(e^{V_D/V_T}-1)$'), ha='center', fontsize=10.5, color='black')
ax.annotate(T('denge', 'equilibrium'), (0, 0), (.08, 2.2), fontsize=10, arrowprops=dict(arrowstyle='->', color='black'))
ax.grid(alpha=.2)
ins = fig.add_axes([.17, .3, .26, .2])
v2 = np.linspace(-.3, .02, 200); ins.plot(v2, IS * (np.exp(v2 / VT) - 1) * 1e18, color=ACC, lw=1.8)
ins.axhline(0, color='black', lw=.6); ins.axhline(-100, color=ACC, lw=.8, ls='--')
ins.set_ylim(-130, 30); ins.tick_params(labelsize=8); ins.set_title(T('büyütme (aA)', 'zoom (aA)'), fontsize=8.5)
ins.text(-.29, -125, '$-I_S$', fontsize=9, color=ACC)
for s in ins.spines.values(): s.set_linewidth(.6)
save_mpl(fig, str(OUT / f"e1-05-iv{SUF}.svg"))

# 3) Diyot sembolü ve pn karşılığı (anot = p, katot = n)
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2.2)
for y, fwd in ((0, True), (-3.2, False)):
    d += (L := elm.Line().right(1.2).at((0, y)))
    d += elm.Diode().right()
    d += elm.Line().right(1.2)
    if fwd: d += elm.CurrentLabel(top=True, ofst=.5).at(L).label('$I_D$')
    d += elm.Label().at((-.35, y)).label('+' if fwd else '−', fontsize=15)
    d += elm.Label().at((5.0, y)).label('−' if fwd else '+', fontsize=15)
    d += elm.Label().at((1.2, y - .55)).label(T('anot (p)', 'anode (p)'), fontsize=10.5)
    d += elm.Label().at((3.5, y - .55)).label(T('katot (n)', 'cathode (n)'), fontsize=10.5)
    d += elm.Label().at((2.3, y - 1.35)).label(T('ileri kutuplama: anot katottan pozitif → akım akar', 'forward bias: anode above cathode → current flows') if fwd else T('ters kutuplama: akım ≈ −$I_S$ (pratikte sıfır)', 'reverse bias: current ≈ −$I_S$ (practically zero)'), fontsize=9.5)
save_sd(d, str(OUT / f"e1-05-diyot-sembol{SUF}.svg"))

# 4) Yarı-logaritmik: dekad başına 60 mV; A (IS) büyüdükçe eğri sola kayar
fig, ax = plt.subplots(figsize=(6.4, 3.8))
V = np.linspace(.55, .9, 300)
for Is, c, lab in ((1e-16, COB, '$I_S = 10^{-16}$ A'), (1e-14, ACC, T('$I_S = 10^{-14}$ A (100× alan)', '$I_S = 10^{-14}$ A (100× area)'))):
    ax.semilogy(V, Is * np.exp(V / VT), color=c, lw=2.2, label=lab)
for i, v in ((1e-3, VT * np.log(1e-3 / 1e-16)), (1e-2, VT * np.log(1e-2 / 1e-16)), (1e-1, VT * np.log(1e-1 / 1e-16))):
    ax.plot(v, i, 'o', color=COB, ms=5)
    ax.text(v - .006, i * 1.5, num(f'{v*1e3:.0f} mV'), fontsize=9, ha='right', color='black')
ax.annotate('', (VT * np.log(1e-2 / 1e-16), 1e-3), (VT * np.log(1e-3 / 1e-16), 1e-3), arrowprops=dict(arrowstyle='<->', color='black'))
ax.text(.808, 4e-4, '≈ 60 mV', fontsize=10, ha='center', va='top', color='black')
ax.annotate('', (VT * np.log(1e-2 / 1e-16), 1e-2), (VT * np.log(1e-2 / 1e-16), 1e-3), arrowprops=dict(arrowstyle='<->', color='black'))
ax.text(.845, 3e-3, '×10', fontsize=10, color='black')
ax.set_ylim(1e-7, 1); ax.set_xlim(.55, .92)
ax.set_xlabel('$V_D$ (V)'); ax.set_ylabel('$I_D$ (A)'); ax.grid(alpha=.25, which='both'); ax.legend(frameon=False, fontsize=9.5, loc='upper left')
save_mpl(fig, str(OUT / f"e1-05-dekad{SUF}.svg"))

# 5) VB - R1 - D1 devresi
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2.2)
d += (B := elm.Battery().up().reverse().label('$V_B$', loc='bottom'))
d += (L := elm.Line().right(1.4))
d += elm.CurrentLabel(top=True, ofst=.25).at(L).label('$I_X$')
d += elm.Resistor().right().label('$R_1$').label(('+', '', '−'), loc='bottom')
d += (D := elm.Diode().down().label('$D_1$', loc='top').label(('+', '$V_{D1}$', '−'), loc='bottom'))
d += elm.Line().left().to(B.start)
save_sd(d, str(OUT / f"e1-05-devre{SUF}.svg"))

# 6) Grafik çözüm (bizim örneğimiz): VB = 2 V, R1 = 1 kΩ, IS = 1e-16 A
fig, ax = plt.subplots(figsize=(6.2, 3.6))
V = np.linspace(0, 2, 400)
ax.plot(V, (2 - V), color=ACC, lw=2.2, label=T('direnç: $I_X = (V_B - V_D)/R_1$', 'resistor: $I_X = (V_B - V_D)/R_1$'))
Vd = np.linspace(.6, .82, 200); ax.plot(Vd, 1e-16 * np.exp(Vd / VT) * 1e3, color=COB, lw=2.2, label=T('diyot: $I_X = I_S\\,e^{V_D/V_T}$', 'diode: $I_X = I_S\\,e^{V_D/V_T}$'))
ax.plot(.7834, 1.2166, 'o', color='black', ms=6)
ax.annotate(num('0.783 V, 1.217 mA'), (.7834, 1.2166), (1.0, 1.6), fontsize=10, arrowprops=dict(arrowstyle='->', color='black'))
ax.set_xlim(0, 2.05); ax.set_ylim(0, 2.2); ax.set_xlabel('$V_D$ (V)'); ax.set_ylabel('$I_X$ (mA)')
ax.grid(alpha=.25); ax.legend(frameon=False, fontsize=9.5, loc='upper right')
save_mpl(fig, str(OUT / f"e1-05-grafik-cozum{SUF}.svg"))
