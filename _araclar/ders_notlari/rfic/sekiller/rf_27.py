"""RF-27 şekilleri: I/Q (tek yan bant) verici, I/Q dengesizliğinde imaj bastırma, karşılıklı karışma ve faz gürültüsü gereksinimi, osilatöre üç bakış."""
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

# 1) I/Q tek yan bant verici
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=1.0)
d.add(elm.Label().at((-0.2, 1.5)).label(r'$\cos\omega_m t$', loc='left'))
d.add(dsp.Arrow().at((0, 1.5)).right(1.4)); mi = d.add(dsp.Mixer().anchor('W'))
d.add(elm.Label().at((-0.2, -1.5)).label(r'$\sin\omega_m t$', loc='left'))
d.add(dsp.Arrow().at((0, -1.5)).right(1.4)); mq = d.add(dsp.Mixer().anchor('W'))
d.add(dsp.Arrow().at((mi.N[0], mi.N[1] + 0.9)).to(mi.N)); d.add(elm.Label().at((mi.N[0], mi.N[1] + 1.15)).label(r'$\cos\omega_0 t$ (I)'))
d.add(dsp.Arrow().at((mq.S[0], mq.S[1] - 0.9)).to(mq.S)); d.add(elm.Label().at((mq.S[0], mq.S[1] - 1.2)).label(r'$\sin\omega_0 t$ (Q)'))
s = d.add(dsp.SumSigma().at((mi.E[0] + 2.0, 0)).anchor('center'))
d.add(dsp.Line().at(mi.E).tox(s.N[0])); d.add(dsp.Arrow().to(s.N))
d.add(dsp.Line().at(mq.E).tox(s.S[0])); d.add(dsp.Arrow().to(s.S))
d.add(dsp.Arrow().at(s.E).right(1.4)); d.add(elm.Label().label(r'$\cos(\omega_0-\omega_m)t$', loc='right'))
save_sd(d, str(OUT / f"rf-27-ssb{SUF}.svg"))

# 2) İmaj bastırma oranı: kazanç ve faz hatası
th = np.linspace(0.05, 5, 300)
fig, ax = plt.subplots(figsize=(6.4, 3.3))
for e, ls in ((0.0, '-'), (0.01, '--'), (0.05, ':')):
    A = 1 + e; t = np.radians(th)
    irr = 10*np.log10((1 + 2*A*np.cos(t) + A*A)/(1 - 2*A*np.cos(t) + A*A))
    ax.plot(th, irr, color=COB, lw=2, ls=ls, label=T(f'kazanç hatası %{e*100:g}', f'gain error {e*100:g} %'))
ax.plot(1, 41.2, 'o', color=ACC); ax.annotate(dec('41.2 dB @ 1°'), (1, 41.2), xytext=(8, 4), textcoords='offset points', color=ACC, fontsize=9)
ax.set_xlabel(T('faz hatası (derece)', 'phase error (degrees)')); ax.set_ylabel(T('imaj bastırma (dB)', 'image rejection (dB)'))
ax.set_ylim(20, 60); ax.grid(alpha=0.3); ax.legend(fontsize=8)
save_mpl(fig, str(OUT / f"rf-27-irr{SUF}.svg"))

# 3) Karşılıklı karışma: LO eteği güçlü komşuyu isteneğin üstüne taşır
fig, axs = plt.subplots(1, 2, figsize=(7.4, 3.0))
x = np.linspace(-500, 500, 1001)
lo = -15*np.log10(1 + (x/2)**2)  # gösterim amaçlı etek
axs[0].plot(x, np.maximum(lo, -100), color=COB, lw=2); axs[0].set_title(T('LO spektrumu', 'LO spectrum'), fontsize=10)
axs[0].axvline(200, color=ACC, ls=':'); axs[0].plot(200, -60, 'o', color=ACC); axs[0].text(215, -55, '−60 dBc', color=ACC, fontsize=8); axs[0].text(210, -20, T('200 kHz\nofset', '200 kHz\noffset'), color=ACC, fontsize=8)
axs[0].set_xlabel(T('LO\'ya göre ofset (kHz)', 'offset from LO (kHz)')); axs[0].set_ylabel('dBc'); axs[0].set_ylim(-105, 5)
axs[1].bar([0], [0], width=60, color=COB); axs[1].bar([200], [60], width=60, color=GR)
axs[1].text(-40, 6, T('istenen', 'wanted'), ha='center', fontsize=8, color=COB); axs[1].text(200, 63, T('engelleyici\n+60 dB', 'blocker\n+60 dB'), ha='center', fontsize=8)
axs[1].annotate('', (20, 1), (180, 30), arrowprops=dict(arrowstyle='->', color=ACC))
axs[1].text(70, 30, T('LO eteği\nile karışır', 'mixes with\nLO skirt'), color=ACC, fontsize=8)
axs[1].set_xlim(-150, 350); axs[1].set_ylim(-10, 80); axs[1].set_xlabel(T('RF\'ye göre ofset (kHz)', 'offset from RF (kHz)')); axs[1].set_ylabel(T('bağıl dB', 'relative dB'))
axs[1].set_title(T('antendeki işaretler', 'signals at antenna'), fontsize=10)
for a in axs: a.grid(alpha=0.3)
fig.tight_layout(); save_mpl(fig, str(OUT / f"rf-27-karsilikli{SUF}.svg"))

# 4) Osilatöre üç bakış: tank + negatif R, halka, kutuplar
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=1.6)
d.add(elm.Line().at((0, 0)).right(4.5)); d.add(elm.Line().at((0, 2)).right(4.5))
d.add(elm.Inductor2(loops=3).at((0, 2)).down(2).label('$L$', loc='bottom'))
d.add(elm.Capacitor().at((1.5, 2)).down(2).label('$C$', loc='bottom'))
d.add(elm.Resistor().at((3, 2)).down(2).label('$R_p$', loc='bottom'))
d.add(elm.Resistor().at((4.5, 2)).down(2).color(ACC).label('$-R$', loc='bottom', color=ACC))
d.add(elm.Label().at((2.25, -0.9)).label(T('(a) tank + negatif direnç', '(a) tank + negative resistance'), fontsize=10))
x0 = 7.0
amps = [d.add(dsp.Amp().right().at((x0 + 1.8*i, 1)).anchor('input')) for i in range(3)]
for i in range(2): d.add(elm.Line().at(amps[i].out).to(amps[i+1].input))
d.add(elm.Line().at(amps[2].out).right(0.4)); d.add(elm.Line().up(1.1)); d.add(elm.Line().tox(x0 - 0.4)); d.add(elm.Line().down(1.1)); d.add(elm.Line().to(amps[0].input))
for i in range(3): d.add(elm.Label().at(((amps[i].input[0]+amps[i].out[0])/2, amps[i].input[1] - 0.75)).label('$d$', fontsize=10))
d.add(elm.Label().at((x0 + 2.4, -0.9)).label(T('(b) halka: f = 1/(2Nd)', '(b) ring: f = 1/(2Nd)'), fontsize=10))
save_sd(d, str(OUT / f"rf-27-osil{SUF}.svg"))

fig, ax = plt.subplots(figsize=(3.2, 3.0))
ax.axhline(0, color=GR, lw=1); ax.axvline(0, color=GR, lw=1)
ax.plot([0, 0], [1, -1], 'x', color=COB, ms=10, mew=2.5, label=T('jω ekseninde: sabit genlik', 'on jω axis: constant amplitude'))
ax.plot([0.3, 0.3], [1, -1], 'x', color=ACC, ms=10, mew=2.5, label=T('sağ yarı düzlem: büyür', 'right half plane: grows'))
ax.set_xlim(-1, 1); ax.set_ylim(-1.5, 1.5); ax.set_xlabel('σ'); ax.set_ylabel('jω'); ax.set_xticks([]); ax.set_yticks([])
ax.set_title(T('(c) kutuplar', '(c) poles'), fontsize=10); ax.legend(fontsize=7, loc='upper center', bbox_to_anchor=(0.5, -0.12))
save_mpl(fig, str(OUT / f"rf-27-kutup{SUF}.svg"))
