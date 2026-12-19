"""RF-30 şekilleri: Colpitts osilatörü, halka osilatörün kutupları, LC ve halka osilatörde gürültünün süzülmesi."""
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

# 1) Colpitts (ortak kapılı)
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=1.2)
m = d.add(elm.AnalogNFet().theta(0).at((0, 3)).reverse())
d.add(elm.Line().at(m.gate).left(0.4)); d.add(elm.Label().label('$V_b$', loc='left'))
d.add(elm.Line().at(m.drain).up(0.4)); d.add(elm.Dot())
d.add(elm.Inductor2(loops=3).at((0, 3.4)).up(1.4).label('$L$', loc='bottom'))
d.add(elm.Line().at((0, 3.4)).left(1.2)); d.add(elm.Resistor().up(1.4).label('$R_p$', loc='top'))
d.add(elm.Line().right(1.2)); d.add(elm.Vdd().at((-0.6, 4.8)).label('$V_{DD}$'))
d.add(elm.Line().at((0, 3.4)).right(1.6)); d.add(elm.Capacitor().down(3.4 - m.source[1]).label('$C_1$', loc='bottom'))
d.add(elm.Dot()); d.add(elm.Line().to(m.source)); d.add(elm.Dot().at(m.source))
d.add(elm.Capacitor().at((1.6, m.source[1])).down(1.3).label('$C_2$', loc='bottom')); d.add(elm.Ground())
d.add(elm.SourceI().at(m.source).down(1.3).label('$I_0$', loc='top')); d.add(elm.Ground())
save_sd(d, str(OUT / f"rf-30-colpitts{SUF}.svg"))

# 2) Halka osilatörün kutupları: (1 + sRC)^3 + (g_m R)^3 = 0
fig, ax = plt.subplots(figsize=(5.0, 3.4))
for gR, c in ((1, GR), (2, COB), (5, ACC), (10, ACC)):
    r = np.array([-1 + gR*np.exp(1j*np.pi/3), -1 + gR*np.exp(-1j*np.pi/3), -1 - gR])
    ax.plot(r.real, r.imag, 'x', color=c, ms=9, mew=2, label=f'$g_m R = {gR}$')
ax.axhline(0, color=GR, lw=1); ax.axvline(0, color=GR, lw=1)
ax.set_xlabel(r'$\sigma \cdot RC$'); ax.set_ylabel(r'$j\omega \cdot RC$'); ax.grid(alpha=0.3); ax.legend(fontsize=8, loc='lower left')
save_mpl(fig, str(OUT / f"rf-30-halka{SUF}.svg"))

# 3) Gürültünün süzülmesi: LC bant geçiren, halka alçak geçiren
x = np.logspace(-3, 1, 2000)   # ω/ω0
R = 1.0
# LC: g_m R' = 0,95 ; normalize
w0 = 1.0; L = 1.0; C = 1.0; Rp = 10.0; gm = 0.95/Rp
Y = 1/(1j*x*L) + 1j*x*C + 1/Rp
HLC = np.sqrt((np.abs(Y)**2 + gm**2))/np.abs(Y**2 - gm**2)
# Halka: g_m R = 1,9 (salınım sınırının hemen altında), osilasyon ω = √3/RC
RC = np.sqrt(3)
Z = R/(1 + 1j*x*RC)
Hr = np.abs(Z/(1 + (1.9*Z)**3))
fig, ax = plt.subplots(figsize=(6.6, 3.2))
ax.loglog(x, HLC/HLC.max(), color=COB, lw=2, label=T('LC (bant geçiren)', 'LC (band-pass)'))
ax.loglog(x, Hr/Hr.max(), color=ACC, lw=2, ls='--', label=T('halka (RC, alçak geçiren)', 'ring (RC, low-pass)'))
ax.set_xlabel(r'$\omega/\omega_{osc}$'); ax.set_ylabel(T('gürültü kazancı (bağıl)', 'noise gain (relative)'))
ax.set_ylim(1e-6, 2); ax.grid(alpha=0.3, which='both'); ax.legend(fontsize=8, loc='lower center')
save_mpl(fig, str(OUT / f"rf-30-suzme{SUF}.svg"))
