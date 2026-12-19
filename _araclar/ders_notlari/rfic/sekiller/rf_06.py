"""RF-06 şekilleri: π ve T ağının ikiye bölünmesi, direnç basamakları, frekans cevabı, kademeli (tapped) C/L."""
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
h = 2.2

# 1) π ağı: L = L1 + L2, arada R_ara
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=1.6)
d.add(elm.Dot(open=True).at((0, 0))); d.add(elm.Label().at((-0.1, 0.5)).label(T('kaynak', 'source'), fontsize=10))
d.add(elm.Line().right(0.8)); d.add(elm.Dot()); d.add(elm.Capacitor().down(h).label('$C_1$', loc='bottom'))
d.add(elm.Inductor2().right(2.2).at((0.8, 0)).label('$L_1$'))
d.add(elm.Line().right(0.6)); xm = 3.6
d.add(elm.Inductor2().right(2.2).label('$L_2$')); d.add(elm.Dot())
d.add(elm.Capacitor().down(h).label('$C_2$', loc='bottom'))
d.add(elm.Line().right(1.4).at((5.8, 0))); d.add(elm.Resistor().down(h).label('$R_L$', loc='bottom'))
d.add(elm.Line().left(7.2)); d.add(elm.Dot(open=True))
d.add(elm.Arrow().at((xm, -1.7)).up(1.5).color(ACC))
d.add(elm.Label().at((xm, -2.05)).label(T(r'$R_{ara}$', r'$R_{int}$'), color=ACC))
d.add(elm.Label().at((9.0, -0.2)).label(T(r'$Q_2=\omega_0 R_L C_2$: $R_L \to R_{ara}=R_L/(1+Q_2^2)$', r'$Q_2=\omega_0 R_L C_2$: $R_L \to R_{int}=R_L/(1+Q_2^2)$'), halign='left', fontsize=11, color=COB))
d.add(elm.Label().at((9.0, -1.0)).label(T(r'$Q_1=\omega_0 L_1/R_{ara}$: $R_{ara} \to R_{ara}(1+Q_1^2)=R_S$', r'$Q_1=\omega_0 L_1/R_{int}$: $R_{int} \to R_{int}(1+Q_1^2)=R_S$'), halign='left', fontsize=11, color=COB))
d.add(elm.Label().at((9.0, -1.8)).label(T(r'$Q \approx Q_1+Q_2=\omega_0 L/R_{ara}$', r'$Q \approx Q_1+Q_2=\omega_0 L/R_{int}$'), halign='left', fontsize=11, color=ACC))
save_sd(d, str(OUT / f"rf-06-pi{SUF}.svg"))

# 2) T ağı: C = C1 || C2
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=1.6)
d.add(elm.Dot(open=True).at((0, 0))); d.add(elm.Label().at((-0.1, 0.5)).label(T('kaynak', 'source'), fontsize=10))
d.add(elm.Inductor2().right(2.4).label('$L_1$')); d.add(elm.Dot())
d.add(elm.Capacitor().down(h).label('$C_1$', loc='bottom'))
d.add(elm.Line().right(1.2).at((2.4, 0))); d.add(elm.Dot())
d.add(elm.Capacitor().down(h).label('$C_2$', loc='bottom'))
d.add(elm.Inductor2().right(2.4).at((3.6, 0)).label('$L_2$'))
d.add(elm.Resistor().down(h).label('$R_L$', loc='bottom'))
d.add(elm.Line().left(6.0)); d.add(elm.Dot(open=True))
d.add(elm.Label().at((7.0, -0.2)).label(T(r'$L_2$ seri $R_L$ → paralel: $R_{ara}=R_L(1+Q_2^2)$', r'$L_2$ series $R_L$ → parallel: $R_{int}=R_L(1+Q_2^2)$'), halign='left', fontsize=11, color=COB))
d.add(elm.Label().at((7.0, -1.0)).label(T(r'$C_1$ paralel $R_{ara}$ → seri: $R_S=R_{ara}/(1+Q_1^2)$', r'$C_1$ parallel $R_{int}$ → series: $R_S=R_{int}/(1+Q_1^2)$'), halign='left', fontsize=11, color=COB))
d.add(elm.Label().at((7.0, -1.8)).label(T(r'$R_{ara}$ her iki dirençten büyük', r'$R_{int}$ larger than both'), halign='left', fontsize=11, color=ACC))
save_sd(d, str(OUT / f"rf-06-t{SUF}.svg"))

# 3) Direnç basamakları (5 ohm -> 50 ohm)
f0 = 2.4e9; w0 = 2 * np.pi * f0; RS, RL = 50.0, 5.0
def ri_pi(Qt):
    lo, hi = 1e-6, min(RS, RL)
    for _ in range(200):
        Ri = (lo + hi) / 2
        if np.sqrt(RS / Ri - 1) + np.sqrt(RL / Ri - 1) > Qt: lo = Ri
        else: hi = Ri
    return Ri
def ri_t(Qt):
    lo, hi = max(RS, RL), 1e6
    for _ in range(200):
        Ri = (lo + hi) / 2
        if np.sqrt(Ri / RS - 1) + np.sqrt(Ri / RL - 1) < Qt: lo = Ri
        else: hi = Ri
    return Ri
fig, ax = plt.subplots(figsize=(6.6, 3.6))
x = [0, 1, 2]
ax.plot([0, 2], [RL, RS], color='#888', lw=2, marker='o', label=T('L ağı (Q = 3)', 'L network (Q = 3)'))
for Qt, c, ls in [(5, COB, '-'), (10, COB, '--')]:
    ax.plot(x, [RL, ri_pi(Qt), RS], color=c, ls=ls, lw=2, marker='o', label=f'π (Q = {Qt})')
    ax.plot(x, [RL, ri_t(Qt), RS], color=ACC, ls=ls, lw=2, marker='s', label=f'T (Q = {Qt})')
ax.set_yscale('log'); ax.set_xticks(x); ax.set_xticklabels([T('yük $R_L$', 'load $R_L$'), T('ara düğüm', 'intermediate node'), T('kaynak $R_S$', 'source $R_S$')])
ax.set_ylabel(T('görülen direnç (Ω)', 'resistance seen (Ω)')); ax.grid(alpha=0.3, which='both'); ax.legend(fontsize=8, ncol=2, loc='upper left')
save_mpl(fig, str(OUT / f"rf-06-basamak{SUF}.svg"))

# 4) Aktarılan güç: L, π(Q=5), π(Q=10)
def par(*z): return 1 / sum(1 / v for v in z)
f = np.linspace(1.2e9, 3.6e9, 2000); w = 2 * np.pi * f
def pt(z): return 1 - np.abs((z - RS) / (z + RS))**2
Q = np.sqrt(RS / RL - 1); Ls = Q * RL / w0; Cp = Q / (w0 * RS)
fig, ax = plt.subplots(figsize=(6.6, 3.5))
ax.plot(f / 1e9, pt(par(1 / (1j * w * Cp), RL + 1j * w * Ls)), color='#888', lw=2, label=T('L ağı (Q = 3)', 'L network (Q = 3)'))
for Qt, ls in [(5, '-'), (10, '--')]:
    Ri = ri_pi(Qt); Q1 = np.sqrt(RS / Ri - 1); Q2 = np.sqrt(RL / Ri - 1)
    C1 = Q1 / (w0 * RS); C2 = Q2 / (w0 * RL); L = (Q1 + Q2) * Ri / w0
    ax.plot(f / 1e9, pt(par(1 / (1j * w * C1), 1j * w * L + par(1 / (1j * w * C2), RL))), color=COB, ls=ls, lw=2, label=f'π (Q = {Qt})')
ax.set_xlabel(T('frekans (GHz)', 'frequency (GHz)')); ax.set_ylabel(T('aktarılan güç / mümkün olan', 'delivered / available power'))
ax.set_ylim(0, 1.05); ax.grid(alpha=0.3); ax.legend(fontsize=9, loc='upper right')
save_mpl(fig, str(OUT / f"rf-06-cevap{SUF}.svg"))

# 5) Kademeli kondansatör ve kademeli bobin
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=1.6)
def tapped(x0, kind):
    d.add(elm.Dot(open=True).at((x0, 0))); d.add(elm.Label().at((x0 - 0.1, 0.5)).label(T('kaynak', 'source'), fontsize=10))
    d.add(elm.Line().right(1.2)); d.add(elm.Dot())
    A, B = (elm.Inductor2, elm.Capacitor) if kind == 'C' else (elm.Capacitor, elm.Inductor2)
    a, b1, b2 = ('$L$', '$C_1$', '$C_2$') if kind == 'C' else ('$C$', '$L_1$', '$L_2$')
    d.add(A().down(2 * h).label(a, loc='bottom'))
    d.add(elm.Line().right(1.6).at((x0 + 1.2, 0))); d.add(elm.Dot())
    d.add(B().down(h).label(b1, loc='bottom')); d.add(elm.Dot())
    d.add(B().down(h).label(b2, loc='bottom'))
    d.add(elm.Line().right(1.4).at((x0 + 2.8, -h)))
    d.add(elm.Resistor().down(h).label('$R_L$', loc='bottom'))
    d.add(elm.Line().left(4.2)); d.add(elm.Dot(open=True))
    d.add(elm.Label().at((x0 + 2.1, 1.2)).label(T('kademeli kondansatör', 'tapped capacitor') if kind == 'C' else T('kademeli bobin', 'tapped inductor')))
tapped(0, 'C'); tapped(7.5, 'L')
save_sd(d, str(OUT / f"rf-06-kademeli{SUF}.svg"))
