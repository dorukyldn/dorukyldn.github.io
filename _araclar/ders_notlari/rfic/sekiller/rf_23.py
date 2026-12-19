"""RF-23 şekilleri: dejenere MOSFET'in küçük işaret modeli, kaskod ayarlı LNA, giriş empedansının frekansla değişimi."""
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

# 1) Küçük işaret modeli: kapı -> Cgs -> kaynak; gm vgs kaynaktan toprağa (savak AC toprak); Z kaynaktan toprağa
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=1.5)
d.add(elm.Dot(open=True).at((0, 2)).label('$v$', loc='left'))
d.add(elm.Line().right(1.0)); d.add(elm.Arrow().at((0.25, 2)).right(0.5).label('$i$', loc='top'))
g = d.add(elm.Dot())
d.add(elm.Capacitor().right(2.4).label('$C_{gs}$', loc='top')); s = d.add(elm.Dot().label('$v_s$', loc='top'))
d.add(elm.Line().right(1.6))
P = (s.center[0] + 1.6, s.center[1])
d.add(elm.SourceControlledI().at((P[0], P[1] + 1.8)).down(1.8).label(r'$g_m v_{gs}$', loc='bottom'))
d.add(elm.Ground().at((P[0], P[1] + 1.8)).theta(180))
d.add(elm.Label().at((P[0] + 0.4, P[1] + 2.4)).label(T('savak (AC toprak)', 'drain (AC ground)'), fontsize=9, color=GR, halign='left'))
d.add(elm.Resistor().at(s.center).down(2).label(r'$Z$', loc='bottom').color(ACC)); d.add(elm.Ground())
d.add(elm.Label().at((s.center[0] - 1.6, -0.8)).label(T('$Z = L_s \\parallel C_{sb} \\parallel r_{ds}$', '$Z = L_s \\parallel C_{sb} \\parallel r_{ds}$'), fontsize=10, color=ACC))
save_sd(d, str(OUT / f"rf-23-model{SUF}.svg"))

# 2) Kaskod ayarlı LNA
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=1.3)
d.add(elm.Ground().at((0, 0))); d.add(elm.SourceSin().up(1.8).at((0, 0)))
d.add(elm.Resistor().right(1.4).label('$R_S$', loc='top'))
d.add(elm.Inductor2(loops=3).right(1.6).label('$L_g$', loc='top'))
q1 = Fet(d, (3.0, 1.8))
d.add(elm.Inductor2(loops=3).at(q1.source).down(1.1).label('$L_s$', loc='bottom')); d.add(elm.Ground())
d.add(elm.Line().at(q1.drain).up(0.4)); m = d.add(elm.Dot())
q2 = Fet(d, m.center, 'source')
d.add(elm.Line().at(q2.gate).left(0.5)); d.add(elm.Label().label('$V_b$', loc='left'))
d.add(elm.Line().at(q2.drain).up(0.4)); o = d.add(elm.Dot())
d.add(elm.Inductor2(loops=3).up(1.4).label('$L_d$', loc='bottom')); d.add(elm.Vdd().label('$V_{DD}$'))
d.add(elm.Line().at(o.center).right(1.4)); d.add(elm.Dot(open=True).label('$v_{out}$', loc='right'))
d.add(elm.Label().at((q1.center[0] + 1.2, q1.center[1])).label('$M_1$', fontsize=11))
d.add(elm.Label().at((q2.center[0] + 1.2, q2.center[1])).label('$M_2$', fontsize=11))
save_sd(d, str(OUT / f"rf-23-lna{SUF}.svg"))

# 3) Giriş empedansı (L_s = 1 nH, L_g = 49 nH, g_m = 10 mS, C_gs = 200 fF)
gm, Cgs, Ls, Lg = 10e-3, 200e-15, 1e-9, 49e-9
f = np.linspace(0.8e9, 2.6e9, 600); w = 2*np.pi*f
Zin = 1j*w*(Lg + Ls) + 1/(1j*w*Cgs) + gm*Ls/Cgs
fig, ax = plt.subplots(figsize=(6.4, 3.2))
ax.plot(f/1e9, Zin.real, color=COB, lw=2, label=T('Re $Z_{in}$ = $\\omega_T L_s$', 'Re $Z_{in}$ = $\\omega_T L_s$'))
ax.plot(f/1e9, Zin.imag, color=ACC, lw=2, label='Im $Z_{in}$')
ax.axhline(0, color='#555555', lw=0.8); ax.axvline(1.592, color=GR, ls='--', lw=1)
ax.text(1.62, -330, T('rezonans 1,59 GHz', 'resonance 1.59 GHz'), color=GR, fontsize=9)
ax.set_xlabel(T('frekans (GHz)', 'frequency (GHz)')); ax.set_ylabel('Ω'); ax.set_ylim(-400, 400); ax.grid(alpha=0.3); ax.legend(fontsize=8, loc='upper left')
ax.set_title(T('$g_m$ = 10 mS, $C_{gs}$ = 200 fF, $L_s$ = 1 nH, $L_g$ = 49 nH', '$g_m$ = 10 mS, $C_{gs}$ = 200 fF, $L_s$ = 1 nH, $L_g$ = 49 nH'), fontsize=9)
save_mpl(fig, str(OUT / f"rf-23-zin{SUF}.svg"))
