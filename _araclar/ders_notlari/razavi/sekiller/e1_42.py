"""E1-42 şekilleri: op-amp sembolü ve giriş-çıkış karakteristiği, kademeli CS katlarını op-amp olarak görmek, eviren olmayan kuvvetlendirici, tümleşik direnç oranı, CS geri beslemeli soru, eviren kuvvetlendirici, sonlu açık çevrim kazancının etkisi."""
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
k1 = 100e-6 * 10; vth = .5
Fet = lambda d, xy, a='gate': d.add(elm.AnalogNFet().theta(0).at(xy).anchor(a).reverse())
def vdd(d, xy, t='$V_{DD}$'):
    d.add(elm.Line().at((xy[0] - .5, xy[1])).right(1.0).linewidth(3)); L(d, (xy[0] + .6, xy[1] + .05), t, halign='left')
def inp(d, M, sin=True, lbl='$V_0$'):
    d.add(elm.Line().at(M.gate).left(.9))
    if sin: d.add(elm.SourceSin().down(1.2).label('$v_{in}$', loc='top', color=ACC).color(ACC))
    d.add(elm.Battery().down(1.0).reverse().label(lbl, loc='top')); d.add(elm.Ground())
def outp(d, xy, t='$V_{out}$', l=1.0):
    d.add(elm.Line().at(xy).right(l)); d.add(elm.Dot(open=True)); L(d, (xy[0] + l + .2, xy[1]), t, halign='left')

# 1) Dejenere CS ve küçük sinyal modeli
def rail(d, x1, x2, y, t='$V_{DD}$'):
    d.add(elm.Line().at((x1, y)).tox(x2).linewidth(3)); L(d, (x2 + .15, y + .05), t, halign='left')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
OA = lambda d, xy, a='in1', flip=False: d.add((elm.Opamp(leads=True).right().flip() if flip else elm.Opamp(leads=True).right()).anchor(a).at(xy))

# 1) Sembol
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
o = OA(d, (0, .625), flip=True)  # + üstte
d.add(elm.Line().at(o.in2).left(.8)); d.add(elm.Dot(open=True)); L(d, (o.in2[0] - 1.0, o.in2[1]), T('$V_{in1}$ (eviren olmayan)', '$V_{in1}$ (non-inverting)'), halign='right', color=ACC)
d.add(elm.Line().at(o.in1).left(.8)); d.add(elm.Dot(open=True)); L(d, (o.in1[0] - 1.0, o.in1[1]), T('$V_{in2}$ (eviren)', '$V_{in2}$ (inverting)'), halign='right', color=COB)
d.add(elm.Line().at(o.out).right(.8)); d.add(elm.Dot(open=True)); L(d, (o.out[0] + 1.0, o.out[1]), '$V_{out}$', halign='left')
L(d, (1.7, -2.0), '$V_{out} = A_0\\,(V_{in1} - V_{in2})$', fontsize=14)
save_sd(d, str(OUT / f"e1-42-sembol{SUF}.svg"))

# 2) Karakteristik
fig, axs = plt.subplots(1, 2, figsize=(7.6, 2.9))
v = np.linspace(-1, 1, 200)
for a, s, c, t in ((axs[0], 1, ACC, T('$V_{in2}$ = 0', '$V_{in2}$ = 0')), (axs[1], -1, COB, T('$V_{in1}$ = 0', '$V_{in1}$ = 0'))):
    a.plot(v, s * v, color=c, lw=2); a.axhline(0, color=GRY, lw=.6); a.axvline(0, color=GRY, lw=.6)
    a.text(.35 * s if s > 0 else -.95, .55, T('eğim ', 'slope ') + ('$+A_0$' if s > 0 else '$-A_0$'), color=c, fontsize=10)
    a.set_title(t, fontsize=10); a.set_ylabel('$V_{out}$'); a.set_xticks([]); a.set_yticks([]); clean(a)
axs[0].set_xlabel('$V_{in1}$'); axs[1].set_xlabel('$V_{in2}$')
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-42-karakteristik{SUF}.svg"))

# 3) Üç CS katı = op-amp
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
d.add(elm.Dot(open=True).at((0, 0))); L(d, (-.2, 0), '$V_{in}$', halign='right', color=ACC)
d.add(elm.Resistor().at((0, 0)).right(1.6).label('$R_1$', loc='bottom')); X = (1.6, 0); d.add(elm.Dot())
x = X[0]
for i in range(3):
    d.add(elm.Line().at((x, 0)).right(.4)); a = d.add(dsp.Amp().anchor('input').label('$-A$', loc='center', fontsize=10)); x = a.out[0]
d.add(elm.Line().at((x, 0)).right(.6)); d.add(elm.Dot()); xo = x + .6
d.add(elm.Line().right(.6)); d.add(elm.Dot(open=True)); L(d, (xo + .8, 0), '$V_{out}$', halign='left')
d.add(elm.Line().at(X).up(1.4)); d.add(elm.Resistor().right().tox(xo).label('$R_2$', loc='top')); d.add(elm.Line().down(1.4))
L(d, (X[0] + 2.3, -1.2), T('üç ortak kaynaklı kat: toplam kazanç $-A^3$', 'three common-source stages: total gain $-A^3$'), color=GRY, fontsize=10)
L(d, (xo + 2.6, 0), '≡', fontsize=18)
ox = xo + 4.0
o = OA(d, (ox + 1.6, .625))  # − üstte
d.add(elm.Dot(open=True).at((ox, o.in1[1]))); L(d, (ox - .2, o.in1[1]), '$V_{in}$', halign='right', color=ACC)
d.add(elm.Resistor().at((ox, o.in1[1])).tox(o.in1[0]).label('$R_1$', loc='bottom'))
d.add(elm.Line().at(o.in2).left(.4)); d.add(elm.Ground())
d.add(elm.Line().at((o.in1[0] - .1, o.in1[1])).up(1.0)); d.add(elm.Resistor().right().tox(o.out[0] + .4).label('$R_2$', loc='top')); d.add(elm.Line().toy(o.out[1])); d.add(elm.Line().left(.4))
d.add(elm.Line().at(o.out).right(1.0)); d.add(elm.Dot(open=True)); L(d, (o.out[0] + 1.2, o.out[1]), '$V_{out}$', halign='left')
save_sd(d, str(OUT / f"e1-42-ucgen{SUF}.svg"))

# 4) Eviren olmayan kuvvetlendirici
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
o = OA(d, (0, -.625), a='in2', flip=True)  # + üstte
d.add(elm.Line().at(o.in2).left(1.0)); d.add(elm.Dot(open=True)); L(d, (o.in2[0] - 1.2, o.in2[1]), '$V_{in}$', halign='right', color=ACC)
F = (o.in1[0] - .5, o.in1[1] - 1.0); d.add(elm.Line().at(o.in1).left(.5)); d.add(elm.Line().toy(F[1])); d.add(elm.Dot())
L(d, (F[0] - .2, F[1] + .3), '$X$', halign='right')
d.add(elm.Resistor().at(F).down(1.6).label('$R_2$', loc='bottom')); d.add(elm.Ground())
d.add(elm.Resistor().at(F).right().tox(o.out[0] + .5).label('$R_1$', loc='bottom')); d.add(elm.Line().toy(o.out[1])); d.add(elm.Dot())
d.add(elm.Line().at(o.out).right(1.2)); d.add(elm.Dot(open=True)); L(d, (o.out[0] + 1.4, o.out[1]), '$V_{out}$', halign='left')
L(d, (o.out[0] - .6, F[1] - .7), T('$V_X \\approx V_{in}$, giriş akımı yok', '$V_X \\approx V_{in}$, no input current'), color=GRY, fontsize=10, halign='left')
L(d, (3.6, -5.2), '$A_0 \\to \\infty$:  $V_{out}/V_{in} \\approx 1 + R_1/R_2$', fontsize=13)
L(d, (3.6, -6.1), T('genel:  $V_{out}/V_{in} = A_0/[1 + A_0 R_2/(R_1 + R_2)]$', 'general:  $V_{out}/V_{in} = A_0/[1 + A_0 R_2/(R_1 + R_2)]$'), fontsize=12)
save_sd(d, str(OUT / f"e1-42-noninv{SUF}.svg"))

# 5) Tümleşik direnç oranı
fig, ax = plt.subplots(figsize=(6.4, 2.0))
def res(x, y, c):
    ax.add_patch(Rectangle((x, y), 2.0, .5, fc=c, ec='none', alpha=.85))
    for xx in (x + .1, x + 1.7): ax.add_patch(Rectangle((xx, y + .1), .2, .3, fc='#fefefe', ec='#111111', lw=.8))
res(0, 0, COB); ax.text(1.0, -.35, '$R_2$', ha='center', color=COB)
res(3.2, 0, ACC); res(5.6, 0, ACC); ax.plot([4.9, 5.7], [.25, .25], color='#111111', lw=2); ax.text(5.4, -.35, '$R_1 = 2R_2$', ha='center', color=ACC)
ax.text(4.0, .85, T('aynı birim direnç kopyalanır: süreç ve sıcaklıkla birlikte değişirler, oran sabit kalır', 'the same unit resistor is copied: they vary together with process and temperature; the ratio stays fixed'), ha='center', fontsize=8.5, color=GRY)
ax.set_xlim(-.3, 7.9); ax.set_ylim(-.6, 1.1); ax.axis('off')
save_mpl(fig, str(OUT / f"e1-42-direnc{SUF}.svg"))

# 6) Soru: op-amp + CS
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
o = OA(d, (0, .625))  # − üstte
d.add(elm.Line().at(o.in1).left(1.0)); d.add(elm.Dot(open=True)); L(d, (o.in1[0] - 1.2, o.in1[1]), '$V_{in}$', halign='right', color=ACC)
d.add(elm.Line().at(o.out).right(.6)); d.add(elm.Dot()); P = (o.out[0] + .6, o.out[1])
M = Fet(d, (P[0] + .8, P[1])); d.add(elm.Line().at(P).tox(M.gate[0])); d.add(elm.Ground().at(M.source))
d.add(elm.Line().at(P).up(2.2)); d.add(elm.Line().right(.4)); d.add(elm.Dot(open=True)); L(d, (P[0] + .6, P[1] + 2.2), '$V_{out}$', halign='left')
d.add(elm.Resistor().at(M.drain).up(1.6).label('$R_D$', loc='bottom')); rail(d, M.drain[0] - .5, M.drain[0] + .5, M.drain[1] + 1.6)
N = (M.drain[0], M.drain[1] + .3); d.add(elm.Dot().at(N)); d.add(elm.Line().at(N).right(.8)); yb = M.source[1] - 1.5
d.add(elm.Line().toy(yb)); d.add(elm.Line().tox(o.in2[0] - .6)); d.add(elm.Line().toy(o.in2[1])); d.add(elm.Line().tox(o.in2[0]))
L(d, (N[0] + 1.0, N[1] - .6), T('CS çıkışı (+ girişe)', 'CS output (to +)'), color=COB, fontsize=10, halign='left')
L(d, (2.4, yb - 1.0), '$A_0 \\to \\infty$:  $-g_m R_D V_{out} \\approx V_{in}$  ⇒  $V_{out}/V_{in} \\approx -1/(g_m R_D)$', fontsize=13)
save_sd(d, str(OUT / f"e1-42-soru{SUF}.svg"))

# 7) Eviren kuvvetlendirici
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
o = OA(d, (0, .625))
X = (o.in1[0] - .5, o.in1[1]); d.add(elm.Line().at(o.in1).tox(X[0])); d.add(elm.Dot())
d.add(elm.Resistor().at(X).left(2.0).label('$R_1$', loc='bottom')); d.add(elm.Dot(open=True)); L(d, (X[0] - 2.2, X[1]), '$V_{in}$', halign='right', color=ACC)
d.add(elm.Line().at(o.in2).left(.4)); d.add(elm.Ground())
d.add(elm.Line().at(X).up(1.2)); d.add(elm.Resistor().right().tox(o.out[0] + .5).label('$R_2$', loc='top')); d.add(elm.Line().toy(o.out[1])); d.add(elm.Dot())
d.add(elm.Line().at(o.out).right(1.2)); d.add(elm.Dot(open=True)); L(d, (o.out[0] + 1.4, o.out[1]), '$V_{out}$', halign='left')
L(d, (X[0] - .3, X[1] + .45), T('$X$: sanal toprak', '$X$: virtual ground'), color=COB, fontsize=10, halign='right')
L(d, (1.2, -2.4), '$A_0 \\to \\infty$:  $V_{out}/V_{in} \\approx -R_2/R_1$,   $R_{in} \\approx R_1$', fontsize=13)
L(d, (1.2, -3.3), T('genel:  $V_{out}/V_{in} = -(R_2/R_1)/[1 + (1 + R_2/R_1)/A_0]$', 'general:  $V_{out}/V_{in} = -(R_2/R_1)/[1 + (1 + R_2/R_1)/A_0]$'), fontsize=12)
save_sd(d, str(OUT / f"e1-42-inv{SUF}.svg"))

# 8) Sonlu A0 etkisi
A0 = np.logspace(1, 5, 300)
ni = A0 / (1 + A0 / 4); inv = 4 / (1 + 5 / A0)
fig, axs = plt.subplots(1, 2, figsize=(8.0, 3.1))
axs[0].semilogx(A0, ni, color=ACC, lw=2, label=T('eviren olmayan, $1 + R_1/R_2$ = 4', 'non-inverting, $1 + R_1/R_2$ = 4'))
axs[0].semilogx(A0, inv, color=COB, lw=2, label=T('eviren, $R_2/R_1$ = 4 (büyüklük)', 'inverting, $R_2/R_1$ = 4 (magnitude)'))
axs[0].axhline(4, color=GRY, lw=.8, ls=':'); axs[0].set_ylabel(T('kapalı çevrim kazancı', 'closed-loop gain')); axs[0].set_ylim(0, 4.4)
axs[1].loglog(A0, 100 * (4 - ni) / 4, color=ACC, lw=2); axs[1].loglog(A0, 100 * (4 - inv) / 4, color=COB, lw=2, ls='--')
axs[1].set_ylabel(T('hata (%)', 'error (%)'))
for a in axs:
    a.set_xlabel(T('açık çevrim kazancı $A_0$', 'open-loop gain $A_0$')); a.grid(alpha=.25, which='both'); clean(a)
    for x, t in ((50, '50'), (1e5, '741')): a.axvline(x, color=GRY, lw=.8, ls=':')
axs[0].legend(fontsize=8, frameon=False, loc='lower right')
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-42-sonlu{SUF}.svg"))
for a in (50, 100, 1000, 1e5): print(a, round(a / (1 + a / 4), 4), round(4 / (1 + 5 / a), 4))
