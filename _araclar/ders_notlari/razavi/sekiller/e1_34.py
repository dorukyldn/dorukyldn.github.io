"""E1-34 şekilleri: büyük ve küçük sinyal modeli, sabit kaynaklar, küçük sinyal devresi örneği, r_o, PMOS yapısı ve sembolü, PMOS bölgeleri, PMOS küçük sinyal modeli, NMOS+PMOS örneği."""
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
from matplotlib.patches import Rectangle
k1 = 100e-6 * 10; vth = .5
Fet = lambda d, xy, a='gate': d.add(elm.AnalogNFet().theta(0).at(xy).anchor(a).reverse())
PFet = lambda d, xy, a='gate': d.add(elm.AnalogPFet().theta(0).at(xy).anchor(a).reverse())
def odot(d, xy, t, side='left', **k):
    d.add(elm.Dot(open=True).at(xy)); L(d, (xy[0] + (-.25 if side == 'left' else .25), xy[1]), t, halign='right' if side == 'left' else 'left', **k)
def ssmodel(d, x, yb, yt, ro=True, nm='', flip=False, col=COB):
    """x: akım kaynağının x'i; yb/yt alt/üst düğüm. flip=False: D üstte (NMOS); flip=True: S üstte (PMOS ters çizim)."""
    vlab = f'$v_{{{nm or 1}}}$'
    gx = x - 2.2; gy = (yb + yt) / 2 + .6 if not flip else (yb + yt) / 2 - .6
    sy = yb if not flip else yt
    odot(d, (gx, gy), 'G')
    d.add(elm.Gap().at((gx, gy)).toy(sy).label(['+' if not flip else '−', vlab, '−' if not flip else '+'], loc='bottom'))
    d.add(elm.Line().at((gx, sy)).tox(x + (1.6 if ro else 0)))
    gml = f'$g_{{m{nm}}} v_{{{nm or 1}}}$'
    if not flip:
        d.add(elm.SourceControlledI().at((x, yt)).down().toy(yb).label(gml, loc='top', color=col).color(col))
    else:
        d.add(elm.SourceControlledI().at((x, yb)).up().toy(yt).label(gml, loc='bottom', color=col).color(col))
    if ro:
        d.add(elm.Resistor().at((x + 1.6, yt)).down().toy(yb).label(f'$r_{{o{nm}}}$', loc='bottom'))
    d.add(elm.Line().at((x, yb if flip else yt)).tox(x + (1.6 if ro else 0)))
    dy = yb if flip else yt
    d.add(elm.Line().at((x + (1.6 if ro else 0), dy)).right(.6)); odot(d, (x + (2.2 if ro else .6), dy), 'D', side='right')
    odot(d, (x + (2.2 if ro else .6), sy), 'S', side='right') if True else None
    d.add(elm.Line().at((x + (1.6 if ro else 0), sy)).right(.6))

# 1) Büyük ve küçük sinyal modelleri
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
odot(d, (0, 1.4), 'G'); L(d, (.0, .5), '$V_{GS}$', halign='center')
d.add(elm.Line().at((2.2, 0)).left(2.2)); odot(d, (0, 0), 'S') if False else None
d.add(elm.SourceControlledI().at((2.2, 2.4)).down().toy(0).label(T('$\\frac{1}{2}\\mu_n C_{ox}\\frac{W}{L}(V_{GS}-V_{TH})^2(1+\\lambda V_{DS})$', '$\\frac{1}{2}\\mu_n C_{ox}\\frac{W}{L}(V_{GS}-V_{TH})^2(1+\\lambda V_{DS})$'), loc='bottom', color=ACC, fontsize=10).color(ACC))
d.add(elm.Line().at((2.2, 2.4)).right(.6)); odot(d, (2.8, 2.4), 'D', side='right'); d.add(elm.Line().at((2.2, 0)).right(.6)); odot(d, (2.8, 0), 'S', side='right')
L(d, (1.4, -1.0), T('(a) büyük sinyal (kutuplama)', '(a) large signal (bias)'), fontsize=10.5, color=GRY)
ssmodel(d, 11.2, 0, 2.4)
L(d, (10.4, -1.0), T('(b) küçük sinyal', '(b) small signal'), fontsize=10.5, color=GRY)
save_sd(d, str(OUT / f"e1-34-modeller{SUF}.svg"))

# 2) Sabit kaynaklar
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
d.add(elm.Battery().at((0, 0)).up(2).label('$V_1$', loc='bottom')); L(d, (1.4, 1), '→', fontsize=18); d.add(elm.Line().at((2.6, 0)).up(2).color(ACC)); L(d, (3.0, 1), T('kısa devre', 'short'), halign='left', color=ACC)
d.add(elm.SourceI().at((7.0, 0)).up(2).label('$I_1$', loc='bottom')); L(d, (8.4, 1), '→', fontsize=18)
d.add(elm.Line().at((9.6, 0)).up(.6)); d.add(elm.Line().at((9.6, 2)).down(.6)); L(d, (10.0, 1), T('açık devre', 'open'), halign='left', color=COB)
L(d, (5.4, -.8), T('küçük sinyal modelinde zamanla değişmeyen kaynaklar sıfırlanır', 'sources that do not change with time are set to zero in the small-signal model'), fontsize=10, color=GRY)
save_sd(d, str(OUT / f"e1-34-sabit{SUF}.svg"))

# 3) Örnek 1: devre ve küçük sinyal modeli
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
M = Fet(d, (2.4, 1.6)); ys = M.source[1] - 2.2
d.add(elm.Line().at(M.gate).left(.9)); d.add(elm.SourceSin().down(1.4).label('$v_{in}$', loc='top', color=ACC).color(ACC)); d.add(elm.Battery().down().toy(ys).reverse().label('$V_0$', loc='top'))
d.add(elm.Resistor().at(M.source).down().toy(ys).label('$R_S$', loc='bottom'))
d.add(elm.Line().at((M.gate[0] - .9, ys)).right(3.6)); xr = M.gate[0] + 2.7; L(d, (M.source[0] - .5, M.source[1] + .4), '$M_1$', halign='right') if False else None
d.add(elm.Resistor().at(M.drain).up(1.4).label('$R_D$', loc='bottom')); d.add(elm.Line().right().tox(xr)); d.add(elm.Battery().down().toy(ys).reverse().label('$V_1$', loc='bottom'))
L(d, (M.drain[0] + .3, M.drain[1] - .9), '$M_1$', halign='left')
L(d, (6.8, .4), '⇒', fontsize=22)
x0 = 8.4; yr = -2.2; yt = 2.4; yg = 1.0; ysn = -.6
d.add(elm.SourceSin().at((x0, yr)).up().toy(yg).label('$v_{in}$', loc='top', color=ACC).color(ACC))
d.add(elm.Line().right(1.4)); d.add(elm.Dot()); L(d, (x0 + 1.4, yg + .35), 'G')
d.add(elm.Gap().at((x0 + 1.4, yg)).down().toy(ysn).label(['+', '$v_1$', '−'], loc='bottom'))
d.add(elm.Line().at((x0 + 1.4, ysn)).right(1.6)); d.add(elm.Dot()); L(d, (x0 + 3.0, ysn - .35), 'S', halign='left')
d.add(elm.Resistor().at((x0 + 3.0, ysn)).down().toy(yr).label('$R_S$', loc='bottom'))
d.add(elm.Line().at((x0, yr)).tox(x0 + 5.0))
d.add(elm.SourceControlledI().at((x0 + 3.0, yt)).down().toy(ysn).label('$g_m v_1$', loc='bottom', color=COB).color(COB)); d.add(elm.Dot().at((x0 + 3.0, yt))); L(d, (x0 + 3.0, yt + .35), 'D')
d.add(elm.Line().at((x0 + 3.0, yt)).right(2.0)); d.add(elm.Resistor().down().toy(yr).label('$R_D$', loc='bottom'))
L(d, (x0 + 2.5, yr - .8), T('$V_0$ ve $V_1$ kısa devre oldu', '$V_0$ and $V_1$ became shorts'), fontsize=10, color=GRY)
save_sd(d, str(OUT / f"e1-34-ornek1{SUF}.svg"))

# 4) r_o: eğimin tersi
vov = .7; lam = .2; v = np.linspace(0, 3, 400); id0 = k1 * vov ** 2 / 2
fig, ax = plt.subplots(figsize=(6.0, 3.0))
I = np.where(v < vov, k1 * (vov * v - v ** 2 / 2) * (1 + lam * v), id0 * (1 + lam * v))
ax.plot(v, I * 1e3, color=COB, lw=2)
x1, x2 = 1.6, 2.4; ax.plot([x1, x2, x2], [id0 * (1 + lam * x1) * 1e3] * 2 + [id0 * (1 + lam * x2) * 1e3], color=ACC, lw=1.4)
ax.text((x1 + x2) / 2, id0 * (1 + lam * x1) * 1e3 - .03, '$\\Delta V_{DS}$', ha='center', va='top', color=ACC, fontsize=10)
ax.text(x2 + .05, id0 * (1 + lam * 2.0) * 1e3, '$\\Delta I_D$', va='center', color=ACC, fontsize=10)
ax.axvline(1.0, color=GRY, ls=':', lw=1); ax.text(1.03, .05, DEC(T('örnek: $V_{DS}$ = 1 V', 'example: $V_{DS}$ = 1 V')), fontsize=9, color=GRY)
ax.set_xlabel('$V_{DS}$ (V)'); ax.set_ylabel('$I_D$ (mA)'); ax.set_ylim(0, .5); ax.grid(alpha=.25); clean(ax)
ax.set_title(DEC(T('$r_o = \\Delta V_{DS}/\\Delta I_D \\approx 1/(\\lambda I_D)$ = 20.4 kΩ  ($V_{GS}$ = 1.2 V, $\\lambda$ = 0.2 V⁻¹)', '$r_o = \\Delta V_{DS}/\\Delta I_D \\approx 1/(\\lambda I_D)$ = 20.4 kΩ  ($V_{GS}$ = 1.2 V, $\\lambda$ = 0.2 V⁻¹)')), fontsize=9.5)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-34-ro{SUF}.svg"))

# 5) PMOS yapısı ve semboller
fig, ax = plt.subplots(figsize=(5.4, 2.4))
def bx(x0, y0, x1, y1, fc, a=1):
    ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fc=fc, alpha=a, ec='none')); ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fc='none', ec='black', lw=1.2))
bx(0, 0, 10, 3, GRY, .08); bx(1.2, 2.3, 3.2, 3, ACC, .3); bx(6.8, 2.3, 8.8, 3, ACC, .3)
bx(3.0, 3, 7.0, 3.18, GRY, .45); bx(3.0, 3.18, 7.0, 3.9, COB, .3)
ax.text(2.2, 2.62, 'p$^+$', ha='center', va='center', fontsize=10); ax.text(7.8, 2.62, 'p$^+$', ha='center', va='center', fontsize=10)
ax.text(9.6, .4, T('n-alttaş', 'n-substrate'), ha='right', fontsize=10)
for xx in np.linspace(3.5, 6.5, 7): ax.text(xx, 2.78, '+', ha='center', va='center', fontsize=9, color=ACC)
ax.text(5.0, 2.2, T('delik kanalı', 'hole channel'), ha='center', fontsize=9, color=ACC)
for x, t in ((2.2, 'S'), (5.0, 'G'), (7.8, 'D')):
    y0 = 3.9 if t == 'G' else 3.0
    ax.plot([x, x], [y0, 4.5], color='black', lw=1.4); ax.plot(x, 4.5, 'o', ms=5, mfc='white', mec='black'); ax.text(x, 4.75, t, ha='center', fontsize=11)
ax.text(5.0, 5.35, T('$V_{GS} < V_{TH} < 0$,  $V_{DS} < 0$', '$V_{GS} < V_{TH} < 0$,  $V_{DS} < 0$'), ha='center', fontsize=10)
ax.set_xlim(-.2, 10.2); ax.set_ylim(-.1, 5.8); ax.set_aspect('equal'); ax.axis('off')
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-34-pmos-yapi{SUF}.svg"))

d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
M = Fet(d, (0, 0)); odot(d, (M.gate[0] - .5, M.gate[1]), 'G'); d.add(elm.Line().at(M.gate).left(.5))
d.add(elm.Line().at(M.drain).up(.3)); odot(d, (M.drain[0], M.drain[1] + .3), 'D', side='right'); d.add(elm.Line().at(M.source).down(.3)); odot(d, (M.source[0], M.source[1] - .3), 'S', side='right')
L(d, (.3, -2.2), 'NMOS', color=COB)
P = PFet(d, (4.2, 0)); d.add(elm.Line().at(P.gate).left(.5)); odot(d, (P.gate[0] - .5, P.gate[1]), 'G')
d.add(elm.Line().at(P.source).up(.3)); odot(d, (P.source[0], P.source[1] + .3), 'S', side='right'); d.add(elm.Line().at(P.drain).down(.3)); odot(d, (P.drain[0], P.drain[1] - .3), 'D', side='right')
d.add(elm.Line().at((P.drain[0] - .5, P.drain[1] - .9)).down(.01)) if False else None
L(d, (4.5, -2.2), T('PMOS (kaynak üstte)', 'PMOS (source on top)'), color=ACC)
L(d, (P.drain[0] + .9, P.drain[1] + .2), '$I_D < 0$', halign='left', fontsize=10, color=GRY)
save_sd(d, str(OUT / f"e1-34-semboller{SUF}.svg"))

# 6) PMOS bölgeleri (görselleştirme)
fig, ax = plt.subplots(figsize=(6.6, 2.6))
cases = ((T('triyot', 'triode'), 1.2, 1.9), (T('sınır', 'edge'), 1.2, .7), (T('doyma', 'saturation'), 1.2, .3))
for i, (t, g, dd) in enumerate(cases):
    x = i * 2.4
    ax.plot([x, x + .7], [g, g], color=ACC, lw=3); ax.text(x - .1, g, 'G', ha='right', va='center', fontsize=11, color=ACC)
    ax.plot([x + 1.0, x + 1.7], [dd, dd], color=COB, lw=3); ax.text(x + 1.8, dd, 'D', ha='left', va='center', fontsize=11, color=COB)
    ax.annotate('', xy=(x + .85, dd), xytext=(x + .85, g), arrowprops=dict(arrowstyle='<->', lw=1))
    lbl = ('$> |V_{TH}|$', '$= |V_{TH}|$', '$< |V_{TH}|$')[i]; ax.text(x + .9, (g + dd) / 2, lbl, fontsize=9, ha='left', va='center')
    ax.plot([x, x + 1.7], [2.6, 2.6], color=GRY, lw=1.5); ax.text(x + .85, 2.75, 'S', ha='center', fontsize=10, color=GRY)
    ax.text(x + .85, -.4, t, ha='center', fontsize=11)
ax.set_xlim(-.6, 7.4); ax.set_ylim(-.7, 3.1); ax.axis('off')
ax.set_title(T('PMOS: savak kapının ne kadar üstünde?', 'PMOS: how far is the drain above the gate?'), fontsize=10)
save_mpl(fig, str(OUT / f"e1-34-pmos-bolge{SUF}.svg"))

# 7) PMOS küçük sinyal modeli: aynı model, ters çizim
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
ssmodel(d, 2.6, 0, 2.4)
L(d, (2.0, -1.0), T('NMOS çizimi (D üstte)', 'as drawn for NMOS (D on top)'), fontsize=10, color=GRY)
L(d, (6.6, 1.2), '≡', fontsize=22)
ssmodel(d, 10.8, 0, 2.4, flip=True, col=ACC)
L(d, (10.2, -1.0), T('PMOS çizimi (S üstte): aynı model, ters çevrilmiş', 'as drawn for PMOS (S on top): same model, flipped'), fontsize=10, color=GRY)
save_sd(d, str(OUT / f"e1-34-pmos-model{SUF}.svg"))

# 8) Örnek 2: NMOS + PMOS
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
M1 = Fet(d, (2.4, 0)); ys = M1.source[1] - .6
P = PFet(d, (2.4, 0), a='drain') if False else None
P = d.add(elm.AnalogPFet().theta(0).anchor('drain').at((M1.drain[0], M1.drain[1] + .8)).reverse())
d.add(elm.Line().at(M1.drain).toy(P.drain[1])); d.add(elm.Dot().at((M1.drain[0], M1.drain[1] + .4)))
d.add(elm.Line().at((M1.drain[0], M1.drain[1] + .4)).right(.8)); odot(d, (M1.drain[0] + .8, M1.drain[1] + .4), '$v_{out}$', side='right')
d.add(elm.Line().at(P.gate).left(.6)); d.add(elm.Line().toy(M1.gate[1])); d.add(elm.Line().tox(M1.gate[0]))
gx = M1.gate[0] - .6; d.add(elm.Dot().at((gx, M1.gate[1]))); d.add(elm.Line().at((gx, M1.gate[1])).left(.6))
d.add(elm.SourceSin().down(1.2).label('$v_{in}$', loc='top', color=ACC).color(ACC)); d.add(elm.Battery().down().toy(ys).reverse().label('$V_0$', loc='top'))
d.add(elm.Line().at(M1.source).toy(ys)); d.add(elm.Line().at((gx - .6, ys)).tox(M1.source[0] + 2.6))
d.add(elm.Line().at(P.source).up(.4)); d.add(elm.Line().right().tox(M1.source[0] + 2.6)); d.add(elm.Battery().down().toy(ys).reverse().label('$V_1$', loc='bottom'))
L(d, (M1.drain[0] + .3, M1.drain[1] - .9), '$M_1$', halign='left'); L(d, (P.drain[0] + .3, P.drain[1] + .9), '$M_2$', halign='left')
L(d, (7.0, 0), '⇒', fontsize=22)
x0 = 8.0; yb = -1.8; yt = 1.6
d.add(elm.SourceSin().at((x0, yb)).up(2.2).label('$v_{in}$', loc='top', color=ACC).color(ACC)); d.add(elm.Line().right(1.6))
d.add(elm.Gap().down().toy(yb).label(['+', '$v_1 = v_2$', '−'], loc='bottom'))
d.add(elm.Line().at((x0, yb)).tox(x0 + 8.8))
for x, t, c in ((x0 + 3.4, '$g_{m1} v_1$', COB), (x0 + 7.0, '$g_{m2} v_2$', ACC)):
    d.add(elm.SourceControlledI().at((x, yt)).down().toy(yb).label(t, loc='bottom', color=c).color(c))
d.add(elm.Resistor().at((x0 + 5.2, yt)).down().toy(yb).label('$r_{o1}$', loc='bottom'))
d.add(elm.Resistor().at((x0 + 8.8, yt)).down().toy(yb).label('$r_{o2}$', loc='bottom'))
d.add(elm.Line().at((x0 + 3.4, yt)).tox(x0 + 9.6)); odot(d, (x0 + 9.6, yt), '$v_{out}$', side='right')
L(d, (x0 + 5.2, yb - .9), T('aynı düğümler arasında: hepsi paralel', 'all between the same two nodes: in parallel'), fontsize=10, color=GRY)
save_sd(d, str(OUT / f"e1-34-ornek2{SUF}.svg"))
