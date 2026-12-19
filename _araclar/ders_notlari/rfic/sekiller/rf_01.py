"""RF-01 şekilleri: cep telefonu alıcı-vericisi blok diyagramı, kaynak-dalga kılavuzu-yük yansıması, |Γ| eğrisi."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
import schemdraw, schemdraw.elements as elm, schemdraw.dsp as dsp
schemdraw.use('matplotlib')
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/rfic/img"
OUT.mkdir(parents=True, exist_ok=True)
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
def cx(e): return (e.W[0] + e.E[0]) / 2
def cy(e): return (e.N[1] + e.S[1]) / 2

# 1) Alıcı-verici blok diyagramı
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=1.5)
ant = dsp.Antenna().at((0, 1.2)); d += ant
d += dsp.Line().down(0.7).at((0, 1.2))
dup = dsp.Box(w=1.6, h=4.4).anchor('N').label(T('Dupleksör', 'Duplexer'), rotate=90); d += dup
yr, yt = -0.6, -3.6   # alıcı ve verici hatlarının yüksekliği
xr = 0.8
d += dsp.Line().right(0.6).at((xr, yr))
d += (lna := dsp.Amp()).label('LNA', 'bottom', ofst=0.15).color(COB)
d += dsp.Arrow().right(0.5)
d += dsp.Filter(response='bp').label(T('İmaj\nfiltresi*', 'Image\nfilter*'), 'top', ofst=0.1)
d += dsp.Arrow().right(0.5)
mr = dsp.Mixer().anchor('W').color(COB); d += mr
d += dsp.Arrow().right(0.5).at(mr.E)
d += (frx := dsp.Filter(response='lp')).label(T('Filtre', 'Filter'), 'top', ofst=0.1)
d += dsp.Arrow().right(0.5)
d += (adc := dsp.Box(w=1.2, h=0.9)).label('ADC')
d += dsp.Arrow().right(0.5)
bb = dsp.Box(w=1.8, h=(yr - yt) + 1.2).anchor('NW').at((d.here[0], yr + 0.6)).label(T('Temel bant\nişlemcisi', 'Baseband\nprocessor')); d += bb
# verici (sağdan sola): elemanlar alıcıdaki karşılıklarının altına, merkezden yerleştirilir
dac = dsp.Box(w=1.2, h=0.9).at((adc.W[0], yt)).anchor('W').label('DAC'); d += dac
ft = dsp.Filter(response='lp').at((frx.W[0], yt)).anchor('W').label(T('Filtre', 'Filter'), 'bottom', ofst=0.1); d += ft
mt = dsp.Mixer().at((mr.W[0], yt)).anchor('W').color(COB); d += mt
pa = dsp.Amp().left().at((lna.input[0], yt)).anchor('out').label('PA', 'bottom', ofst=0.15).color(ACC); d += pa
d += dsp.Arrow().at((bb.W[0], yt)).to(dac.E)
d += dsp.Arrow().at(dac.W).to(ft.E)
d += dsp.Arrow().at(ft.W).to(mt.E)
d += dsp.Arrow().at(mt.W).to(pa.input)
d += dsp.Arrow().at(pa.out).to((xr, yt))
# frekans sentezleyici
sx = (mr.S[0] + mt.N[0]) / 2
syn = dsp.Box(w=2.4, h=1.1).at((mr.E[0] + 1.7, (yr + yt) / 2)).anchor('center').label(T('Frekans\nsentezleyici\n(PLL)', 'Frequency\nsynthesizer\n(PLL)'), fontsize=9.5)
d += syn
d += dsp.Arrow().at((syn.W[0], (yr + yt) / 2 + 0.15)).to((mr.S[0], (yr + yt) / 2 + 0.15)).color(COB)
d += dsp.Arrow().up(mr.S[1] - ((yr + yt) / 2 + 0.15)).at((mr.S[0], (yr + yt) / 2 + 0.15)).color(COB)
d += dsp.Arrow().at((syn.W[0], (yr + yt) / 2 - 0.15)).to((mt.N[0], (yr + yt) / 2 - 0.15)).color(COB)
d += dsp.Arrow().down(((yr + yt) / 2 - 0.15) - mt.N[1]).at((mt.N[0], (yr + yt) / 2 - 0.15)).color(COB)
d += elm.Label().at((mr.S[0] - 0.15, mr.S[1] - 0.55)).label('LO$_{Rx}$', halign='right', fontsize=9, color=COB)
d += elm.Label().at((mt.N[0] - 0.15, mt.N[1] + 0.55)).label('LO$_{Tx}$', halign='right', fontsize=9, color=COB)
d += elm.Label().at((xr + 0.1, yr + 2.1)).label(T('Alıcı (Rx)', 'Receiver (Rx)'), halign='left', fontsize=10)
d += elm.Label().at((xr + 0.1, yt - 1.6)).label(T('Verici (Tx)', 'Transmitter (Tx)'), halign='left', fontsize=10)
d += dsp.Arrow().right(0.6).at(bb.E).label(T('Hoparlör', 'Speaker'), 'right', fontsize=9.5)
save_sd(d, str(OUT / f"rf-01-alici-verici{SUF}.svg"))

# 2) Kaynak - dalga kılavuzu - yük
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
d += (vs := elm.SourceSin().up().label('$V_S$'))
d += elm.Resistor().right().label('$R_S$')
d += (tl := elm.Coax(length=5).label(T('dalga kılavuzu, $Z_0$', 'waveguide, $Z_0$')))
d += elm.Resistor().down(3).label('$R_L$', loc='bottom')
d += elm.Line().left().tox(vs.start)
d += elm.Line().up().toy(vs.start)
d += elm.Label().at((tl.end[0] + 0.2, tl.end[1] + 1.5)).label(r'$\Gamma_L=\frac{Z_L-Z_0}{Z_L+Z_0}$', color=COB, halign='left')
d += elm.Label().at((tl.start[0] - 0.4, tl.start[1] + 1.5)).label(r'$\Gamma_S=\frac{Z_S-Z_0}{Z_S+Z_0}$', color=ACC, halign='right')
x0, x1, y = tl.start[0] + 0.6, tl.end[0] - 0.6, tl.start[1] - 1.1
d += elm.Arrow().at((x0, y)).to((x1, y)).color(COB).label(T('giden dalga $V$', 'incident wave $V$'), 'top', fontsize=10)
d += elm.Arrow().at((x1, y - 0.5)).to((x0, y - 0.5)).color(ACC).label(T(r'yansıyan $\Gamma_L V$', r'reflected $\Gamma_L V$'), 'bottom', fontsize=10, ofst=0.15)
save_sd(d, str(OUT / f"rf-01-yansima{SUF}.svg"))

# 3) |Γ| ve yansıyan güç, R_L/Z_0'a göre
r = np.logspace(-1, 1, 400)
g = np.abs((r - 1) / (r + 1))
fig, ax = plt.subplots(figsize=(6.4, 3.4))
ax.semilogx(r, g, color=COB, lw=2, label=r'$|\Gamma_L|$')
ax.semilogx(r, g**2, color=ACC, lw=2, ls='--', label=T(r'yansıyan güç oranı $|\Gamma_L|^2$', r'reflected power fraction $|\Gamma_L|^2$'))
ax.axvline(1, color='#888', lw=0.8, ls=':')
ax.annotate(T('$R_L=Z_0$:\nyansıma yok', '$R_L=Z_0$:\nno reflection'), (1, 0.02), (1.12, 0.6), fontsize=10, arrowprops=dict(arrowstyle='->', lw=0.8))
ax.set_xlabel('$R_L/Z_0$'); ax.set_ylim(0, 1); ax.grid(alpha=0.3, which='both'); ax.legend(fontsize=9, loc='upper center')
save_mpl(fig, str(OUT / f"rf-01-gamma{SUF}.svg"))
