"""E2-03 şekilleri: CS ve kaskod kuvvetlendirici (ideal akım kaynağı yükü), G_m ve R_out testleri, direnç, PMOS akım kaynağı ve kaskod yükler, bipolar kaskod kuvvetlendirici, ders sonu sorusu, kazanç karşılaştırması."""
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
OA = lambda d, xy, a='in1', flip=False: d.add((elm.Opamp(leads=True).right().flip() if flip else elm.Opamp(leads=True).right()).anchor(a).at(xy))
PFet = lambda d, xy, a='gate': d.add(elm.AnalogPFet().theta(0).at(xy).anchor(a).reverse())
Npn = lambda d, xy, a='collector': d.add(elm.BjtNpn(circle=True).theta(0).at(xy).anchor(a))
Pnp = lambda d, xy, a='emitter': d.add(elm.BjtPnp(circle=True).theta(0).at(xy).anchor(a))
def bias(d, xy, lab):
    d.add(elm.Line().at(xy).left(.4)); L(d, (xy[0] - .5, xy[1]), lab, halign='right', fontsize=11)
def vin(d, xy):
    d.add(elm.Line().at(xy).left(.4)); d.add(elm.Dot(open=True)); L(d, (xy[0] - .6, xy[1]), '$V_{in}$', halign='right', fontsize=11, color=ACC)
def ncas(d, x, ytop, inp=True, labs=('$M_1$', '$M_2$')):
    """Üstte kaskod (M1), altta giriş (M2); ytop: M1 savağı."""
    M1 = Fet(d, (x, ytop), a='drain'); bias(d, M1.gate, '$V_{b1}$')
    M2 = Fet(d, (x, M1.source[1] - .5), a='drain'); d.add(elm.Line().at(M1.source).toy(M2.drain[1]))
    (vin if inp else (lambda d, xy: bias(d, xy, '$V_{b2}$')))(d, M2.gate); d.add(elm.Ground().at(M2.source))
    L(d, (x + .35, M1.drain[1] - .9), labs[0], halign='left', fontsize=11); L(d, (x + .35, M2.drain[1] - .9), labs[1], halign='left', fontsize=11)
    return M1, M2
def outd(d, xy, t='$V_{out}$', l=.9):
    d.add(elm.Dot().at(xy)); d.add(elm.Line().at(xy).right(l)); d.add(elm.Dot(open=True)); L(d, (xy[0] + l + .2, xy[1]), t, halign='left', fontsize=11)
def isrc(d, xy, ytop):
    d.add(elm.Line().at(xy).up(.3)); d.add(elm.SourceI().up().toy(ytop - .1).reverse().label('$I_1$', loc='bottom')); rail(d, xy[0] - .6, xy[0] + .6, ytop)

# 1) CS ve kaskod kuvvetlendirici (ideal yük)
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
M = Fet(d, (1.6, 0), a='drain'); vin(d, M.gate); d.add(elm.Ground().at(M.source)); L(d, (1.95, -.9), '$M_2$', halign='left', fontsize=11)
isrc(d, M.drain, 2.4); outd(d, (M.drain[0], M.drain[1] + .3))
yb = -4.9; L(d, (1.6, yb), '$A_v = -g_{m2} r_{o2}$', fontsize=12); L(d, (1.6, yb - .7), T('(a) CS', '(a) CS'), fontsize=10, color=GRY)
M1, M2 = ncas(d, 7.6, 0); isrc(d, M1.drain, 2.4); outd(d, (M1.drain[0], M1.drain[1] + .3))
L(d, (7.8, yb), '$A_v \\approx -g_{m1} r_{o1}\\, g_{m2} r_{o2}$', fontsize=12); L(d, (7.8, yb - .7), T('(b) kaskod', '(b) cascode'), fontsize=10, color=GRY)
save_sd(d, str(OUT / f"e2-03-cs-kaskod{SUF}.svg"))

# 2) Adım A ve B
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
M1, M2 = ncas(d, 2.0, 0)
d.add(elm.Line().at(M1.drain).up(.4)); d.add(elm.Line().right(1.4)); d.add(elm.Line().down(1.2)); d.add(elm.Ground())
L(d, (M1.drain[0] + 1.6, M1.drain[1] - .2), '$I_{out}$ ↓', fontsize=11, color=COB, halign='left')
X = (M1.source[0], (M1.source[1] + M2.drain[1]) / 2); d.add(elm.Dot().at(X))
L(d, (X[0] - .4, X[1] + .05), '$R_X = r_{o1} / (1 + g_{m1} r_{o1})$', fontsize=10, color=GRN, halign='right')
yb = M2.source[1] - 1.0; L(d, (2.2, yb), '$G_m \\approx g_{m2}$', fontsize=12); L(d, (2.2, yb - .7), T('(a) adım A: çıkış kısa devre', '(a) step A: output shorted'), fontsize=10, color=GRY)
M1, M2 = ncas(d, 9.6, 0, inp=False)
d.add(elm.Line().at(M1.drain).up(.4)); d.add(elm.Dot(open=True)); L(d, (M1.drain[0] + .3, M1.drain[1] + .65), '$R_{out}$', fontsize=11, color=COB, halign='left')
L(d, (9.8, yb), '$R_{out} = (1 + g_{m1} r_{o1}) r_{o2} + r_{o1}$', fontsize=12); L(d, (9.8, yb - .7), T('(b) adım B: giriş sıfır', '(b) step B: input zeroed'), fontsize=10, color=GRY)
save_sd(d, str(OUT / f"e2-03-adimlar{SUF}.svg"))

# 3) Yükler: R_D, PMOS akım kaynağı, kaskod yük
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2); YT = 4.4
M1, M2 = ncas(d, 1.6, 0); d.add(elm.Resistor().at(M1.drain).up().toy(YT).label('$R_D$', loc='bottom')); rail(d, 1.0, 2.2, YT); outd(d, (M1.drain[0], M1.drain[1] + .4))
yb = M2.source[1] - 1.1; L(d, (1.8, yb), T('(a) direnç yük', '(a) resistor load'), fontsize=10, color=GRY)
M1, M2 = ncas(d, 7.4, 0); P3 = PFet(d, (M1.drain[0], YT), a='source'); bias(d, P3.gate, '$V_{b3}$'); d.add(elm.Line().at(P3.drain).toy(M1.drain[1])); rail(d, 6.8, 8.0, YT)
L(d, (P3.source[0] + .35, P3.source[1] - .9), '$M_3$', halign='left', fontsize=11); outd(d, (M1.drain[0], M1.drain[1] + .4))
L(d, (7.6, yb), T('(b) akım kaynağı yük', '(b) current-source load'), fontsize=10, color=GRY)
M1, M2 = ncas(d, 13.2, 0); YT2 = YT + 1.8
P4 = PFet(d, (M1.drain[0], YT2), a='source'); bias(d, P4.gate, '$V_{b4}$'); rail(d, 12.6, 13.8, YT2)
P3 = PFet(d, (P4.drain[0], P4.drain[1] - .5), a='source'); d.add(elm.Line().at(P4.drain).toy(P3.source[1])); bias(d, P3.gate, '$V_{b3}$'); d.add(elm.Line().at(P3.drain).toy(M1.drain[1]))
L(d, (P4.source[0] + .35, P4.source[1] - .9), '$M_4$', halign='left', fontsize=11); L(d, (P3.source[0] + .35, P3.source[1] - .9), '$M_3$', halign='left', fontsize=11)
outd(d, (M1.drain[0], M1.drain[1] + .4)); L(d, (13.4, yb), T('(c) kaskod yük', '(c) cascode load'), fontsize=10, color=GRY)
save_sd(d, str(OUT / f"e2-03-yukler{SUF}.svg"))

# 4) Bipolar kaskod kuvvetlendirici ve ders sonu sorusu
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
Q1 = Npn(d, (1.6, 0)); bias(d, Q1.base, '$V_{b1}$')
Q2 = Npn(d, (Q1.emitter[0], Q1.emitter[1] - .5)); d.add(elm.Line().at(Q1.emitter).toy(Q2.collector[1])); vin(d, Q2.base); d.add(elm.Ground().at(Q2.emitter))
Q3 = Pnp(d, (Q1.collector[0], Q1.collector[1] + 1.9), a='collector'); d.add(elm.Line().at(Q1.collector).toy(Q3.collector[1])); bias(d, Q3.base, '$V_{b3}$')
Q4 = Pnp(d, (Q3.emitter[0], Q3.emitter[1] + .5), a='collector'); d.add(elm.Line().at(Q3.emitter).toy(Q4.collector[1])); bias(d, Q4.base, '$V_{b4}$')
d.add(elm.Line().at(Q4.emitter).up(.2)); rail(d, Q4.emitter[0] - .6, Q4.emitter[0] + .6, Q4.emitter[1] + .2, '$V_{CC}$')
outd(d, (Q1.collector[0], Q1.collector[1] + .25))
for q, n in ((Q1, '$Q_1$'), (Q2, '$Q_2$')): L(d, (q.collector[0] + .4, q.collector[1] - .7), n, halign='left', fontsize=11)
for q, n in ((Q3, '$Q_3$'), (Q4, '$Q_4$')): L(d, (q.emitter[0] + .4, q.emitter[1] - .7), n, halign='left', fontsize=11)
L(d, (1.8, Q2.emitter[1] - 1.1), T('(a) bipolar kaskod', '(a) bipolar cascode'), fontsize=10, color=GRY)
M1, M2 = ncas(d, 8.4, 0); YT = 4.0
P3 = PFet(d, (M1.drain[0], YT), a='source'); bias(d, P3.gate, '$V_{b3}$'); d.add(elm.Line().at(P3.drain).toy(M1.drain[1]))
d.add(elm.Resistor().at(P3.source).up(1.3).label('$R_S$', loc='bottom', color=GRN).color(GRN)); rail(d, 7.8, 9.0, YT + 1.3)
L(d, (P3.source[0] + .35, P3.source[1] - .9), '$M_3$', halign='left', fontsize=11); outd(d, (M1.drain[0], M1.drain[1] + .4))
L(d, (8.6, M2.source[1] - 1.1), T('(b) ders sonu sorusu: $A_v$ = ?', '(b) end-of-lecture question: $A_v$ = ?'), fontsize=10, color=GRY)
save_sd(d, str(OUT / f"e2-03-bjt-soru{SUF}.svg"))

# 5) Kazanç karşılaştırması
gm = 5e-3; ro = 4e3; Rn = (1 + gm * ro) * ro + ro; par = lambda a, b: a * b / (a + b)
Gx = gm * ro / (ro + ro / (1 + gm * ro))
rows = [(T('CS, ideal yük', 'CS, ideal load'), gm * ro), (T('kaskod, $R_D$ = 2 kΩ', 'cascode, $R_D$ = 2 kΩ'), Gx * par(2e3, Rn)),
        (T('kaskod, PMOS yük', 'cascode, PMOS load'), Gx * par(ro, Rn)), (T('kaskod, $R_S$ = 1 kΩ dejenere PMOS', 'cascode, PMOS with $R_S$ = 1 kΩ'), Gx * par((1 + gm * ro) * 1e3 + ro, Rn)),
        (T('kaskod, kaskod yük', 'cascode, cascode load'), Gx * par(Rn, Rn)), (T('kaskod, ideal yük', 'cascode, ideal load'), Gx * Rn)]
fig, ax = plt.subplots(figsize=(7.0, 3.4)); y = np.arange(len(rows))[::-1]
cols = [GRY, ACC, ACC, GRN, COB, GRY]
ax.barh(y, [r[1] for r in rows], color=cols, height=.6); ax.set_xscale('log')
for yi, r in zip(y, rows): ax.text(r[1] * 1.08, yi, DEC(f'{r[1]:.1f}' if r[1] < 100 else f'{r[1]:.0f}'), va='center', fontsize=9)
ax.set_yticks(y); ax.set_yticklabels([r[0] for r in rows], fontsize=9); ax.set_xlabel(T('|kazanç| (log)', '|gain| (log)')); ax.set_xlim(3, 1500); clean(ax)
ax.set_title(DEC(T('tüm transistörler: $g_m$ = 5 mS, $r_o$ = 4 kΩ ($g_m r_o$ = 20)', 'all transistors: $g_m$ = 5 mS, $r_o$ = 4 kΩ ($g_m r_o$ = 20)')), fontsize=10)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e2-03-kazanc{SUF}.svg"))
for r in rows: print(r[0], round(r[1], 2))
print('Gx', Gx, 'Rn', Rn)
