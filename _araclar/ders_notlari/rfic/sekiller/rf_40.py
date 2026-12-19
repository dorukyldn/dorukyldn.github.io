"""RF-40 şekilleri: dersin haritası olarak alıcı-verici blok diyagramı, harmonik ve IM3 eğimleri ile geri çekilme."""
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

# 1) Alıcı-verici: ders numaralarıyla
d = schemdraw.Drawing(show=False); d.config(fontsize=10, unit=1.0)
yR, yT, yS = 0.0, -2.4, -4.6
dp = d.add(dsp.Box(w=1.3, h=3.4).at((0, 0.7)).anchor('N').label(T('ayırıcı', 'duplexer'), fontsize=9))
d.add(dsp.Line().at(dp.N).up(0.4)); d.add(elm.Antenna())
d.add(dsp.Arrow().at((dp.E[0], yR)).right(0.6))
lna = d.add(dsp.Amp().right().anchor('input').label('LNA', loc='top', fontsize=9))
d.add(dsp.Arrow().at(lna.out).right(0.6))
irf = d.add(dsp.Filter(response='bp').right().anchor('W'))
d.add(dsp.Arrow().at(irf.E).right(0.6))
mx = d.add(dsp.Mixer().right().anchor('W'))
d.add(dsp.Arrow().at(mx.E).right(0.6)); d.add(elm.Label().label('I, Q → ADC', loc='right', fontsize=9))
d.add(elm.Label().at(((lna.input[0] + lna.out[0])/2, yR + 1.3)).label('22–24', fontsize=8, color=ACC))
d.add(elm.Label().at((irf.S[0], yR - 0.9)).label(T('imaj süzgeci 4–6, 26', 'image filter 4–6, 26'), fontsize=8, color=ACC))
d.add(elm.Label().at((mx.N[0], yR + 0.85)).label(T('I/Q karıştırıcı 25–27', 'I/Q mixer 25–27'), fontsize=8, color=ACC))
# Verici
up = d.add(dsp.Mixer().right().at((mx.W[0], yT)).anchor('W'))
d.add(dsp.Arrow().at((up.E[0] + 2.0, yT)).to(up.E)); d.add(elm.Label().at((up.E[0] + 2.05, yT)).label('DAC → I, Q', loc='right', fontsize=9))
pa = d.add(dsp.Amp().left().at((up.W[0] - 0.6, yT)).anchor('input').label('PA', loc='bottom', fontsize=9))
d.add(dsp.Arrow().at(up.W).to(pa.input))
d.add(dsp.Arrow().at(pa.out).tox(dp.E[0]))
d.add(elm.Label().at(((pa.input[0] + pa.out[0])/2, yT + 0.9)).label('37–39', fontsize=8, color=ACC))
# Sentezleyici
sy = d.add(dsp.Box(w=3.4, h=0.9).at((mx.S[0], yS)).anchor('center').label('VCO + PLL (2f₀), ÷2 → 0°/90°', fontsize=8))
d.add(elm.Label().at((sy.S[0], sy.S[1] - 0.3)).label('28–36', fontsize=8, color=ACC))
d.add(dsp.Arrow().at((mx.S[0], sy.N[1])).to(up.S))
d.add(dsp.Line().at((sy.E[0], yS)).right(0.6)); d.add(dsp.Line().toy(yR - 1.4)); d.add(dsp.Line().tox(mx.S[0] + 0.0))
d.add(dsp.Line().at((mx.S[0], yR - 1.4)).toy(mx.S[1] - 0.25)); d.add(dsp.Arrow().to(mx.S))
save_sd(d, str(OUT / f"rf-40-telsiz{SUF}.svg"))

# 2) Temel, 2. ve 3. harmonik eğimleri
pin = np.linspace(-30, 0, 100)
fig, ax = plt.subplots(figsize=(6.0, 3.1))
ax.plot(pin, 30 + pin, color=COB, lw=1.8, label=T('temel (1 dB/dB)', 'fundamental (1 dB/dB)'))
ax.plot(pin, 0 + 2*pin, color=GR, lw=1.4, ls='--', label=T('2. harmonik (2 dB/dB)', '2nd harmonic (2 dB/dB)'))
ax.plot(pin, -5 + 3*pin, color=ACC, lw=1.6, label=T('3. derece: 3f, IM3 (3 dB/dB)', '3rd order: 3f, IM3 (3 dB/dB)'))
ax.annotate('', xy=(-20, 10), xytext=(0, 10), arrowprops=dict(arrowstyle='->', color=GR))
ax.text(-10, 12, T('20 dB geri çekilme', '20 dB back-off'), ha='center', fontsize=8)
ax.set_xlabel(T('giriş gücü (dB, göreli)', 'input power (dB, relative)')); ax.set_ylabel(T('çıkış gücü (dBm, gösterim)', 'output power (dBm, illustrative)'))
ax.grid(alpha=0.3); ax.legend(fontsize=8, loc='lower right'); ax.set_ylim(-80, 40)
save_mpl(fig, str(OUT / f"rf-40-egim{SUF}.svg"))
