"""RF-24 şekilleri: ayarlı LNA'nın kutuplanması, NF bütçesi (kanal ve L_g kaybı), gürültü iptalli geniş bant LNA'nın ilkesi."""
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
Fet = lambda d, xy, a='gate': d.add(elm.AnalogNFet().theta(0).at(xy).anchor(a).reverse())

# 1) Kutuplama
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=1.2)
d.add(elm.Ground().at((0, 0))); d.add(elm.SourceSin().up(1.8).at((0, 0)))
d.add(elm.Resistor().right(1.3).label('$R_S$', loc='top'))
d.add(elm.Capacitor().right(1.2).label('$C_B$', loc='top'))
d.add(elm.Inductor2(loops=3).right(1.4).label('$L_g$', loc='top')); gnode = d.add(elm.Dot())
q1 = Fet(d, (gnode.center[0] + 1.2, 1.8)); d.add(elm.Line().at(gnode.center).to(q1.gate))
d.add(elm.Inductor2(loops=3).at(q1.source).down(1.1).label('$L_s$', loc='bottom')); d.add(elm.Ground())
d.add(elm.Line().at(q1.drain).up(0.4)); m = d.add(elm.Dot())
q2 = Fet(d, m.center, 'source')
d.add(elm.Line().at(q2.gate).left(0.3)); d.add(elm.Label().label('$V_b$', loc='left'))
d.add(elm.Line().at(q2.drain).up(0.4)); o = d.add(elm.Dot())
d.add(elm.Inductor2(loops=3).up(1.3).label('$L_d$', loc='bottom')); d.add(elm.Vdd().label('$V_{DD}$'))
d.add(elm.Line().at(o.center).right(1.0)); d.add(elm.Dot(open=True).label('$v_{out}$', loc='right'))
# bias: RB from gate node up-left to mirror
d.add(elm.Resistor().at(gnode.center).up(2.6).label(T('$R_B$ (büyük)', '$R_B$ (large)'), loc='bottom').color(ACC)); bn = d.add(elm.Dot())
qb = d.add(elm.AnalogNFet().theta(0).anchor('drain').at((bn.center[0] - 2.4, bn.center[1] + 0.6)).reverse())
top = (qb.drain[0], qb.drain[1] + 0.5)
d.add(elm.Line().at(bn.center).to((bn.center[0], top[1]))); d.add(elm.Line().to(top))
d.add(elm.Line().at(qb.drain).to(top))
d.add(elm.Line().at(qb.gate).left(0.4)); d.add(elm.Line().up(top[1] - qb.gate[1])); d.add(elm.Line().to(top)); d.add(elm.Dot().at(top))
d.add(elm.SourceI().at(top).up(1.2).label(r'$I_B/100$', loc='bottom')); d.add(elm.Vdd())
d.add(elm.Ground().at(qb.source))
d.add(elm.Label().at((qb.center[0] - 1.7, qb.center[1])).label('$M_B$ (W/100)', fontsize=10))
save_sd(d, str(OUT / f"rf-24-kutup{SUF}.svg"))

# 2) NF bütçesi
cases = [(T('kanal, γ = 2/3', 'channel, γ = 2/3'), 0.23), (T('kanal, γ = 2', 'channel, γ = 2'), 0.64),
         (T('γ = 2/3 + $L_g$ (Q = 20)', 'γ = 2/3 + $L_g$ (Q = 20)'), 1.88), (T('γ = 2 + $L_g$ (Q = 20)', 'γ = 2 + $L_g$ (Q = 20)'), 2.17),
         (T('γ = 2/3 + $L_g$ (Q = 10)', 'γ = 2/3 + $L_g$ (Q = 10)'), 3.08), (T('γ = 2 + $L_g$ (Q = 10)', 'γ = 2 + $L_g$ (Q = 10)'), 3.30)]
fig, ax = plt.subplots(figsize=(6.4, 3.0)); y = np.arange(len(cases))
ax.barh(y, [c[1] for c in cases], color=[COB, COB, ACC, ACC, ACC, ACC], height=0.6)
for i, c in enumerate(cases):
    ax.text(c[1] + 0.05, i, (f'{c[1]:.2f} dB').replace('.', ',' if LANG == 'tr' else '.'), va='center', fontsize=9)
ax.set_yticks(y); ax.set_yticklabels([c[0] for c in cases], fontsize=9); ax.invert_yaxis(); ax.set_xlim(0, 3.9)
ax.set_xlabel('NF (dB)'); ax.grid(alpha=0.3, axis='x')
ax.set_title(T('$g_m$ = 10 mS, $f_T$ = 7,96 GHz, f = 1,59 GHz, $R_S$ = 50 Ω, $L_g$ = 49 nH', '$g_m$ = 10 mS, $f_T$ = 7.96 GHz, f = 1.59 GHz, $R_S$ = 50 Ω, $L_g$ = 49 nH'), fontsize=8)
save_mpl(fig, str(OUT / f"rf-24-butce{SUF}.svg"))

# 3) Gürültü iptali (ilke)
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=1.2)
d.add(elm.Ground().at((0, 0))); d.add(elm.SourceSin().up(1.8).at((0, 0)))
d.add(elm.Resistor().right(1.4).label('$R_S$', loc='top')); X = d.add(elm.Dot().label('X', loc='bottom'))
d.add(elm.Line().right(0.6)); q = Fet(d, (X.center[0] + 0.6, 1.8))
d.add(elm.Ground().at(q.source))
d.add(elm.Line().at(q.drain).up(0.5)); Y = d.add(elm.Dot()); d.add(elm.Label().at((Y.center[0] + 0.3, Y.center[1] - 0.35)).label('Y'))
d.add(elm.Line().at(X.center).up(Y.center[1] + 1.0 - X.center[1])); d.add(elm.Resistor().right(Y.center[0] - X.center[0]).label('$R$', loc='top')); d.add(elm.Line().to(Y.center))
d.add(elm.Line().at(Y.center).right(2.6)); s = d.add(dsp.SumSigma().anchor('W'))
d.add(elm.Line().at(X.center).down(1.6)); d.add(elm.Line().right(2.0))
a = d.add(dsp.Amp().anchor('input').label('$-A$', loc='bottom', ofst=0.2))
d.add(elm.Line().at(a.out).to((s.S[0], a.out[1]))); d.add(dsp.Arrow().to(s.S))
d.add(dsp.Arrow().at(s.E).right(1.0).label('$v_{out}$', loc='right'))
d.add(elm.Label().at((Y.center[0] + 1.6, Y.center[1] + 0.45)).label(T('işaret: −, gürültü: +', 'signal: −, noise: +'), fontsize=9, color=GR))
d.add(elm.Label().at((X.center[0] - 1.5, X.center[1] + 0.75)).label(T('işaret: +, gürültü: +', 'signal: +, noise: +'), fontsize=9, color=GR))
save_sd(d, str(OUT / f"rf-24-iptal{SUF}.svg"))
