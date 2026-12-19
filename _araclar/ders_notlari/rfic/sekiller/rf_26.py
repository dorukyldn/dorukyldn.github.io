"""RF-26 şekilleri: dejenere RF katı, doğrudan dönüşümde LO sızıntısı, heterodin frekans planı ve imaj süzgecinin bastırması, süperheterodin zinciri."""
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

# 1) Dejenere RF katı
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=1.2)
m1 = d.add(elm.AnalogNFet().theta(0).at((0, 3)).reverse()); m2 = d.add(elm.AnalogNFet().theta(0).at((3, 3)))
d.add(elm.Inductor2(loops=3).at(m1.source).down(1.2).label('$L_s$', loc='top'))
d.add(elm.Line().to((1.5, m1.source[1] - 1.2)))
d.add(elm.Inductor2(loops=3).at(m2.source).down(1.2).label('$L_s$', loc='bottom'))
d.add(elm.Line().to((1.5, m2.source[1] - 1.2))); d.add(elm.Dot().at((1.5, m1.source[1] - 1.2)))
d.add(elm.SourceI().at((1.5, m1.source[1] - 1.2)).down(1.2).label('$I_0$', loc='bottom')); d.add(elm.Ground())
d.add(elm.Line().at(m1.gate).left(0.3)); d.add(elm.Label().label('$V_{RF}^+$', loc='left'))
d.add(elm.Line().at(m2.gate).right(0.3)); d.add(elm.Label().label('$V_{RF}^-$', loc='right'))
d.add(elm.Line().at(m1.drain).up(0.5)); d.add(elm.Label().label(T('LO dörtlüsüne', 'to LO quad'), loc='top', fontsize=9))
d.add(elm.Line().at(m2.drain).up(0.5)); d.add(elm.Label().label(T('LO dörtlüsüne', 'to LO quad'), loc='top', fontsize=9))
save_sd(d, str(OUT / f"rf-26-dejen{SUF}.svg"))

# 2) LO sızıntısı (doğrudan dönüşüm)
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=1.0)
d.add(dsp.Antenna().at((0, 0)))
d.add(dsp.Line().at((0, 0)).right(0.4)); d.add(dsp.Arrow().right(1.6).label('−100 dBm', loc='top', fontsize=9))
d.add(dsp.Amp().anchor('input').label('LNA, 20 dB', loc='bottom', ofst=0.15))
d.add(dsp.Arrow().right(1.2).label('−80 dBm', loc='top', fontsize=9)); mx = d.add(dsp.Mixer().anchor('W'))
d.add(dsp.Arrow().at(mx.E).right(1.0).label('DC', loc='right'))
d.add(dsp.Arrow().at((mx.S[0], mx.S[1] - 1.6)).to(mx.S)); d.add(elm.Label().at((mx.S[0], mx.S[1] - 1.9)).label('LO, 0 dBm'))
d.add(elm.Arc2(arrow='->', k=-0.5).at((mx.S[0] - 0.05, mx.S[1] - 1.1)).to((mx.W[0] - 0.7, mx.W[1] - 0.05)).color(ACC).linestyle('--'))
d.add(elm.Label().at((mx.W[0] - 2.0, mx.S[1] - 1.3)).label(T('sızıntı, −60 dB', 'leakage, −60 dB'), fontsize=9, color=ACC))
save_sd(d, str(OUT / f"rf-26-sizinti{SUF}.svg"))

# 3) Heterodin frekans planı + Q=5 süzgeç
f = np.linspace(0.6, 1.2, 600); f0, Q = 1.0, 5
H = 20*np.log10(1/np.sqrt(1 + Q**2*(f/f0 - f0/f)**2))
fig, ax = plt.subplots(figsize=(6.6, 3.2))
ax.plot(f, H, color=COB, lw=2, label=T('imaj süzgeci (tek rezonatör, Q = 5)', 'image filter (single resonator, Q = 5)'))
ax.plot(f, 3*H, color=COB, lw=1.4, ls='--', label=T('üç rezonatör', 'three resonators'))
for x, lab, c in ((1.0, 'RF', ACC), (0.9, 'LO', GR), (0.8, T('imaj', 'image'), ACC)):
    ax.axvline(x, color=c, lw=1, ls=':'); ax.text(x, 2.2, lab, ha='center', fontsize=9, color=c)
ax.plot(0.8, 20*np.log10(1/np.sqrt(1 + 25*(0.8 - 1.25)**2)), 'o', color=ACC)
ax.annotate('−7,8 dB' if LANG == 'tr' else '−7.8 dB', (0.8, -7.8), xytext=(-48, -4), textcoords='offset points', fontsize=9, color=ACC)
ax.plot(0.8, -23.5, 'o', color=ACC); ax.annotate('−23,5 dB' if LANG == 'tr' else '−23.5 dB', (0.8, -23.5), xytext=(-56, -4), textcoords='offset points', fontsize=9, color=ACC)
ax.set_xlabel(T('frekans (GHz)', 'frequency (GHz)')); ax.set_ylabel('dB'); ax.set_ylim(-40, 6); ax.grid(alpha=0.3); ax.legend(fontsize=8, loc='lower right')
save_mpl(fig, str(OUT / f"rf-26-imaj{SUF}.svg"))

# 4) Süperheterodin zinciri
d = schemdraw.Drawing(show=False); d.config(fontsize=10, unit=0.8)
d.add(dsp.Antenna().at((0, 0))); d.add(dsp.Line().at((0, 0)).right(0.5))
d.add(dsp.Amp().anchor('input').label('LNA', loc='bottom', ofst=0.1))
for fin, flo, fout in (('1 GHz', '0.9 GHz', '100 MHz'), ('100 MHz', '90 MHz', '10 MHz'), ('10 MHz', '9 MHz', '1 MHz')):
    d.add(dsp.Arrow().right(0.5)); d.add(dsp.Filter(response='bp').anchor('W'))
    d.add(dsp.Arrow().right(0.5)); m = d.add(dsp.Mixer().anchor('W'))
    d.add(dsp.Arrow().at((m.S[0], m.S[1] - 0.9)).to(m.S)); d.add(elm.Label().at((m.S[0], m.S[1] - 1.15)).label(dec(flo), fontsize=9))
    d.add(dsp.Line().at(m.E).right(0.7)); d.add(elm.Label().at((m.E[0] + 0.7, m.E[1] + 0.45)).label(dec(fout), fontsize=9, color=COB))
    d.add(dsp.Line().right(0.4))
d.add(dsp.Arrow().right(0.5)); d.add(dsp.Box(w=1.2, h=0.8).anchor('W').label('ADC', fontsize=9))
save_sd(d, str(OUT / f"rf-26-superhet{SUF}.svg"))
