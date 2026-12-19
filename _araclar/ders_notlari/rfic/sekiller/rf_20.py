"""RF-20 şekilleri: seri/paralel direnç gürültüsü, RC süzgecinde gürültü yoğunluğu ve eşdeğer gürültü bandı, örnekleme ve kT/C, MOSFET gürültü kaynakları."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
import schemdraw, schemdraw.elements as elm
schemdraw.use('matplotlib')
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/rfic/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GR = '#888888'
k, Tk = 1.380649e-23, 290
dec = (lambda s: s.replace('.', ',')) if LANG == 'tr' else (lambda s: s)

# 1) Seri ve paralel dirençler
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=1.5)
d.add(elm.Dot(open=True).at((0, 4.5)))
d.add(elm.Resistor().down(1.1).at((0, 4.5)).label('$R_1$', loc='bottom'))
d.add(elm.Source().down(1.1).label(r'$\overline{v_{n1}^2}$', loc='bottom').color(ACC))
d.add(elm.Resistor().down(1.1).label('$R_2$', loc='bottom'))
d.add(elm.Source().down(1.1).label(r'$\overline{v_{n2}^2}$', loc='bottom').color(ACC)); d.add(elm.Dot(open=True))
d.add(elm.Label().at((2.2, 2.3)).label('≡', fontsize=22))
d.add(elm.Dot(open=True).at((3.6, 4.0)))
d.add(elm.Resistor().down(1.5).at((3.6, 4.0)).label('$R_1+R_2$', loc='bottom'))
d.add(elm.Source().down(1.5).label(r'$4kT(R_1+R_2)\Delta f$', loc='bottom').color(ACC)); d.add(elm.Dot(open=True))
d.add(elm.Label().at((1.8, 5.3)).label(T('(a) seri', '(a) series'), fontsize=11))
x = 8.0
d.add(elm.Dot(open=True).at((x, 4))); d.add(elm.Line().at((x, 4)).right(5.6)); d.add(elm.Line().at((x, 0.5)).right(5.6)); d.add(elm.Dot(open=True).at((x, 0.5)))
d.add(elm.Resistor().at((x + 0.9, 4)).down(3.5).label('$R_1$', loc='top'))
d.add(elm.SourceI().at((x + 2.4, 4)).down(3.5).label(r'$\overline{i_{n1}^2}$', loc='bottom').color(ACC))
d.add(elm.Resistor().at((x + 4.1, 4)).down(3.5).label('$R_2$', loc='bottom'))
d.add(elm.SourceI().at((x + 5.6, 4)).down(3.5).label(r'$\overline{i_{n2}^2}$', loc='bottom').color(ACC))
d.add(elm.Label().at((x + 7.3, 2.3)).label('≡', fontsize=22))
x2 = x + 8.6
d.add(elm.Dot(open=True).at((x2, 4)))
d.add(elm.Resistor().down(1.75).at((x2, 4)).label(r'$R_1 \parallel R_2$', loc='bottom'))
d.add(elm.Source().down(1.75).label(r'$4kT(R_1 \parallel R_2)\Delta f$', loc='bottom').color(ACC)); d.add(elm.Dot(open=True))
d.add(elm.Label().at((x + 4.3, 5.3)).label(T('(b) paralel', '(b) parallel'), fontsize=11))
save_sd(d, str(OUT / f"rf-20-seripar{SUF}.svg"))

# 2) RC: devre + yoğunluk ve eşdeğer gürültü bandı
R, C = 1e3, 1e-12
f = np.linspace(0, 1.2e9, 1200); fc = 1/(2*np.pi*R*C); enbw = 1/(4*R*C)
S = 4*k*Tk*R/(1 + (f/fc)**2)*1e18  # nV^2/Hz
fig, ax = plt.subplots(figsize=(6.6, 3.2))
ax.axhline(4*k*Tk*R*1e18, color=GR, ls='--', lw=1); ax.text(1000, 4*k*Tk*R*1e18*1.03, T('direnç: 4kTR', 'resistor: 4kTR'), color=GR, fontsize=8, ha='center', va='bottom')
ax.fill_between(f/1e6, S, color=COB, alpha=0.25); ax.plot(f/1e6, S, color=COB, lw=2, label=T('C üzerindeki yoğunluk', 'density across C'))
ax.plot([0, enbw/1e6, enbw/1e6], [4*k*Tk*R*1e18]*2 + [0], color=ACC, lw=1.6, label=T('eşdeğer bant 1/(4RC) = 250 MHz', 'equivalent band 1/(4RC) = 250 MHz'))
ax.plot([0, fc/1e6, fc/1e6], [4*k*Tk*R*1e18]*2 + [0], color=GR, lw=1.2, ls=':', label=T('ders yaklaşımı 1/(2πRC) = 159 MHz', 'lecture estimate 1/(2πRC) = 159 MHz'))
ax.set_xlabel(T('frekans (MHz)', 'frequency (MHz)')); ax.set_ylabel(r'$\overline{v_n^2}/\Delta f$ (nV²/Hz)')
ax.set_ylim(0, 20); ax.set_xlim(0, 1200); ax.legend(fontsize=8, loc='center right'); ax.grid(alpha=0.3)
ax.set_title('R = 1 kΩ, C = 1 pF, T = 290 K', fontsize=9)
save_mpl(fig, str(OUT / f"rf-20-rc{SUF}.svg"))

# 3) RC devresi (gürültü modeli)
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=1.5)
d.add(elm.Ground().at((0, 0)))
d.add(elm.Source().up(2.2).at((0, 0)).label(r'$\overline{v_n^2}=4kTR\Delta f$', loc='top').color(ACC))
d.add(elm.Resistor().right(2.5).label(T('$R$ (gürültüsüz)', '$R$ (noiseless)')))
d.add(elm.Dot()); d.add(elm.Line().right(1.2)); d.add(elm.Dot(open=True).label(r'$v_{out}$', loc='right'))
d.add(elm.Capacitor().down(2.2).at((2.5, 2.2)).label('$C$', loc='bottom')); d.add(elm.Ground())
save_sd(d, str(OUT / f"rf-20-rcdevre{SUF}.svg"))

# 4) kT/C: kapasite ve ADC çözünürlüğü
Cs = np.logspace(-15, -10, 200)
fig, ax = plt.subplots(figsize=(6.4, 3.2))
ax.loglog(Cs*1e15, np.sqrt(k*Tk/Cs)*1e6, color=COB, lw=2, label=r'$\sqrt{kT/C}$')
for b, c in ((8, GR), (10, GR), (12, ACC)):
    q = 1/(2**b*np.sqrt(12))*1e6; ax.axhline(q, color=c, lw=1, ls='--')
    ax.text(9e4, q*1.08, T(f'{b} bit nicemleme (1 V)', f'{b}-bit quantization (1 V)'), color=c, fontsize=8, ha='right')
ax.plot(806, 70.5, 'o', color=ACC); ax.annotate(dec('0.81 pF'), (806, 70.5), xytext=(6, -18), textcoords='offset points', fontsize=9, color=ACC)
ax.set_xlabel(T('örnekleme kapasitesi (fF)', 'sampling capacitance (fF)')); ax.set_ylabel(T('etkin gürültü (µV)', 'rms noise (µV)'))
ax.grid(alpha=0.3, which='both'); ax.legend(fontsize=9, loc='lower left'); ax.set_title('T = 290 K', fontsize=9)
save_mpl(fig, str(OUT / f"rf-20-ktc{SUF}.svg"))

# 5) MOSFET gürültü kaynakları
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=1.5)
d.add(elm.Dot(open=True).at((0, 0)).label('G', loc='left'))
d.add(elm.Source().right(1.6).at((0, 0)).label(r'$4kTR_G\Delta f$', loc='top').color(ACC))
d.add(elm.Resistor().right(1.6).label('$R_G$', loc='top'))
q = d.add(elm.AnalogNFet().theta(0).anchor('gate').reverse())
d.add(elm.Line().at(q.drain).up(0.6)); dn = d.add(elm.Dot()); d.add(elm.Line().up(0.5)); d.add(elm.Dot(open=True).label('D', loc='right'))
d.add(elm.Line().at(q.source).down(0.6)); sn = d.add(elm.Dot()); d.add(elm.Line().down(0.5)); d.add(elm.Dot(open=True).label('S', loc='right'))
d.add(elm.Line().at(dn.center).right(1.6))
d.add(elm.SourceI().down(q.drain[1] - q.source[1] + 1.2).label(r'$\overline{i_{nd}^2}$', loc='bottom').color(ACC))
d.add(elm.Line().left(1.6))
d.add(elm.Label().at((q.center[0] - 0.2, q.source[1] - 1.4)).label(T('gürültüsüz MOSFET', 'noiseless MOSFET'), fontsize=10, color=GR))
save_sd(d, str(OUT / f"rf-20-mos{SUF}.svg"))
