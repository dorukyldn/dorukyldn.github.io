"""E1-14 şekilleri: I_S'yi belirleyen boyutlar, ölçüm düzeni, I_C-V_BE ve I_C-V_CE eğrileri, akım kaynağı eşdeğeri, baz akımının kaynakları, uç akımları."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
import schemdraw, schemdraw.elements as elm
from matplotlib.patches import Rectangle, Polygon, FancyArrowPatch
schemdraw.use('matplotlib')
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/razavi/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GRN = '#1f9e5a'; IS = 1e-16; VT = .026
def clean(ax):
    for s in ('top', 'right'): ax.spines[s].set_visible(False)
def arr(ax, x0, y0, x1, y1, c, lw=1.6):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle='-|>', mutation_scale=12, color=c, lw=lw))

# 1) Boyutlar: emetör alanı ve baz genişliği (yalancı 3B)
fig, ax = plt.subplots(figsize=(5.6, 2.8)); ax.set_xlim(-.5, 11); ax.set_ylim(-1.2, 4.4); ax.axis('off'); ax.set_aspect('equal')
dx, dy = 1.2, .9
def block(x0, x1, c, a, lbl):
    ax.add_patch(Rectangle((x0, 0), x1 - x0, 2.6, fc=c, alpha=a, ec='none')); ax.add_patch(Rectangle((x0, 0), x1 - x0, 2.6, fc='none', ec='black', lw=1.1))
    ax.add_patch(Polygon([(x0, 2.6), (x0 + dx, 2.6 + dy), (x1 + dx, 2.6 + dy), (x1, 2.6)], closed=True, fc=c, alpha=a * .7, ec='black', lw=1.1))
    ax.text((x0 + x1) / 2, 1.3, lbl, ha='center', va='center', fontsize=12, color='black')
block(0, 3.2, COB, .28, '$n^+$'); block(3.2, 4.0, ACC, .16, '$p$'); block(4.0, 7.6, COB, .12, '$n$')
ax.add_patch(Polygon([(7.6, 0), (7.6 + dx, dy), (7.6 + dx, 2.6 + dy), (7.6, 2.6)], closed=True, fc=COB, alpha=.08, ec='black', lw=1.1))
ax.add_patch(Polygon([(3.2, 0), (3.2, 2.6), (3.2 + dx, 2.6 + dy), (3.2 + dx, dy)], closed=True, fc=GRN, alpha=.22, ec=GRN, lw=1.4, ls='--'))
ax.text(9.1, 2.9, '$A_E$', fontsize=13, color=GRN); arr(ax, 9.0, 2.95, 4.1, 2.2, GRN, 1.1)
ax.annotate('', (3.2, -.45), (4.0, -.45), arrowprops=dict(arrowstyle='<->', color='black', lw=1)); ax.text(3.6, -1.0, '$W_B$', ha='center', fontsize=12, color='black')
ax.text(1.6, -.6, 'E', ha='center', fontsize=11, color='black'); ax.text(5.8, -.6, 'C', ha='center', fontsize=11, color='black')
save_mpl(fig, str(OUT / f"e1-14-boyutlar{SUF}.svg"))

# 2) Ölçüm düzeni
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
d += (Q := elm.BjtNpn(circle=False).at((3, 2)).anchor('base'))
d += elm.SourceV().at((1.8, 0)).up(Q.base[1]).label('$V_{BE}$')
d += elm.Line().right(Q.base[0] - 1.8)
d += elm.Line().at(Q.emitter).down(Q.emitter[1]); d += elm.Line().left(Q.emitter[0] - 1.8)
d += elm.Line().at(Q.collector).up(1.0)
d += elm.Line().right(2.2); d += elm.SourceV().down().reverse().toy(0).label('$V_{CE}$')
d += elm.Line().left(2.2 + Q.collector[0] - Q.emitter[0])
save_sd(d, str(OUT / f"e1-14-olcum{SUF}.svg"))

# 3) I_C - V_BE (V_CE sabit) ve I_C - V_CE (V_BE sabit)
fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.4, 3.0))
v = np.linspace(.65, .82, 300); a1.plot(v, IS * np.exp(v / VT) * 1e3, color=ACC, lw=2.4)
a1.set_xlabel('$V_{BE}$ (V)'); a1.set_ylabel('$I_C$ (mA)'); a1.set_ylim(0, 3); a1.grid(alpha=.25); clean(a1)
a1.text(.655, 2.6, T('$V_{CE}$ sabit', '$V_{CE}$ constant'), fontsize=10.5, color='black')
vce = np.linspace(0, 3, 300)
for vbe, c in ((.76, COB), (.78, GRN), (.80, ACC)):
    ic = IS * np.exp(vbe / VT) * 1e3; vce0 = vbe
    a2.plot(vce[vce >= vce0], np.full((vce >= vce0).sum(), ic), color=c, lw=2.4)
    a2.text(3.05, ic, f'$V_{{BE}}$ = {int(vbe * 1000)} mV', va='center', fontsize=10, color=c)
a2.axvspan(0, .8, color='black', alpha=.06); a2.text(.4, 2.75, T('aktif\ndeğil', 'not\nactive'), ha='center', va='top', fontsize=9, color='black')
a2.set_xlabel('$V_{CE}$ (V)'); a2.set_ylabel('$I_C$ (mA)'); a2.set_ylim(0, 3); a2.set_xlim(0, 3); a2.grid(alpha=.25); clean(a2)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-14-egriler{SUF}.svg"))

# 4) Akım kaynağı eşdeğeri
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
d += (Q := elm.BjtNpn(circle=False).at((2.4, 2)).anchor('base'))
d += elm.Line().at(Q.base).left(1.0); d += (b := elm.Battery().down().reverse().length(Q.base[1]).label('$V_{BE}$', loc='bottom'))
d += elm.Line().at(Q.emitter).down(Q.emitter[1]); d += elm.Line().left(Q.emitter[0] - b.end[0])
d += elm.Line().at(Q.collector).up(.6); d += (top := elm.Line().right(1.8)); d += elm.Line().at((Q.emitter[0], 0)).right(1.8)
xt = top.end[0]
d += elm.Dot(open=True).at((xt, top.end[1])); d += elm.Dot(open=True).at((xt, 0))
d += elm.Line().at((.6, -.5)).right(xt - .3).linestyle('--').color(COB); d += elm.Line().up(top.end[1] + 1.0).linestyle('--').color(COB)
d += elm.Line().left(xt - .3).linestyle('--').color(COB); d += elm.Line().down(top.end[1] + 1.0).linestyle('--').color(COB)
d += elm.Label().at((xt + 1.2, top.end[1] / 2)).label('≡', fontsize=24, color=ACC)
X2 = xt + 2.6
d += elm.SourceI().at((X2, top.end[1])).down(top.end[1]).label('$I_C = I_S e^{V_{BE}/V_T}$', loc='bottom')
d += elm.Dot(open=True).at((X2, top.end[1])); d += elm.Dot(open=True).at((X2, 0))
save_sd(d, str(OUT / f"e1-14-akim-kaynagi{SUF}.svg"))

# 5) Baz akımının kaynakları
fig, ax = plt.subplots(figsize=(5.6, 2.7)); ax.set_xlim(-.3, 12.0); ax.set_ylim(-1.0, 4.1); ax.axis('off'); ax.set_aspect('equal')
for x0, x1, c, a, l in ((0, 4, COB, .28, '$n^+$ (E)'), (4, 6.2, ACC, .14, '$p$ (B)'), (6.2, 11.6, COB, .12, '$n$ (C)')):
    ax.add_patch(Rectangle((x0, 0), x1 - x0, 2.4, fc=c, alpha=a, ec='none')); ax.add_patch(Rectangle((x0, 0), x1 - x0, 2.4, fc='none', ec='black', lw=1.2))
    ax.text((x0 + x1) / 2 - (.9 if x0 == 4 else 0), 2.75, l, ha='center', fontsize=11.5, color='black')
for y in (.35, .7, 1.05): arr(ax, 2.0, y, 9.8, y, COB, 1.3)
arr(ax, 5.6, 1.6, 2.0, 1.6, ACC, 1.4)
ax.plot(5.0, 1.95, 'o', ms=6, mfc='none', mec=ACC, mew=1.5); ax.plot(5.0, 1.95, '.', ms=5, color=COB)
ax.text(1.7, 1.6, '①', ha='right', va='center', fontsize=12, color=ACC); ax.text(5.35, 1.95, '②', va='center', fontsize=12, color=ACC)
arr(ax, 5.6, 3.9, 5.6, 2.45, ACC, 1.4); ax.text(5.85, 3.55, '$I_B$', fontsize=12, color=ACC)
ax.text(5.8, -.6, T('$I_B$ ∝ elektron akımı ∝ $I_C$', '$I_B$ ∝ electron current ∝ $I_C$'), ha='center', fontsize=10.5, color='black')
save_mpl(fig, str(OUT / f"e1-14-baz-akimi{SUF}.svg"))

# 6) Uç akımları
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
d += (Q := elm.BjtNpn(circle=False))
d += (L := elm.Line().at(Q.collector).up(1.2)); d += elm.CurrentLabel(top=False, reverse=True, ofst=.3, length=.9).at(L).label('$I_C = \\beta I_B$')
d += (L := elm.Line().at(Q.base).left(1.4)); d += elm.CurrentLabel(top=False, reverse=True, ofst=.3, length=.9).at(L).label('$I_B$')
d += (L := elm.Line().at(Q.emitter).down(1.2)); d += elm.CurrentLabel(top=True, ofst=.3, length=.9).at(L).label('$I_E = I_C + I_B$')
save_sd(d, str(OUT / f"e1-14-uc-akimlari{SUF}.svg"))
