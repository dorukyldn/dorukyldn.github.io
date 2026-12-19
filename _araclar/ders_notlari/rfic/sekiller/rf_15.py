"""RF-15 şekilleri: kaskod + kaynak izleyici + giriş tamponu, dört tasarımın zaman sabitleri ve frekans cevapları."""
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
Fet = lambda d, xy, a='gate': d.add(elm.AnalogNFet().theta(0).at(xy).anchor(a).reverse())
lbl = lambda d, M, t, c='k': d.add(elm.Label().at((M.center[0] + 0.85, M.center[1])).label(t, color=c))

# 1) Şema: 4. tasarım (mavi kısım = giriş tamponu, 4. tasarımda eklendi)
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=1.5)
YT = 7.5
d.add(elm.Ground().at((0, 0))); d.add(elm.SourceSin().up(2).at((0, 0)).label('$v_{in}$'))
d.add(elm.Resistor().right(1.8).at((0, 2)).label('$R_S$'))
M4 = Fet(d, (1.8, 2)); M4.color(COB); lbl(d, M4, '$M_4$', COB)
d.add(elm.Line().at(M4.drain).toy(YT).color(COB)); d.add(elm.Vdd().label('$V_{DD}$').color(COB))
s4 = M4.source; d.add(elm.Dot().at(s4).color(COB))
d.add(elm.Resistor().at(s4).down().toy(-1.2).label('2 kΩ', loc='bottom').color(COB)); d.add(elm.Ground())
d.add(elm.Line().at(s4).right(1.8).color(COB))
M1 = Fet(d, (s4[0] + 1.8, s4[1])); lbl(d, M1, '$M_1$'); d.add(elm.Ground().at(M1.source))
x = M1.drain; d.add(elm.Dot().at(x)); d.add(elm.Label().at((x[0] + 0.25, x[1])).label('X', halign='left', fontsize=10))
M3 = Fet(d, (x[0], x[1] + 0.9), a='source'); lbl(d, M3, '$M_3$')
d.add(elm.Line().at(x).to(M3.source))
d.add(elm.Line().at(M3.gate).left(0.6)); d.add(elm.Dot(open=True).label('$V_b$', loc='left'))
o1 = (M3.drain[0], M3.drain[1] + 0.5); d.add(elm.Line().at(M3.drain).to(o1)); d.add(elm.Dot().at(o1))
d.add(elm.Resistor().at(o1).up().toy(YT).label('$R_L$ = 2 kΩ', loc='bottom')); d.add(elm.Vdd().label('$V_{DD}$'))
d.add(elm.Line().at(o1).right(1.6))
M2 = Fet(d, (o1[0] + 1.6, o1[1])); lbl(d, M2, '$M_2$')
d.add(elm.Line().at(M2.drain).toy(YT)); d.add(elm.Vdd().label('$V_{DD}$'))
s2 = M2.source; d.add(elm.Dot().at(s2))
d.add(elm.SourceI().at(s2).down().toy(-1.2).label('$I_2$', loc='bottom')); d.add(elm.Ground())
d.add(elm.Line().at(s2).right(1.5)); d.add(elm.Dot().at((s2[0] + 1.5, s2[1])))
d.add(elm.Capacitor().down().toy(-1.2).label('1 pF', loc='bottom')); d.add(elm.Ground())
d.add(elm.Line().at((s2[0] + 1.5, s2[1])).right(0.7)); d.add(elm.Dot(open=True).label('$v_{out}$', loc='right'))
d.add(elm.Label().at((3.0, -2.4)).label(T('mavi: 4. tasarımda eklenen giriş tamponu', 'blue: input buffer added in design 4'), color=COB, fontsize=10))
save_sd(d, str(OUT / f"rf-15-sema{SUF}.svg"))

# 2) Zaman sabitleri (Python düğüm analiziyle) ve frekans cevapları
lab = ['$C_{gs1}$', '$C_{gd1}$', '$C_{db1}$', '$C_{gs3}$', '$C_{sb3}$', '$C_{gd3}$', '$C_{db3}$', '$C_{gd2}$', '$C_{gs2}$', '$C_{sb2}$', '$C_L$', '$C_{gd4}$', '$C_{gs4}$', '$C_{sb4}$']
t3 = [200, 138, 16, 32, 24, 96, 192, 96, 67.5, 13, 87, 0, 0, 0]
t4 = [16.7, 18.8, 16, 32, 24, 96, 192, 96, 67.5, 13, 87, 50, 50, 12.5]
fig, axs = plt.subplots(1, 2, figsize=(8.6, 3.8), gridspec_kw=dict(width_ratios=[1, 1.25]))
y = np.arange(len(lab))
axs[0].barh(y + 0.2, t3, 0.4, color=GR, label=T('3. tasarım (Σ = 961 ps)', 'design 3 (Σ = 961 ps)'))
axs[0].barh(y - 0.2, t4, 0.4, color=COB, label=T('4. tasarım (Σ = 771 ps)', 'design 4 (Σ = 771 ps)'))
axs[0].set_yticks(y); axs[0].set_yticklabels(lab, fontsize=9); axs[0].invert_yaxis(); axs[0].set_xlabel(r'$\tau_i$ (ps)'); axs[0].legend(fontsize=8, loc='lower right'); axs[0].grid(alpha=0.3, axis='x')
data = np.load(pathlib.Path(__file__).with_name('rf_15_cevap.npz'))
cols = ['#bbbbbb', GR, ACC, COB]; octc = [84e6, 146e6, 166e6, 206e6]
for k in range(4):
    f, H = data['f'], data[f'H{k+1}']
    axs[1].semilogx(f/1e6, 20*np.log10(H), color=cols[k], lw=2, label=T(f'{k+1}. tasarım', f'design {k+1}'))
    axs[1].plot(octc[k]/1e6, 20*np.log10(H[0]/np.sqrt(2)), 'v', color=cols[k], ms=7)
axs[1].set_xlim(10, 3000); axs[1].set_ylim(5, 28); axs[1].grid(alpha=0.3, which='both')
axs[1].set_xlabel(T('frekans (MHz)', 'frequency (MHz)')); axs[1].set_ylabel('$|A_v|$ (dB)')
axs[1].legend(fontsize=8, loc='lower left', title=T('▼ OCTC tahmini', '▼ OCTC estimate'), title_fontsize=8)
fig.tight_layout(); save_mpl(fig, str(OUT / f"rf-15-tau{SUF}.svg"))
