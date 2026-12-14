"""E1-07 şekilleri: şarj adaptörü blok diyagramı, ideal diyotlu örnek devreler ve karakteristikleri."""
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
def plane(ax, xl, yl, title=None):
    ax.axhline(0, color='black', lw=.9); ax.axvline(0, color='black', lw=.9)
    ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values(): s.set_visible(False)
    ax.text(1.0, .47, xl, transform=ax.transAxes, ha='right', va='top', fontsize=11, color='black')
    ax.text(.53, 1.0, yl, transform=ax.transAxes, ha='left', va='top', fontsize=11, color='black')
    if title: ax.set_title(title, fontsize=10.5, color='black')
    ax.set_xlim(-2, 2); ax.set_ylim(-2, 2)
v = np.linspace(-2, 2, 3); vn = np.array([-2, 0]); vp = np.array([0, 2])

# 1) Şarj adaptörü: trafo -> doğrultucu -> alçak geçiren süzgeç -> DC
fig = plt.figure(figsize=(6.6, 3.2))
ax = fig.add_axes([0, 0, 1, 1]); ax.axis('off'); ax.set_xlim(0, 13); ax.set_ylim(0, 5.6)
def box(x, w, txt, y=2.6, h=1.2):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.03', fc='none', ec='black', lw=1.5))
    ax.text(x + w / 2, y + h / 2, txt, ha='center', va='center', fontsize=11.5, color='black')
box(1.0, 2.6, T('transformatör', 'transformer')); box(4.5, 2.6, T('doğrultucu\n(diyot)', 'rectifier\n(diode)')); box(8.0, 2.6, T('alçak geçiren\nsüzgeç', 'low-pass\nfilter'))
for a, b in ((.3, 1.0), (3.6, 4.5), (7.1, 8.0), (10.6, 11.6)): arrow(ax, (a, 3.2), (b, 3.2))
ax.text(.4, 4.3, T('şebeke\n110 V / 60 Hz', 'mains\n110 V / 60 Hz'), fontsize=10.5, ha='center', color='black')
ax.text(12.4, 3.2, 'DC', fontsize=11, ha='center', va='center', color=COB, weight='bold')
t = np.linspace(0, 3, 300); s = np.sin(2 * np.pi * t)
def wave(x0, y, amp, data, c):
    ax.plot(x0 + t * .55, y + amp * data, color=c, lw=1.5); ax.plot([x0, x0 + 1.65], [y, y], color='black', lw=.5)
wave(.0, 1.2, .9, s, 'black'); ax.text(.85, .05, T('±155 V tepe', '±155 V peak'), fontsize=10, ha='center', color='black')
wave(3.35, 1.2, .45, s, ACC); ax.text(4.2, .05, T('küçük AC', 'small AC'), fontsize=10, ha='center', color='black')
wave(6.85, 1.2, .45, np.maximum(s, 0), ACC); ax.text(7.7, .05, T('yalnız pozitif\nyarım periyotlar', 'positive half-\ncycles only'), fontsize=10, ha='center', color='black')
rip = .3 + .04 * np.abs(np.sin(2 * np.pi * t * 1))
ax.plot(10.35 + t * .55, 1.2 + rip, color=COB, lw=1.8); ax.plot([10.35, 12.0], [1.2, 1.2], color='black', lw=.5)
ax.text(11.2, .05, T('≈ sabit\n(küçük dalgalanma)', '≈ constant\n(small ripple)'), fontsize=10, ha='center', color='black')
save_mpl(fig, str(OUT / f"e1-07-sarj{SUF}.svg"))

# 2) Örnek 1 devreleri: (a) VX-R1-D1, (b) D1'e paralel R2
def loop(d, x0, par=None, flip=False, extra=None):
    d += (S := elm.SourceV().up().at((x0, 0)).label('$V_X$', loc='bottom'))
    d += (L := elm.Line().right(1.0)); d += elm.CurrentLabel(top=True, ofst=.2).at(L).label('$I_X$')
    d += elm.Resistor().right(2.0).label('$R_1$')
    top = (x0 + 3.0, S.end[1])
    if extra:  # seri D1 + R2
        d += elm.Diode().down(S.end[1] / 2).label('$D_1$', loc='top')
        d += elm.Resistor().down(S.end[1] / 2).label('$R_2$', loc='top')
    else:
        dd = elm.Diode().down(S.end[1]).label('$D_1$', loc='top')
        if flip: dd = dd.reverse()
        d += dd
    d += elm.Line().left().to(S.start)
    if par:
        d += elm.Line().right(1.5).at(top); d += elm.Resistor().down(S.end[1]).label('$R_2$', loc='bottom'); d += elm.Line().left(1.5)
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=3.0)
loop(d, 0); loop(d, 7.0, par=True)
d += elm.Label().at((1.5, -.7)).label('(a)', fontsize=13); d += elm.Label().at((8.8, -.7)).label('(b)', fontsize=13)
save_sd(d, str(OUT / f"e1-07-ornek1-devre{SUF}.svg"))
fig, ax = plt.subplots(figsize=(4.8, 3.2)); plane(ax, '$V_X$', '$I_X$')
ax.plot(vn, 0 * vn, color=COB, lw=2.6, label='(a)'); ax.plot(vp, vp, color=COB, lw=2.6)
ax.plot(vn, vn * .35, color=ACC, lw=2, ls='--', label='(b)'); ax.plot(vp, vp, color=ACC, lw=2, ls='--')
ax.text(1.0, .55, '$1/R_1$', fontsize=10.5, color='black'); ax.text(-1.85, -.95, '$1/(R_1+R_2)$', fontsize=10.5, color=ACC)
ax.legend(frameon=False, fontsize=10, loc='upper left')
save_mpl(fig, str(OUT / f"e1-07-ornek1-egri{SUF}.svg"))

# 3) Ders içi soru: diyot ters çevrilmiş; IX ve Vout
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=3.0)
loop(d, 0, flip=True)
d += elm.Label().at((3.9, 1.5)).label('$V_{out}$', fontsize=12); d += elm.Label().at((3.75, 2.4)).label('+', fontsize=12); d += elm.Label().at((3.75, .6)).label('−', fontsize=12)
save_sd(d, str(OUT / f"e1-07-quiz-devre{SUF}.svg"))
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.6, 2.8))
plane(a1, '$V_X$', '$I_X$'); a1.plot(vn, vn, color=COB, lw=2.5); a1.plot(vp, 0 * vp, color=COB, lw=2.5); a1.text(-1.6, -.6, '$1/R_1$', fontsize=10.5, color='black')
plane(a2, '$V_X$', '$V_{out}$'); a2.plot(vn, 0 * vn, color=ACC, lw=2.5); a2.plot(vp, vp, color=ACC, lw=2.5); a2.text(1.0, .5, T('eğim 1', 'slope 1'), fontsize=10.5, color='black')
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-07-quiz-egri{SUF}.svg"))

# 4) Örnek 3: VX - R1 - D1 - R2 seri; IX, VR2, VD1, VR1
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=3.0)
loop(d, 0, extra=True)
save_sd(d, str(OUT / f"e1-07-ornek3-devre{SUF}.svg"))
fig, axs = plt.subplots(2, 2, figsize=(6.2, 4.6)); axs = axs.ravel()
plane(axs[0], '$V_X$', '$I_X$'); axs[0].plot(vn, 0 * vn, color=COB, lw=2.4); axs[0].plot(vp, .4 * vp, color=COB, lw=2.4); axs[0].text(.4, 1.25, '$1/(R_1+R_2)$', fontsize=10.5, color='black')
plane(axs[1], '$V_X$', '$V_{R2}$'); axs[1].plot(vn, 0 * vn, color=ACC, lw=2.4); axs[1].plot(vp, .55 * vp, color=ACC, lw=2.4); axs[1].text(.3, 1.45, '$R_2/(R_1+R_2)$', fontsize=10.5, color='black')
plane(axs[2], '$V_X$', '$V_{D1}$'); axs[2].plot(vn, vn, color='#1f9e5a', lw=2.4); axs[2].plot(vp, 0 * vp, color='#1f9e5a', lw=2.4); axs[2].text(-1.0, -1.5, T('eğim 1', 'slope 1'), fontsize=10.5, color='black')
plane(axs[3], '$V_X$', '$V_{R1}$'); axs[3].plot(vn, 0 * vn, color='#8a5cf6', lw=2.4); axs[3].plot(vp, .45 * vp, color='#8a5cf6', lw=2.4); axs[3].text(.3, 1.3, '$R_1/(R_1+R_2)$', fontsize=10.5, color='black')
fig.tight_layout(h_pad=1.5); save_mpl(fig, str(OUT / f"e1-07-ornek3-egri{SUF}.svg"))

# 5) Karakteristik türleri: I-V ve giriş-çıkış
fig, ax = plt.subplots(figsize=(7.4, 2.4)); ax.axis('off'); ax.set_xlim(0, 12); ax.set_ylim(0, 3.6)
ax.add_patch(FancyBboxPatch((1.6, 1.0), 2.0, 1.6, boxstyle='round,pad=0.03', fc='none', ec='black', lw=1.5)); ax.text(2.6, 1.8, '?', fontsize=16, ha='center', va='center', color='black')
ax.add_patch(plt.Circle((.6, 1.8), .35, fc='none', ec='black', lw=1.4)); ax.text(.6, 1.8, '$V_X$', fontsize=9, ha='center', va='center', color='black')
ax.plot([.6, .6, 1.6], [2.15, 2.4, 2.4], color='black', lw=1.4); ax.plot([.6, .6, 1.6], [1.45, 1.2, 1.2], color='black', lw=1.4)
arrow(ax, (.95, 2.4), (1.45, 2.4), ms=10); ax.text(1.2, 2.55, '$I_X$', fontsize=10, ha='center', color='black')
ax.text(2.6, .35, T('I-V karakteristiği: $I_X$ ↔ $V_X$', 'I-V characteristic: $I_X$ vs. $V_X$'), fontsize=10.5, ha='center', color='black')
ax.add_patch(FancyBboxPatch((7.6, 1.0), 2.4, 1.6, boxstyle='round,pad=0.03', fc='none', ec='black', lw=1.5)); ax.text(8.8, 1.8, '?', fontsize=16, ha='center', va='center', color='black')
arrow(ax, (6.4, 1.8), (7.6, 1.8)); ax.text(6.3, 1.8, '$V_{in}$', fontsize=11, ha='right', va='center', color='black')
arrow(ax, (10.0, 1.8), (11.2, 1.8)); ax.text(11.3, 1.8, '$V_{out}$', fontsize=11, ha='left', va='center', color='black')
ax.text(8.8, .35, T('giriş-çıkış karakteristiği: $V_{out}$ ↔ $V_{in}$', 'input-output characteristic: $V_{out}$ vs. $V_{in}$'), fontsize=10.5, ha='center', color='black')
save_mpl(fig, str(OUT / f"e1-07-karakteristik{SUF}.svg"))
