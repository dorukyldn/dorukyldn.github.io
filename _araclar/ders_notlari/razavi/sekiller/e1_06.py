"""E1-06 şekilleri: direnç/pil I-V gözlemleri, diyot modelleri, eşdeğer devreler, Bluetooth alıcı, sınırlayıcı, ters kırılma."""
import pathlib, sys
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
def arrow(ax, a, b, c='black', lw=1.6, ms=13):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle='-|>', mutation_scale=ms, color=c, lw=lw))
def axes0(ax, xl, yl):
    ax.axhline(0, color='black', lw=.9); ax.axvline(0, color='black', lw=.9)
    ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values(): s.set_visible(False)
    ax.text(1.0, -.02, xl, transform=ax.transAxes, ha='right', va='top', fontsize=11, color='black')
    ax.text(.52, 1.0, yl, transform=ax.transAxes, ha='left', va='top', fontsize=11, color='black')
GRN = '#1f9e5a'

# 1) Gözlemler: (a) yalnız direnç, R küçülürse dikleşir / büyürse yataylaşır; (b) direnç + pil: VB etrafında döner
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.6, 3.0))
v = np.linspace(-2, 2, 10)
for g, c, lab in ((.5, 'black', '$R_1$'), (2, COB, T('küçük $R_1$', 'smaller $R_1$')), (25, ACC, T('çok küçük $R_1$', 'very small $R_1$')), (.06, GRN, T('çok büyük $R_1$', 'very large $R_1$'))):
    a1.plot(v, g * v, color=c, lw=2, label=lab)
a1.set_xlim(-2, 2); a1.set_ylim(-2, 2); axes0(a1, '$V_X$', '$I_X$'); a1.set_title(T('(a) yalnız direnç', '(a) resistor alone'), fontsize=11)
a1.legend(frameon=False, fontsize=9, loc='lower right', handlelength=1.2)
VB = .8; v = np.linspace(-1, 2.2, 10)
for g, c in ((.5, 'black'), (2, COB), (25, ACC)):
    a2.plot(v, g * (v - VB), color=c, lw=2)
a2.plot(VB, 0, 'o', color='black', ms=5); a2.text(VB + .05, -.3, '$V_B$', fontsize=11, color='black')
a2.text(1.45, -1.5, T('eğim $1/R_1$', 'slope $1/R_1$'), fontsize=10, color='black')
a2.set_xlim(-1, 2.2); a2.set_ylim(-2, 2); axes0(a2, '$V_X$', '$I_X$'); a2.set_title(T('(b) direnç + seri pil $V_B$', '(b) resistor + series battery $V_B$'), fontsize=11)
fig.tight_layout()
save_mpl(fig, str(OUT / f"e1-06-direnc-pil{SUF}.svg"))

# 2) Üç model: üstel, sabit gerilim, ideal
VT = .026; IS = 1e-16
fig, ax = plt.subplots(figsize=(6.2, 3.6))
V = np.linspace(-.3, .84, 500); ax.plot(V, IS * np.exp(V / VT) * 1e3, color=COB, lw=2.2, label=T('üstel model', 'exponential model'))
ax.plot([-.3, .75, .75], [0, 0, 10], color=ACC, lw=2.2, label=T('sabit gerilim modeli ($V_{D,on}$ = 0,75 V)', 'constant-voltage model ($V_{D,on}$ = 0.75 V)'))
ax.plot([-.3, 0, 0], [0, 0, 10], color=GRN, lw=2.2, ls='--', label=T('ideal diyot', 'ideal diode'))
ax.set_xlim(-.3, .9); ax.set_ylim(-.5, 10); ax.set_xlabel('$V_D$ (V)'); ax.set_ylabel('$I_D$ (mA)')
ax.grid(alpha=.25); ax.legend(frameon=False, fontsize=9, loc='upper left', bbox_to_anchor=(.27, 1.0))
save_mpl(fig, str(OUT / f"e1-06-modeller{SUF}.svg"))

# 3) Sabit gerilim modelinin eşdeğer devreleri
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=1.6)
d += elm.Line().down(.4).at((0, 0)); d += elm.Diode().down().label('$D_1$', loc='bottom'); d += elm.Line().down(.4)
d += elm.Label().at((0, .5)).label(T('diyot', 'diode'), fontsize=11)
d += elm.Label().at((2.2, -1.2)).label('⇒', fontsize=20)
d += elm.Line().down(.4).at((4.4, 0)); d += elm.Switch().down(1.6); d += elm.Line().down(.4)
d += elm.Label().at((4.4, .5)).label(T('kapalı: $V_D < V_{D,on}$', 'off: $V_D < V_{D,on}$'), fontsize=11)
d += elm.Label().at((4.4, -3.0)).label(T('açık devre', 'open circuit'), fontsize=10.5)
d += elm.Line().down(.4).at((8.6, 0)); d += elm.Battery().down(1.6).label('$V_{D,on}$', loc='bottom'); d += elm.Line().down(.4)
d += elm.Label().at((8.6, .5)).label(T('iletimde', 'on'), fontsize=11)
d += elm.Label().at((8.6, -3.0)).label(T('$V_{D,on}$ değerinde pil', 'battery of $V_{D,on}$'), fontsize=10.5)
save_sd(d, str(OUT / f"e1-06-esdeger{SUF}.svg"))

# 4) Bluetooth alıcı blok diyagramı
fig, ax = plt.subplots(figsize=(7.6, 2.6)); ax.axis('off'); ax.set_xlim(0, 12.4); ax.set_ylim(0, 3.2)
def box(x, w, txt, y=1.0, h=1.0, ls='-'):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.02', fc='none', ec='black', lw=1.5, ls=ls))
    ax.text(x + w / 2, y + h / 2, txt, ha='center', va='center', fontsize=10, color='black')
ax.plot([.6, .6], [1.5, 2.3], color='black', lw=1.5); ax.add_patch(plt.Polygon([(.25, 2.9), (.95, 2.9), (.6, 2.3)], fc='none', ec='black', lw=1.5))
ax.plot([.6, 1.2], [1.5, 1.5], color='black', lw=1.5)
ax.add_patch(plt.Polygon([(1.2, 1.0), (1.2, 2.0), (2.2, 1.5)], fc='none', ec='black', lw=1.5)); ax.text(1.65, .65, 'LNA', ha='center', fontsize=10, color='black')
arrow(ax, (2.2, 1.5), (3.0, 1.5)); box(3.0, 1.8, T('(şimdilik\nkara kutu)', '(black box\nfor now)'), ls='--')
ax.add_patch(plt.Circle((3.9, .25), .28, fc='none', ec='black', lw=1.3)); ax.plot(np.linspace(3.75, 4.05, 30), .25 + .1 * np.sin(np.linspace(0, 2 * np.pi, 30)), color='black', lw=1)
ax.plot([3.9, 3.9], [.53, 1.0], color='black', lw=1.3); ax.text(4.3, .2, T('osilatör', 'oscillator'), fontsize=9, color='black', va='center')
arrow(ax, (4.8, 1.5), (5.6, 1.5)); box(5.6, 1.4, 'ADC')
arrow(ax, (7.0, 1.5), (7.8, 1.5)); box(7.8, 2.0, T('sayısal\nişleme', 'digital\nprocessing'))
arrow(ax, (9.8, 1.5), (10.5, 1.5)); ax.text(11.3, 1.5, '1 0 1 1 0', ha='center', va='center', fontsize=10.5, color=COB)
ax.annotate(T('sınırlayıcı\n(büyük sinyalde)', 'limiter\n(for large signals)'), (2.6, 1.5), (2.3, 2.75), fontsize=9, color=ACC, ha='center', arrowprops=dict(arrowstyle='->', color=ACC))
save_mpl(fig, str(OUT / f"e1-06-bt-alici{SUF}.svg"))

# 5) Quiz devresi: VX - R1 - D1, IX ve VD1
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2.0)
d += (S := elm.SourceV().up().label('$V_X$', loc='bottom'))
d += (L := elm.Line().right(1.2)); d += elm.CurrentLabel(top=True, ofst=.25).at(L).label('$I_X$')
d += elm.Resistor().right().label('$R_1$')
d += elm.Diode().down().label('$D_1$', loc='top').label(('+', '$V_{D1}$', '−'), loc='bottom')
d += elm.Line().left().to(S.start)
save_sd(d, str(OUT / f"e1-06-quiz-devre{SUF}.svg"))
VON = .7; R = 1.0
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.4, 2.8))
vx = np.linspace(0, 3, 300)
a1.plot(vx, np.maximum(vx - VON, 0) / R, color=COB, lw=2.3); a1.set_xlim(0, 3); a1.set_ylim(0, 2.5)
a1.axvline(VON, color='black', lw=.8, ls=':'); a1.text(VON, -.12, '$V_{D,on}$', ha='center', va='top', fontsize=10, color='black')
a1.text(1.9, 1.5, T('eğim $1/R_1$', 'slope $1/R_1$'), fontsize=10, color='black'); a1.set_xlabel('$V_X$'); a1.set_ylabel('$I_X$')
a1.set_xticks([]); a1.set_yticks([]); a1.set_title(T('akım', 'current'), fontsize=11)
a2.plot(vx, np.minimum(vx, VON), color=ACC, lw=2.3); a2.set_xlim(0, 3); a2.set_ylim(0, 1.2)
a2.axvline(VON, color='black', lw=.8, ls=':'); a2.axhline(VON, color='black', lw=.8, ls=':')
a2.text(VON, -.06, '$V_{D,on}$', ha='center', va='top', fontsize=10, color='black'); a2.text(.05, VON + .05, '$V_{D,on}$', ha='left', va='bottom', fontsize=10, color='black')
a2.text(.45, .3, T('eğim 1', 'slope 1'), fontsize=10, color='black'); a2.text(1.9, .8, T('sınırlama', 'limiting'), fontsize=10, color='black')
a2.set_xlabel('$V_X$'); a2.set_ylabel('$V_{D1}$'); a2.set_xticks([]); a2.set_yticks([]); a2.set_title(T('diyot gerilimi', 'diode voltage'), fontsize=11)
fig.tight_layout()
save_mpl(fig, str(OUT / f"e1-06-quiz-egriler{SUF}.svg"))

# 6) Sınırlayıcı dalga biçimi (bu notlara ait): sinüs giriş, pozitif tepe VD,on'da kırpılır
t = np.linspace(0, 2, 800); vin = 2 * np.sin(2 * np.pi * t)
fig, ax = plt.subplots(figsize=(6.2, 3.0))
ax.plot(t, vin, color='black', lw=1.3, ls='--', label=T('giriş $V_X$', 'input $V_X$'))
ax.plot(t, np.minimum(vin, VON), color=ACC, lw=2.3, label=T('çıkış $V_{D1}$', 'output $V_{D1}$'))
ax.axhline(VON, color=ACC, lw=.8, ls=':'); ax.text(2.02, VON, num := ('0,7 V' if LANG == 'tr' else '0.7 V'), va='center', fontsize=9.5, color=ACC)
ax.set_xlabel(T('zaman (periyot)', 'time (periods)')); ax.set_ylabel(T('gerilim (V)', 'voltage (V)'))
ax.grid(alpha=.25); ax.legend(frameon=False, fontsize=9.5, loc='lower center', bbox_to_anchor=(.5, 1.0), ncol=2); ax.set_ylim(-2.4, 2.4); ax.set_xlim(0, 2.25)
save_mpl(fig, str(OUT / f"e1-06-sinirlayici{SUF}.svg"))

# 7) Ters kırılma
fig, ax = plt.subplots(figsize=(6.0, 3.4))
V = np.linspace(-6, .8, 800)
I = np.where(V > -5, 1e-16 * (np.exp(V / VT) - 1) * 1e3, -((-5 - V) / .08))
I = np.clip(I, -10, 10)
ax.plot(V, I, color=COB, lw=2.3)
ax.axhline(0, color='black', lw=.8); ax.axvline(0, color='black', lw=.8)
ax.axvline(-5, color='black', lw=.8, ls=':'); ax.text(-5, 1.0, T('kırılma\ngerilimi', 'breakdown\nvoltage'), ha='center', fontsize=9.5, color='black')
ax.text(-2.6, 1.2, T('ters kutuplama:\nküçük sızıntı', 'reverse bias:\nsmall leakage'), ha='center', fontsize=9.5, color='black')
ax.text(-4.6, -7.5, T('ters kırılma:\nbüyük ters akım', 'reverse breakdown:\nlarge reverse current'), ha='left', fontsize=9.5, color=ACC)
ax.text(.75, 7.5, T('ileri\nkutuplama', 'forward\nbias'), ha='center', fontsize=9.5, color='black')
ax.set_xlim(-6.2, 1.5); ax.set_ylim(-10, 10); ax.set_xticks([]); ax.set_yticks([])
ax.set_xlabel('$V_D$'); ax.set_ylabel('$I_D$')
save_mpl(fig, str(OUT / f"e1-06-kirilma{SUF}.svg"))
