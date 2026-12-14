"""E2-07 şekilleri: toprağa akan referanstan kaynak izleyici kutuplaması (önceki sorunun cevabı), EKG ve şebeke gürültüsü, tek uçlu ve diferansiyel ölçüm, diferansiyel sinyal tanımı, transformatörle diferansiyel sinyal üretimi, bipolar ve MOS diferansiyel çift."""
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

def pcas(d, x, ytop, ybot, inp=False):
    """VDD'de M4 (alt PMOS), altında M3 (kaskod); M3 savağı ybot'a iner."""
    P4 = PFet(d, (x, ytop), a='source'); rail(d, x - .6, x + .6, ytop)
    (vin if inp else (lambda d, xy: bias(d, xy, '$V_{b4}$')))(d, P4.gate)
    P3 = PFet(d, (P4.drain[0], P4.drain[1] - .5), a='source'); d.add(elm.Line().at(P4.drain).toy(P3.source[1])); bias(d, P3.gate, '$V_{b3}$')
    d.add(elm.Line().at(P3.drain).toy(ybot))
    L(d, (x + .35, P4.source[1] - .9), '$M_4$', halign='left', fontsize=11); L(d, (x + .35, P3.source[1] - .9), '$M_3$', halign='left', fontsize=11)
    return P3, P4

NF = lambda d, xy, a='drain': d.add(elm.AnalogNFet().theta(0).at(xy).anchor(a))  # kapı sağda
PFr = lambda d, xy, a='source': d.add(elm.AnalogPFet().theta(0).at(xy).anchor(a))  # kapı sağda
lab = lambda d, xy, t, h='left', c=None, fs=11: L(d, xy, t, halign=h, fontsize=fs, **({'color': c} if c else {}))
def iref(d, xy, ytop, t='$I_{ref}$'):
    d.add(elm.SourceI().at(xy).up().toy(ytop).reverse().label(t, loc='bottom', color=GRN).color(GRN)); rail(d, xy[0] - .6, xy[0] + .6, ytop)
def ndiode(d, x, y=0, name='$M_1$'):
    """Kapısı sağda diyot bağlı NMOS; savak düğümü Dn = (x, y+.5)."""
    M = NF(d, (x, y)); d.add(elm.Ground().at(M.source)); lab(d, (x - .35, y - .9), name, 'right')
    d.add(elm.Line().at(M.drain).up(.5)); Dn = d.here; d.add(elm.Dot())
    gx = M.gate[0] + .4; d.add(elm.Line().at(M.gate).tox(gx)); d.add(elm.Line().toy(Dn[1])); d.add(elm.Line().tox(x))
    d.add(elm.Dot().at((gx, M.gate[1]))); return M, Dn, gx

Nr = lambda d, xy, a='collector': d.add(elm.BjtNpn(circle=True).theta(0).at(xy).anchor(a).reverse())  # baz sağda

# 1) Önceki sorunun cevabı
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
YT = 3.2
P3 = PFr(d, (0, YT)); lab(d, (-.35, YT - .9), '$M_3$', 'right')
d.add(elm.Line().at(P3.drain).toy(.5)); A = d.here; d.add(elm.Dot())
g3 = P3.gate[0] + .4; d.add(elm.Line().at(P3.gate).tox(g3)); d.add(elm.Line().toy(A[1])); d.add(elm.Line().tox(0)); d.add(elm.Dot().at((g3, P3.gate[1])))
d.add(elm.SourceI().at(A).down(1.6).label('$I_{ref}$', loc='bottom', color=GRN).color(GRN)); d.add(elm.Ground())
P4 = PFet(d, (3.0, YT), a='source'); lab(d, (3.35, YT - .9), '$M_4$'); d.add(elm.Line().at(P3.gate).tox(P4.gate[0]))
M5, Dn, g5 = ndiode(d, 3.0, -.4, '$M_5$'); d.add(elm.Line().at(P4.drain).toy(Dn[1]))
M2 = Fet(d, (6.4, -.4), a='drain'); d.add(elm.Ground().at(M2.source)); lab(d, (6.75, -1.3), '$M_2$'); d.add(elm.Line().at(M5.gate).tox(M2.gate[0]))
S = Fet(d, (6.4, 1.0), a='source'); d.add(elm.Line().at(M2.drain).toy(S.source[1])); d.add(elm.Line().at(S.drain).toy(YT)); vin(d, S.gate); lab(d, (6.75, 1.65), '$M_1$')
outd(d, (6.4, .3)); rail(d, -.6, 6.9, YT)
lab(d, (3.2, -3.0), T('PMOS ile kopyala, sonra NMOS ile tekrar kopyala', 'copy with PMOS, then copy again with NMOS'), 'center', c=GRY, fs=10)
save_sd(d, str(OUT / f"e2-07-cevap{SUF}.svg"))

# 2) EKG: tek uçlu ve diferansiyel ölçüm
def ecg(t):
    ph = t % 1.0; g = lambda m, s, a: a * np.exp(-((ph - m) / s)**2)
    return g(.2, .025, .15) - g(.33, .008, .15) + g(.35, .01, 1.0) - g(.37, .008, .25) + g(.6, .045, .3)
t = np.linspace(0, 3, 6000); s = 2 * ecg(t)          # mV
n = 4 * np.sin(2 * np.pi * 50 * t)                  # mV, VARSAYIM
fig, ax = plt.subplots(3, 1, figsize=(6.6, 5.2), sharex=True)
ax[0].plot(t, s, color=COB, lw=1.4); ax[0].set_title(T('(a) kalpten gelen sinyal (≈ 2 mV)', '(a) signal from the heart (≈ 2 mV)'), fontsize=10, loc='left')
ax[1].plot(t, s + n, color=ACC, lw=.6); ax[1].set_title(T('(b) tek uçlu ölçüm: sinyal + 50 Hz şebeke gürültüsü (4 mV, VARSAYIM)', '(b) single-ended: signal + 50 Hz mains noise (4 mV, ASSUMPTION)'), fontsize=10, loc='left')
ax[2].plot(t, s, color=GRN, lw=1.4); ax[2].set_title(T('(c) diferansiyel: $V_1 - V_2$, ortak gürültü sadeleşir', '(c) differential: $V_1 - V_2$, common noise cancels'), fontsize=10, loc='left')
for a in ax: a.set_ylabel('mV'); clean(a)
ax[2].set_xlabel(T('zaman (s)', 'time (s)'))
if LANG == 'tr':
    for a in ax: a.xaxis.set_major_formatter(plt.FuncFormatter(lambda v, p: DEC(f'{v:g}')))
fig.tight_layout(); save_mpl(fig, str(OUT / f"e2-07-ekg{SUF}.svg"))

# 3) Diferansiyel sinyal tanımı
tt = np.linspace(0, 2, 400); w = 2 * np.pi * tt
fig, ax = plt.subplots(1, 2, figsize=(7.4, 2.9), sharey=True)
ax[0].plot(tt, 1 + .5 * np.sin(w), color=COB, lw=2, label='$V_1$'); ax[0].plot(tt, 1 - .5 * np.sin(w), color=ACC, lw=2, label='$V_2$'); ax[0].axhline(1, color=GRY, ls='--', lw=1)
ax[0].text(2.02, 1.03, '$V_{CM}$', color=GRY, fontsize=10); ax[0].set_title(T('diferansiyel', 'differential'), fontsize=11)
ax[1].plot(tt, 1.2 + .5 * np.sin(w), color=COB, lw=2); ax[1].plot(tt, .7 - .5 * np.sin(w), color=ACC, lw=2)
ax[1].axhline(1.2, color=COB, ls='--', lw=.8); ax[1].axhline(.7, color=ACC, ls='--', lw=.8); ax[1].set_title(T('diferansiyel değil (DC seviyeleri farklı)', 'not differential (different DC levels)'), fontsize=11)
ax[0].legend(frameon=False, loc='upper right', ncol=2); ax[0].set_ylim(0, 2)
for a in ax: a.set_xticks([]); a.set_yticks([]); clean(a); a.set_xlabel(T('zaman', 'time'))
fig.tight_layout(); save_mpl(fig, str(OUT / f"e2-07-fark{SUF}.svg"))

# 4) Mikrofon, transformatör ve gürültü noktaları
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
Mc = d.add(elm.Mic().at((0, 1.6)).anchor('in1')); lab(d, (-.6, 2.4), T('mikrofon', 'microphone'), 'center', fs=10); d.add(elm.Line().at(Mc.in2).down(.4)); d.add(elm.Ground())
d.add(elm.Line().at((0, 1.6)).right(2.4)); Tr = d.add(elm.Transformer(t1=4, t2=4).anchor('p1'))
d.add(elm.Line().at(Tr.p2).left(.6)); d.add(elm.Ground())
for p, t_ in ((Tr.s1, '$V_1$'), (Tr.s2, '$V_2$')):
    d.add(elm.Line().at(p).right(2.4)); d.add(elm.Dot(open=True)); lab(d, (p[0] + 2.6, p[1]), t_)
L(d, (1.2, 2.2), '① 50/60 Hz', color=ACC, fontsize=10)
d.add(elm.Line().at((1.2, 2.0)).toy(1.75).color(ACC).linestyle('--'))
L(d, (Tr.s1[0] + 1.4, .8), '② 50/60 Hz', color=ACC, fontsize=10, halign='left')
for p in (Tr.s1, Tr.s2): d.add(elm.Line().at((p[0] + 1.2, .8 + (.2 if p is Tr.s1 else -.2))).toy(p[1] + (-.15 if p is Tr.s1 else .15)).color(ACC).linestyle('--'))
lab(d, (2.4, -1.2), T('① tek hatta: gürültü sinyale karışır.\n② iki hatta eşit: farkta sadeleşir.', '① on the single line: noise corrupts the signal.\n② equally on both lines: cancels in the difference.'), 'center', c=GRY, fs=10)
save_sd(d, str(OUT / f"e2-07-trafo{SUF}.svg"))

# 5) Diferansiyel çift: bipolar ve MOS
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
YT = 2.6
Q1 = Npn(d, (0, 0)); Q2 = Nr(d, (2.4, 0))
for Q, x, nm, o in ((Q1, 0, '$Q_1$', 'X'), (Q2, 2.4, '$Q_2$', 'Y')):
    d.add(elm.Resistor().at(Q.collector).up().toy(YT).label('$R_C$', loc='bottom' if x == 0 else 'top'))
    d.add(elm.Dot().at(Q.collector)); d.add(elm.Line().at(Q.collector).right(.6 if x else -.6)); d.add(elm.Dot(open=True)); lab(d, (x + (.8 if x else -.8), Q.collector[1]), o, 'left' if x else 'right')
lab(d, (Q1.base[0] - .45, Q1.base[1]), '$V_{in1}$', 'right', c=ACC); lab(d, (Q2.base[0] + .45, Q2.base[1]), '$V_{in2}$', 'left', c=ACC); lab(d, (.55, -1.3), '$Q_1$'); lab(d, (1.85, -1.3), '$Q_2$', 'right')
d.add(elm.Line().at(Q1.base).left(.3)); d.add(elm.Dot(open=True)); d.add(elm.Line().at(Q2.base).right(.3)); d.add(elm.Dot(open=True))
d.add(elm.Line().at(Q1.emitter).down(.4)); d.add(elm.Line().tox(Q2.emitter[0])); d.add(elm.Line().toy(Q1.emitter[1])); d.add(elm.Dot().at((1.2, Q1.emitter[1] - .4)))
d.add(elm.SourceI().at((1.2, Q1.emitter[1] - .4)).down(1.5).label('$I_{EE}$', loc='bottom')); d.add(elm.Ground())
rail(d, -.6, 3.0, YT, '$V_{CC}$')
X = 7.4
M1 = Fet(d, (X, 0), a='drain'); M2 = NF(d, (X + 2.4, 0))
for M, x, o in ((M1, X, 'X'), (M2, X + 2.4, 'Y')):
    d.add(elm.Resistor().at(M.drain).up().toy(YT).label('$R_D$', loc='bottom' if x == X else 'top'))
    d.add(elm.Dot().at(M.drain)); d.add(elm.Line().at(M.drain).right(.6 if x != X else -.6)); d.add(elm.Dot(open=True)); lab(d, (x + (.8 if x != X else -.8), M.drain[1]), o, 'left' if x != X else 'right')
lab(d, (X + .25, -1.2), '$M_1$'); lab(d, (X + 2.15, -1.2), '$M_2$', 'right')
d.add(elm.Line().at(M1.gate).left(.3)); d.add(elm.Dot(open=True)); lab(d, (M1.gate[0] - .45, M1.gate[1]), '$V_{in1}$', 'right', c=ACC)
d.add(elm.Line().at(M2.gate).right(.3)); d.add(elm.Dot(open=True)); lab(d, (M2.gate[0] + .45, M2.gate[1]), '$V_{in2}$', c=ACC)
d.add(elm.Line().at(M1.source).down(.4)); d.add(elm.Line().tox(M2.source[0])); d.add(elm.Line().toy(M1.source[1])); d.add(elm.Dot().at((X + 1.2, M1.source[1] - .4)))
d.add(elm.SourceI().at((X + 1.2, M1.source[1] - .4)).down(1.5).label('$I_{SS}$', loc='bottom')); d.add(elm.Ground())
rail(d, X - .6, X + 3.0, YT)
lab(d, (1.2, -4.9), T('(a) bipolar', '(a) bipolar'), 'center', c=GRY, fs=10); lab(d, (X + 1.2, -4.9), '(b) MOS', 'center', c=GRY, fs=10)
save_sd(d, str(OUT / f"e2-07-cift{SUF}.svg"))
