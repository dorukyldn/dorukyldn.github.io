"""RF-22 şekilleri: iki katlı zincirde gürültü (blok), ilk katın kazancına göre toplam gürültü faktörü, LNA giriş uyumlama adayları."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
import schemdraw, schemdraw.elements as elm
import schemdraw.dsp as dsp
schemdraw.use('matplotlib')
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/rfic/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GR = '#888888'
dec = (lambda s: s.replace('.', ',')) if LANG == 'tr' else (lambda s: s)

# 1) Kaskad blok: kaynak gürültüsü + katların eklediği gürültü
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=1.2)
d.add(dsp.Line().at((0, 0)).right(0.8).label('$N$', loc='top'))
s1 = d.add(dsp.SumSigma())
d.add(dsp.Arrow().at(s1.N).reverse().up(1.0).label(r'$(F_1-1)N$', loc='right').color(ACC))
d.add(dsp.Line().at(s1.E).right(0.8))
a1 = d.add(dsp.Amp().label(r'$G_1$', loc='bottom', ofst=0.25).anchor('input'))
d.add(dsp.Line().right(0.8))
s2 = d.add(dsp.SumSigma())
d.add(dsp.Arrow().at(s2.N).reverse().up(1.0).label(r'$(F_2-1)N$', loc='right').color(ACC))
d.add(dsp.Line().at(s2.E).right(0.8))
a2 = d.add(dsp.Amp().label(r'$G_2$', loc='bottom', ofst=0.25).anchor('input'))
d.add(dsp.Arrow().right(1.0).label(r'$N_{out}$', loc='right'))
save_sd(d, str(OUT / f"rf-22-blok{SUF}.svg"))

# 2) F, ilk katın kazancına göre (F1 = 2 dB, F2 = 10 dB)
G1dB = np.linspace(-12, 30, 300); F1 = 10**0.2; F2 = 10
F = F1 + (F2 - 1)/10**(G1dB/10)
fig, ax = plt.subplots(figsize=(6.4, 3.2))
ax.plot(G1dB, 10*np.log10(F), color=COB, lw=2, label=T('Friis: $F_1 + (F_2-1)/G_1$', 'Friis: $F_1 + (F_2-1)/G_1$'))
ax.axhline(2, color=GR, ls='--', lw=1); ax.text(-11.5, 0.8, T('ilk katın NF\'si (2 dB)', 'first-stage NF (2 dB)'), color=GR, fontsize=8, ha='left')
for g, lab in ((-10, '19,6 dB'), (10, '3,95 dB'), (20, '2,24 dB')):
    v = 10*np.log10(F1 + 9/10**(g/10)); ax.plot(g, v, 'o', color=ACC)
    ax.annotate(lab if LANG == 'tr' else lab.replace(',', '.'), (g, v), xytext=(8, 4), textcoords='offset points', fontsize=9, color=ACC)
ax.set_xlabel(T('ilk katın kazancı $G_1$ (dB)', 'first-stage gain $G_1$ (dB)')); ax.set_ylabel(T('toplam NF (dB)', 'total NF (dB)'))
ax.set_ylim(0, 22); ax.grid(alpha=0.3); ax.legend(fontsize=8, loc='upper right')
ax.set_title(T('$NF_1$ = 2 dB, $NF_2$ = 10 dB', '$NF_1$ = 2 dB, $NF_2$ = 10 dB'), fontsize=9)
save_mpl(fig, str(OUT / f"rf-22-friis{SUF}.svg"))

# 3) Giriş uyumlama adayları
Fet = lambda d, xy, a='gate': d.add(elm.AnalogNFet().theta(0).at(xy).anchor(a).reverse())
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=1.2)
def src(d, x0, rl='top'):
    d.add(elm.Ground().at((x0, 0))); d.add(elm.SourceSin().up(1.6).at((x0, 0)))
    d.add(elm.Resistor().right(1.4).label('$R_S$', loc=rl))
    return (x0 + 1.4, 1.6)
# (a) paralel R
p = src(d, 0); d.add(elm.Dot().at(p))
d.add(elm.Resistor().at(p).down(1.6).label('$R_S$', loc='bottom').color(ACC)); d.add(elm.Ground())
d.add(elm.Line().at(p).right(0.7)); q = Fet(d, (p[0] + 0.7, p[1]))
d.add(elm.Ground().at(q.source)); d.add(elm.Line().at(q.drain).up(0.5)); d.add(elm.Dot(open=True))
d.add(elm.Label().at((1.6, -1.4)).label(T('(a) paralel sonlandırma', '(a) shunt termination'), fontsize=10))
# (b) CG
x0 = 5.6; p = src(d, x0, 'bottom')
d.add(elm.Line().at(p).right(1.0)); m = d.add(elm.Dot())
d.add(elm.Line().at(m.center).up(0.6)); q = Fet(d, (m.center[0], m.center[1] + 0.6), 'source')
d.add(elm.Line().at(q.gate).left(0.3)); d.add(elm.Label().label('$V_b$', loc='left'))
d.add(elm.SourceI().at(m.center).down(1.6).reverse().label('$I_B$', loc='bottom')); d.add(elm.Ground())
d.add(elm.Line().at(q.drain).up(0.5)); d.add(elm.Dot(open=True))
d.add(elm.Label().at((x0 + 1.8, -1.4)).label(T('(b) ortak kapı: $1/g_m = R_S$', '(b) common gate: $1/g_m = R_S$'), fontsize=10))
# (c) şönt geri besleme
x0 = 11.6; p = src(d, x0)
d.add(elm.Line().at(p).right(0.7)); q = Fet(d, (p[0] + 0.7, p[1]))
d.add(elm.Ground().at(q.source)); d.add(elm.Line().at(q.drain).up(0.6)); n = d.add(elm.Dot()); d.add(elm.Line().right(0.6)); d.add(elm.Dot(open=True))
d.add(elm.Line().at(p).up(q.drain[1] + 0.6 + 0.9 - p[1])); d.add(elm.Resistor().right(n.center[0] - p[0]).label('$R_F$', loc='top').color(ACC)); d.add(elm.Line().to(n.center))
d.add(elm.Label().at((x0 + 2.0, -1.4)).label(T('(c) şönt geri besleme', '(c) shunt feedback'), fontsize=10))
# (d) endüktif dejenerasyon
x0 = 17.2; p = src(d, x0)
d.add(elm.Inductor2(loops=3).at(p).right(1.2).label('$L_g$', loc='top')); q = Fet(d, (p[0] + 1.2, p[1]))
d.add(elm.Inductor2(loops=3).at(q.source).down(1.0).label('$L_s$', loc='bottom')); d.add(elm.Ground())
d.add(elm.Line().at(q.drain).up(0.5)); d.add(elm.Dot(open=True))
d.add(elm.Label().at((x0 + 2.2, -1.4)).label(T('(d) endüktif dejenerasyon', '(d) inductive degeneration'), fontsize=10))
save_sd(d, str(OUT / f"rf-22-aday{SUF}.svg"))
