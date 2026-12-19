"""RF-25 şekilleri: alıcı-verici blok diyagramı, Gilbert hücresi, kare dalga LO ile anahtarlamalı karıştırmanın spektrumu."""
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

# 1) Alıcı-verici
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=1.0)
d.add(dsp.Antenna().at((0, 0)))
d.add(dsp.Line().at((0, 0)).down(0.8)); sw = d.add(dsp.Box(w=1.6, h=0.9).anchor('N').label(T('dupleks', 'duplexer'), fontsize=9))
d.add(dsp.Arrow().at(sw.E).right(0.8)); d.add(dsp.Amp().anchor('input').label('LNA', loc='bottom', ofst=0.15))
d.add(dsp.Arrow().right(0.6)); d.add(dsp.Filter(response='bp').anchor('W').label(T('imaj\nfiltresi', 'image\nfilter'), loc='bottom', ofst=0.15))
d.add(dsp.Arrow().right(0.6)); m1 = d.add(dsp.Mixer().anchor('W'))
d.add(dsp.Arrow().at(m1.E).right(0.9).label(T('IF / taban bant', 'IF / baseband'), loc='right'))
d.add(dsp.Arrow().at((m1.S[0], m1.S[1] - 1.0)).to(m1.S)); d.add(elm.Label().at((m1.S[0], m1.S[1] - 1.3)).label('LO'))
y = sw.S[1] - 2.2
d.add(dsp.Line().at(sw.S).to((sw.S[0], y)))
x0 = m1.E[0] + 0.9
wid = m1.E[0] - m1.W[0]
m2 = d.add(dsp.Mixer().right().at((x0 - 0.9 - wid, y)).anchor('W'))
d.add(dsp.Arrow().at((x0, y)).to(m2.E)); d.add(elm.Label().at((x0 - 0.45, y + 0.3)).label('IF'))
d.add(dsp.Arrow().at((m2.S[0], m2.S[1] - 1.0)).to(m2.S)); d.add(elm.Label().at((m2.S[0], m2.S[1] - 1.3)).label('LO'))
pa = d.add(dsp.Amp().left().at((m2.W[0] - 0.8, y)).anchor('input').label('PA', loc='bottom', ofst=0.15))
d.add(dsp.Arrow().at(m2.W).to(pa.input))
d.add(dsp.Arrow().at(pa.out).to((sw.S[0], y)))
d.add(elm.Label().at((m1.E[0] + 2.4, 0.6)).label(T('alıcı (Rx)', 'receiver (Rx)'), fontsize=10, color=GR))
d.add(elm.Label().at((m2.E[0] + 2.4, y + 0.6)).label(T('verici (Tx)', 'transmitter (Tx)'), fontsize=10, color=GR))
save_sd(d, str(OUT / f"rf-25-trx{SUF}.svg"))

# 2) Gilbert hücresi
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=1.2)
R = lambda xy: d.add(elm.AnalogNFet().theta(0).at(xy).reverse())
N = lambda xy: d.add(elm.AnalogNFet().theta(0).at(xy))
m1 = R((2, 3.0)); m2 = N((6, 3.0))
d.add(elm.Line().at(m1.source).to((2, 0.8))); d.add(elm.Line().to((6, 0.8))); d.add(elm.Line().to(m2.source))
d.add(elm.Dot().at((4, 0.8))); d.add(elm.SourceI().at((4, 0.8)).down(1.3).label('$I_0$', loc='bottom')); d.add(elm.Ground())
d.add(elm.Line().at(m1.gate).left(0.3)); d.add(elm.Label().label('$V_{RF}^+$', loc='left'))
d.add(elm.Line().at(m2.gate).right(0.3)); d.add(elm.Label().label('$V_{RF}^-$', loc='right'))
m3 = R((0.8, 6.0)); m4 = N((2.8, 6.0)); m5 = R((5.2, 6.0)); m6 = N((7.2, 6.0))
for a, b, c in ((m3, m4, 2), (m5, m6, 6)):
    d.add(elm.Line().at(a.source).to((a.source[0], 3.6))); d.add(elm.Line().to((b.source[0], 3.6))); d.add(elm.Line().to(b.source))
    d.add(elm.Line().at((c, 3.0)).to((c, 3.6))); d.add(elm.Dot().at((c, 3.6)))
d.add(elm.Line().at(m4.gate).to(m5.gate)); d.add(elm.Dot().at((4, m4.gate[1]))); d.add(elm.Line().at((4, m4.gate[1])).down(0.5)); d.add(elm.Label().label('$V_{LO}^-$', loc='bottom'))
d.add(elm.Line().at(m3.gate).left(0.3)); d.add(elm.Label().label('$V_{LO}^+$', loc='left'))
d.add(elm.Line().at(m6.gate).right(0.3)); d.add(elm.Label().label('$V_{LO}^+$', loc='right'))
d.add(elm.Line().at(m4.drain).up(0.4)); d.add(elm.Line().to((7.2, 6.4))); d.add(elm.Line().to(m6.drain)); d.add(elm.Dot().at((7.2, 6.4)))
d.add(elm.Line().at(m3.drain).up(0.9)); d.add(elm.Line().to((5.2, 6.9))); d.add(elm.Line().to(m5.drain)); d.add(elm.Dot().at((0.8, 6.9)))
d.add(elm.Resistor().at((0.8, 6.9)).up(1.4).label('$R$', loc='bottom')); d.add(elm.Resistor().at((7.2, 6.4)).up(1.9).label('$R$', loc='top'))
d.add(elm.Line().at((0.8, 8.3)).to((7.2, 8.3))); d.add(elm.Vdd().at((4, 8.3)).label('$V_{DD}$'))
d.add(elm.Line().at((0.8, 6.9)).left(0.8)); d.add(elm.Dot(open=True).label('$v_o^+$', loc='left'))
d.add(elm.Line().at((7.2, 6.4)).right(0.8)); d.add(elm.Dot(open=True).label('$v_o^-$', loc='right'))
for m, t in ((m1, '$M_1$'), (m3, '$M_3$'), (m5, '$M_5$')):
    d.add(elm.Label().at((m.center[0] + 0.55, m.center[1] + 0.1)).label(t, fontsize=9, color=GR))
for m, t in ((m2, '$M_2$'), (m4, '$M_4$'), (m6, '$M_6$')):
    d.add(elm.Label().at((m.center[0] - 0.55, m.center[1] + 0.1)).label(t, fontsize=9, color=GR))
save_sd(d, str(OUT / f"rf-25-gilbert{SUF}.svg"))

# 3) Anahtarlamalı karıştırma spektrumu
fLO, fIF = 1.0, 0.25; fRF = fLO + fIF
fig, ax = plt.subplots(figsize=(6.8, 3.0))
lines = []
for n in (1, 3, 5):
    c = 2/(n*np.pi)
    for f in (n*fLO - fRF, n*fLO + fRF):
        lines.append((abs(f), c, n))
for f, c, n in lines:
    ax.vlines(f, 0, c, color=COB if n == 1 else (ACC if n == 3 else GR), lw=2.5)
    ax.text(f, c + 0.02, ('{:.3f}'.format(c)).replace('.', ',' if LANG == 'tr' else '.'), ha='center', fontsize=8)
ax.set_xticks([0.25, 1.75, 2.25, 3.75, 4.25, 6.25])
ax.set_xticklabels(['$f_{IF}$', '$3f_{LO}-f_{RF}$', '$f_{LO}+f_{RF}$', '$5f_{LO}-f_{RF}$', '$3f_{LO}+f_{RF}$', '$5f_{LO}+f_{RF}$'], fontsize=8, rotation=35, ha='right')
ax.set_xlim(-0.2, 6.7); ax.set_ylim(0, 0.8); ax.set_ylabel(T('genlik (RF genliğine göre)', 'amplitude (relative to RF)'))
ax.set_xlabel(T('frekans ($f_{LO}$ = 1, $f_{RF}$ = 1,25)', 'frequency ($f_{LO}$ = 1, $f_{RF}$ = 1.25)'))
ax.grid(alpha=0.3, axis='y')
save_mpl(fig, str(OUT / f"rf-25-spektrum{SUF}.svg"))
