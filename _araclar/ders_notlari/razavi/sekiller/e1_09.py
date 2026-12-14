"""E1-09 şekilleri: iki dirençli örnek, kondansatör sezgisi, yarım dalga doğrultucu (devre, karakteristikler, zaman yanıtı)."""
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
def plane(ax, xl, yl):
    ax.axhline(0, color='black', lw=.9); ax.axvline(0, color='black', lw=.9)
    ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values(): s.set_visible(False)
    ax.text(1.0, -.02, xl, transform=ax.transAxes, ha='right', va='top', fontsize=11, color='black')
    ax.text(.0, 1.0, yl, transform=ax.transAxes, ha='left', va='top', fontsize=11, color='black')

# 1) Örnek devre: VX - D1 - N; N'den R2 toprağa, R1 + VB toprağa
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2.2)
d += (S := elm.SourceV().up().label('$V_X$', loc='bottom'))
d += (L := elm.Line().right(.9)); d += elm.CurrentLabel(top=True, ofst=.2).at(L).label('$I_X$')
d += elm.Diode().right().label('$D_1$')
d += (N := elm.Dot()); d += elm.Label().at((N.center[0], N.center[1] + .45)).label('N', fontsize=12)
d += elm.Resistor().down().label('$R_2$', loc='bottom')
d += elm.Line().left().to(S.start)
d += elm.Line().right(2.0).at(N.center)
d += elm.Resistor().down(1.1).label('$R_1$', loc='bottom'); d += elm.Battery().down(1.1).reverse().label('$V_B$', loc='bottom')
d += elm.Line().left(2.0)
save_sd(d, str(OUT / f"e1-09-ornek-devre{SUF}.svg"))

# 2) Örnek eğrileri: IX ve VN (VX referans doğrusuyla)
VB0 = .6; VON = .7; VX1 = VON + VB0
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.8, 2.8))
plane(a1, '$V_X$', '$I_X$'); a1.plot([-1.5, VX1], [0, 0], color=COB, lw=2.4); a1.plot([VX1, 3.2], [0, 2.4], color=COB, lw=2.4)
a1.axvline(VX1, color='black', lw=.7, ls=':'); a1.text(VX1, -.1, '$V_{X1}$', ha='center', va='top', fontsize=10, color='black')
a1.text(2.4, .7, '$1/(R_1 \\parallel R_2)$', fontsize=10.5, color='black'); a1.set_xlim(-1.5, 3.3); a1.set_ylim(-.5, 2.6)
plane(a2, '$V_X$', '$V_N$')
x = np.linspace(-1.5, 3.2, 3); a2.plot(x, x, color='black', lw=1, ls='--'); a2.text(-1.45, -1.15, '$V_X$', fontsize=10, color='black')
a2.plot([-1.5, VX1], [VB0, VB0], color=ACC, lw=2.4); a2.plot([VX1, 3.2], [VB0, 3.2 - VON], color=ACC, lw=2.4)
a2.annotate('', (2.6, 2.6 - VON), (2.6, 2.6), arrowprops=dict(arrowstyle='<->', color='black', lw=1))
a2.text(2.7, 2.2, '$V_{D,on}$', fontsize=10, color='black')
a2.text(-1.45, VB0 + .15, '$V_B R_2/(R_1+R_2)$', fontsize=10, color='black')
a2.axvline(VX1, color='black', lw=.7, ls=':'); a2.text(VX1, -.1, '$V_{X1}$', ha='center', va='top', fontsize=10, color='black')
a2.set_xlim(-1.5, 3.3); a2.set_ylim(-1.5, 3.2)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-09-ornek-egri{SUF}.svg"))

# 3) Kondansatör sezgisi
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.0, 2.3))
t = np.linspace(0, 1, 100)
for a, y, tit in ((a1, .2 + .8 * (1 - np.exp(-2.5 * t)), T('akım içeri → $V$ artar', 'current in → $V$ rises')), (a2, 1 - .8 * (1 - np.exp(-2.5 * t)), T('akım dışarı → $V$ azalır', 'current out → $V$ falls'))):
    a.plot(t, y, color=COB, lw=2.4); a.set_xticks([]); a.set_yticks([]); a.set_ylim(0, 1.1)
    for s in ('top', 'right'): a.spines[s].set_visible(False)
    a.set_xlabel(T('zaman', 'time')); a.set_ylabel('$V$'); a.set_title(tit, fontsize=10.5)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-09-kondansator{SUF}.svg"))

# 4) Yarım dalga doğrultucu devresi
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2.2)
d += (S := elm.SourceSin().up().label('$V_{in}$', loc='bottom'))
d += (L := elm.Line().right(.9)); d += elm.CurrentLabel(top=True, ofst=.2).at(L).label('$I_{in}$')
d += elm.Diode().right().label('$D_1$')
d += (o := elm.Dot())
d += elm.Resistor().down().label('$R_1$', loc='bottom')
d += elm.Line().left().to(S.start)
d += elm.Line().right(1.2).at(o.center); d += elm.Dot(open=True)
d += elm.Line().right(1.2).at((o.center[0], S.start[1])); d += elm.Dot(open=True)
xo = o.center[0] + 1.2; yt = o.center[1]; yb = S.start[1]
d += elm.Label().at((xo, yt - .5)).label('+', fontsize=14)
d += elm.Label().at((xo, yb + .5)).label('−', fontsize=14)
d += elm.Label().at((xo + .1, (yt + yb) / 2)).label('$V_{out}$', fontsize=13)
save_sd(d, str(OUT / f"e1-09-yarim-dalga-devre{SUF}.svg"))

# 5) I-V ve giriş-çıkış karakteristikleri
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.4, 2.7))
plane(a1, '$V_{in}$', '$I_{in}$'); a1.plot([-2, VON], [0, 0], color=COB, lw=2.4); a1.plot([VON, 3], [0, 1.15], color=COB, lw=2.4)
a1.text(VON, -.08, '$V_{D,on}$', ha='center', va='top', fontsize=10, color='black'); a1.text(2.0, .3, '$1/R_1$', fontsize=10.5, color='black'); a1.set_xlim(-2, 3.1); a1.set_ylim(-.4, 1.3)
plane(a2, '$V_{in}$', '$V_{out}$'); a2.plot([-2, VON], [0, 0], color=ACC, lw=2.4); a2.plot([VON, 3], [0, 3 - VON], color=ACC, lw=2.4)
a2.text(VON, -.08, '$V_{D,on}$', ha='center', va='top', fontsize=10, color='black'); a2.text(1.9, .8, T('eğim 1', 'slope 1'), fontsize=10.5, color='black'); a2.set_xlim(-2, 3.1); a2.set_ylim(-.8, 2.5)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-09-yarim-dalga-kar{SUF}.svg"))

# 6) Zaman yanıtı
V0 = 2.5; t = np.linspace(0, 2.2, 1200); vin = V0 * np.sin(2 * np.pi * t); vout = np.maximum(vin - VON, 0)
fig, ax = plt.subplots(figsize=(6.4, 3.0))
ax.plot(t, vin, color='black', lw=1.3, ls='--', label='$V_{in} = V_0 \\sin\\omega t$')
ax.plot(t, vout, color=ACC, lw=2.4, label='$V_{out}$')
ax.axhline(VON, color='black', lw=.7, ls=':'); ax.text(2.21, VON, '$V_{D,on}$', fontsize=10, va='center', color='black')
ax.annotate('', (1.25, V0 - VON), (1.25, V0), arrowprops=dict(arrowstyle='<->', color='black', lw=1)); ax.text(1.33, V0 - .45, '$V_{D,on}$', fontsize=10, color='black')
ax.axhline(0, color='black', lw=.8); ax.set_yticks([]); ax.set_xticks([])
ax.set_xlabel(T('zaman', 'time')); ax.set_ylim(-2.8, 2.9); ax.set_xlim(0, 2.5)
for s in ('top', 'right'): ax.spines[s].set_visible(False)
ax.legend(frameon=False, fontsize=10, loc='lower center', bbox_to_anchor=(.5, 1.0), ncol=2)
save_mpl(fig, str(OUT / f"e1-09-yarim-dalga-zaman{SUF}.svg"))
