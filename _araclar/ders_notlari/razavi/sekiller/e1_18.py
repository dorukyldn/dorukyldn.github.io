"""E1-18 şekilleri: tam küçük sinyal modeli (r_o dahil), r_o'nun I_C-V_CE eğimi, çıkış karakteristikleri ve doyma, pnp yapısı, npn/pnp sembol ve kutuplama, bölgelerin görselleştirilmesi, pnp büyük sinyal modeli."""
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
GRN = '#1f9e5a'; GRY = '#9a9a9a'; IS = 5e-16; VT = .026
def clean(ax):
    for s in ('top', 'right'): ax.spines[s].set_visible(False)

# 1) Tam küçük sinyal modeli
d = schemdraw.Drawing(show=False); d.config(fontsize=13, unit=2.5)
d += elm.Dot(open=True).at((0, 2.4)); d += elm.Label().at((-.4, 2.4)).label('B')
d += elm.Line().at((0, 2.4)).right(1.2)
d += elm.Resistor().down(2.4).label('$r_\\pi$', loc='top')
d += elm.Label().at((1.6, 1.95)).label('+'); d += elm.Label().at((1.55, 1.2)).label('$v_\\pi$', halign='left'); d += elm.Label().at((1.6, .45)).label('−')
d += elm.Line().at((1.2, 0)).right(4.4)
d += elm.SourceControlledI().at((3.2, 3.2)).down(3.2).label('$g_m v_\\pi$', loc='bottom', ofst=.15)
d += elm.Line().at((3.2, 3.2)).right(2.4); d += elm.Resistor().down(3.2).color(ACC).label('$r_o$', loc='bottom', color=ACC)
d += elm.Line().at((3.2, 3.2)).up(.4); d += elm.Dot(open=True); d += elm.Label().at((3.55, 3.6)).label('C')
d += elm.Line().at((3.2, 0)).down(.4); d += elm.Dot(open=True); d += elm.Label().at((3.55, -.4)).label('E')
save_sd(d, str(OUT / f"e1-18-tam-model{SUF}.svg"))

# 2) r_o: I_C-V_CE eğimi
fig, ax = plt.subplots(figsize=(5.6, 2.8)); VA = 5; I0 = 11.53
v = np.linspace(.8, 3, 50); ax.plot(v, I0 * (1 + v / VA), color='black', lw=2.2)
v0, dv = 1.6, .6; i0, i1 = I0 * (1 + v0 / VA), I0 * (1 + (v0 + dv) / VA)
ax.plot([v0, v0 + dv], [i0, i0], color=COB, lw=1.4); ax.plot([v0 + dv] * 2, [i0, i1], color=ACC, lw=1.4)
ax.text(v0 + dv / 2, i0 - .9, 'Δ$V_{CE}$', ha='center', color=COB, fontsize=10.5); ax.text(v0 + dv + .06, (i0 + i1) / 2, 'Δ$I_C$', color=ACC, fontsize=10.5, va='center')
ax.text(.85, 21, T('eğim = Δ$I_C$/Δ$V_{CE}$ = 1/$r_o$', 'slope = Δ$I_C$/Δ$V_{CE}$ = 1/$r_o$'), fontsize=10.5)
ax.set_xlabel('$V_{CE}$ (V)'); ax.set_ylabel('$I_C$ (mA)'); ax.set_xlim(.7, 3.1); ax.set_ylim(12, 23); ax.grid(alpha=.25); clean(ax)
ax.set_title(T('$V_{BE}$ = 800 mV, $V_A$ = 5 V', '$V_{BE}$ = 800 mV, $V_A$ = 5 V'), fontsize=10.5)
save_mpl(fig, str(OUT / f"e1-18-ro-egim{SUF}.svg"))

# 3) Çıkış karakteristikleri ve doyma (niteliksel, Ebers-Moll benzeri basit ifade)
fig, ax = plt.subplots(figsize=(6.6, 3.2)); VA = 20; k = 5
v = np.linspace(0, 2.5, 600)
for vb, c in ((.76, GRY), (.78, COB), (.80, ACC)):
    i = IS * np.exp(vb / VT) * (1 + v / VA) - k * IS * np.exp((vb - v) / VT); i = np.clip(i, 0, None) * 1e3
    ax.plot(v, i, color=c, lw=2); ax.text(2.53, i[-1], f'{vb * 1e3:.0f} mV', color=c, fontsize=9.5, va='center')
ax.axvspan(0, .3, color=ACC, alpha=.12); ax.axvspan(.3, .8, color=COB, alpha=.08)
ax.text(.15, 8.6, T('derin\ndoyma', 'deep\nsat.'), ha='center', fontsize=9.5, color=ACC)
ax.text(.55, 8.6, T('yumuşak\ndoyma', 'soft\nsaturation'), ha='center', fontsize=9.5, color=COB)
ax.text(1.6, 8.6, T('ileri aktif', 'forward active'), ha='center', fontsize=9.5)
ax.axvline(.8, color='black', lw=.8, ls='--'); ax.text(.82, 1.0, '$V_{CE} = V_{BE}$\n(800 mV)', fontsize=9)
ax.set_xlabel('$V_{CE}$ (V)'); ax.set_ylabel('$I_C$ (mA)'); ax.set_xlim(0, 2.8); ax.set_ylim(0, 15); clean(ax)
save_mpl(fig, str(OUT / f"e1-18-cikis{SUF}.svg"))

# 4) pnp yapısı ve taşıyıcı akışı
fig, ax = plt.subplots(figsize=(6.8, 2.6))
blocks = ((0, 2.0, 'p', T('kolektör', 'collector'), '#ffe2d9'), (2.0, 2.8, 'n', T('baz', 'base'), '#dbe4ff'), (2.8, 4.6, 'p$^+$', T('emetör', 'emitter'), '#ffc8b8'))
for x0, x1, t, n, c in blocks:
    ax.add_patch(plt.Rectangle((x0, 0), x1 - x0, 1, facecolor=c, edgecolor='black', lw=1.2))
    ax.text((x0 + x1) / 2, .5, t, ha='center', va='center', fontsize=14, color='#111111'); ax.text((x0 + x1) / 2, -.22, n, ha='center', fontsize=10)
ax.annotate('', (.3, .78), (4.2, .78), arrowprops=dict(arrowstyle='->', color=ACC, lw=2.2)); ax.text(3.6, .86, T('çok sayıda delik', 'many holes'), color='#111111', fontsize=10, ha='center')
ax.annotate('', (3.5, .25), (2.4, .25), arrowprops=dict(arrowstyle='->', color=COB, lw=1.6)); ax.text(3.35, .1, T('az elektron', 'few electrons'), color='#111111', fontsize=9.5, ha='center')
ax.annotate('', (-0.35, .5), (0, .5), arrowprops=dict(arrowstyle='->', color='black', lw=1.4)); ax.text(-.4, .6, '$I_C$', ha='right', fontsize=11)
ax.annotate('', (2.4, 1.55), (2.4, 1.0), arrowprops=dict(arrowstyle='->', color='black', lw=1.4)); ax.text(2.48, 1.35, '$I_B$', fontsize=11)
ax.annotate('', (4.6, .5), (4.95, .5), arrowprops=dict(arrowstyle='->', color='black', lw=1.4)); ax.text(5.0, .6, '$I_E$', fontsize=11)
ax.set_xlim(-1, 5.4); ax.set_ylim(-.4, 1.7); ax.axis('off')
save_mpl(fig, str(OUT / f"e1-18-pnp-yapi{SUF}.svg"))

# 5) npn ve pnp: sembol, kutuplama, akım yönleri (pnp emetör üstte)
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
Q = d.add(elm.BjtNpn(circle=False).theta(0).at((2.2, 2.4)).anchor('base'))
lc = d.add(elm.Line().at(Q.collector).up(.8)); d.add(elm.Line().right(1.8)); d.add(elm.Battery().down().reverse().toy(0).label('$V_{CE}$', loc='bottom'))
d.add(elm.Line().at(Q.base).left(1.2)); d.add(elm.Battery().down().reverse().toy(0).label('$V_{BE}$', loc='top'))
d.add(elm.Line().at(Q.emitter).toy(0)); d.add(elm.Line().at((1.0, 0)).right(3.0 + Q.emitter[0] - 2.2 - .0))
d.add(elm.CurrentLabel(top=False, reverse=True, ofst=.25, length=.6).at(lc).label('$I_C$'))
d.add(elm.Label().at((2.6, -.9)).label('npn', fontsize=13))
x = 8.0
P = d.add(elm.BjtPnp(circle=False).theta(0).at((x + 2.2, 2.0)).anchor('base'))
d.add(elm.Label().at((P.emitter[0] - .45, P.emitter[1] + .2)).label('E', fontsize=11)); d.add(elm.Label().at((P.collector[0] + .35, P.collector[1])).label('C', fontsize=11))
top = P.emitter[1] + .9
le = d.add(elm.Line().at(P.emitter).toy(top)); d.add(elm.Line().right(1.8)); d.add(elm.Battery().down().reverse().toy(0).label('$V_{EC}$', loc='bottom'))
lc2 = d.add(elm.Line().at(P.collector).toy(0)); d.add(elm.Line().at((P.collector[0], 0)).right(1.8))
lb = d.add(elm.Line().at(P.base).left(1.2)); d.add(elm.Battery().up().toy(top).label('$V_{EB}$', loc='bottom'))
d.add(elm.Line().right(P.emitter[0] - (x + 1.0)))
d.add(elm.Line().at((x + 1.0, P.base[1])).down(.0001))
d.add(elm.CurrentLabel(top=False, reverse=True, ofst=.25, length=.6).at(le).label('$I_E$'))
d.add(elm.CurrentLabel(top=False, reverse=False, ofst=.25, length=.6).at(lc2).label('$I_C$'))
d.add(elm.CurrentLabel(top=True, reverse=False, ofst=.25, length=.5).at(lb).label('$I_B$'))
d.add(elm.Label().at((x + 2.6, -.9)).label(T('pnp (emetör üstte)', 'pnp (emitter on top)'), fontsize=13))
save_sd(d, str(OUT / f"e1-18-npn-pnp{SUF}.svg"))

# 6) Bölgelerin görselleştirilmesi: B ve C potansiyelleri
fig, axs = plt.subplots(1, 2, figsize=(7.4, 3.0), sharey=True)
for ax, tip in zip(axs, ('npn', 'pnp')):
    cases = ((T('aktif', 'active'), 1), (T('sınır', 'edge'), 0), (T('doyma', 'saturation'), -1))
    for k, (ad, s_) in enumerate(cases):
        x = k * 1.2
        if tip == 'npn':
            yb = 0; yc = .6 * s_
        else:
            yb = 0; yc = -.6 * s_
        ax.plot([x - .3, x + .3], [yb, yb], color=COB, lw=3); ax.text(x - .35, yb, 'B', color=COB, ha='right', va='center', fontsize=11)
        ax.plot([x - .3, x + .3], [yc, yc], color=ACC, lw=3, ls=(0, (4, 2)) if s_ == 0 else '-'); ax.text(x + .35, yc, 'C', color=ACC, ha='left', va='center', fontsize=11)
        ax.text(x, -1.25, ad, ha='center', fontsize=10.5)
    ax.axhline(-1.0, color=GRY, lw=.6); ax.set_title(tip + T(' (B–E her durumda ileri kutuplu)', ' (B–E forward biased in all cases)'), fontsize=9.5)
    ax.set_xlim(-.8, 3.2); ax.set_ylim(-1.45, 1.0); ax.axis('off')
    ax.annotate('', (-.75, .9), (-.75, -.9), arrowprops=dict(arrowstyle='->', color=GRY)); ax.text(-.72, .92, T('potansiyel', 'potential'), color=GRY, fontsize=9)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-18-bolgeler{SUF}.svg"))

# 7) pnp büyük sinyal modeli (emetör üstte)
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2.5)
d += elm.Dot(open=True).at((2.0, 3.4)); d += elm.Label().at((2.35, 3.6)).label('E')
d += elm.Line().at((2.0, 3.4)).down(.3)
d += elm.SourceI().down(2.8).label('$I_S\\,e^{V_{EB}/V_T}\\left(1+\\dfrac{V_{EC}}{V_A}\\right)$', loc='bottom', ofst=.15)
d += elm.Line().down(.3); d += elm.Dot(open=True); d += elm.Label().at((2.35, -.2)).label('C')
d += elm.Line().at((2.0, 3.1)).left(1.4)
d += elm.Diode().down(1.4).color(COB).label('$I_S/\\beta$', loc='top', color=COB)
d += elm.Line().left(.8); d += elm.Dot(open=True); d += elm.Label().at((-.55, 1.7)).label('B')
save_sd(d, str(OUT / f"e1-18-pnp-model{SUF}.svg"))
