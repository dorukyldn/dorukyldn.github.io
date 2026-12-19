"""RF-28 şekilleri: çapraz bağlı NMOS LC osilatör, diferansiyel yarım devre, açılış dalga biçimi ve kutupların yeri."""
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
dec = (lambda s: s.replace('.', ',')) if LANG == 'tr' else (lambda s: s)

# 1) Çapraz bağlı NMOS LC osilatör
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=1.2)
m1 = d.add(elm.AnalogNFet().theta(0).at((0, 3)))
m2 = d.add(elm.AnalogNFet().theta(0).at((3, 3)).reverse())
d.add(elm.Line().at(m1.drain).up(0.6)); d.add(elm.Line().at(m2.drain).up(0.6))
d.add(elm.Dot().at((0, 3.6))); d.add(elm.Dot().at((3, 3.6)))
d.add(elm.Capacitor().at((0, 3.6)).to((3, 3.6)).label('$C$', loc='top'))
d.add(elm.Inductor2(loops=3).at((0, 3.6)).up(1.4).label('$L$', loc='bottom'))
d.add(elm.Inductor2(loops=3).at((3, 3.6)).up(1.4).label('$L$', loc='top'))
d.add(elm.Line().at((0, 5)).to((3, 5))); d.add(elm.Vdd().at((1.5, 5)).label('$V_{DD}$'))
d.add(elm.Dot().at((0, 3.25))); d.add(elm.Dot().at((3, 3.25)))
d.add(elm.Line().at(m1.gate).to((3, 3.25))); d.add(elm.Line().at(m2.gate).to((0, 3.25)))
d.add(elm.Line().at(m1.source).to(m2.source)); d.add(elm.Dot().at((1.5, m1.source[1])))
d.add(elm.SourceI().at((1.5, m1.source[1])).down(1.3).label('$I_0$', loc='bottom')); d.add(elm.Ground())
d.add(elm.Label().at((-0.3, 2.2)).label('$M_1$', loc='left', fontsize=10)); d.add(elm.Label().at((3.3, 2.2)).label('$M_2$', loc='right', fontsize=10))
save_sd(d, str(OUT / f"rf-28-capraz{SUF}.svg"))

# 2) Diferansiyel yarım devre
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=1.6)
d.add(elm.Line().at((0, 2)).right(4.6)); d.add(elm.Line().at((0, 0)).right(4.6))
d.add(elm.Inductor2(loops=3).at((0, 2)).down(2).label('$L$', loc='bottom'))
d.add(elm.Capacitor().at((1.4, 2)).down(2).label('$2C$', loc='bottom'))
d.add(elm.Resistor().at((2.8, 2)).down(2).label(r'$R \parallel r_{ds}$', loc='bottom'))
d.add(elm.Resistor().at((4.6, 2)).down(2).color(ACC).label('$-1/g_m$', loc='bottom', color=ACC))
d.add(elm.Ground().at((2.8, 0)))
save_sd(d, str(OUT / f"rf-28-yarim{SUF}.svg"))

# 3) Açılış: büyüyen salınım ve sınırlanma (negatif iletkenlik tanh ile doyuyor)
f0 = 5e9; w0 = 2*np.pi*f0; Rp = 317.0; L = 1e-9; C = 1/(w0**2*L); I0 = 2e-3
gm = 2*2/Rp   # g_m R_p/2 = 2: başlangıç payı 2
dt = 1/(f0*2000); N = int(60/f0/dt); v = 1e-3; iL = 0.0; ts = []; vs = []
for k in range(N):
    ineg = -(I0/2)*np.tanh(gm*v/I0)          # çiftin tanka verdiği akım (diferansiyel), I0/2'de doyar
    dv = (-(v/Rp) - iL - ineg)/C
    iL += v/L*dt; v += dv*dt
    ts.append(k*dt); vs.append(v)
ts = np.array(ts)*1e9; vs = np.array(vs)
fig, ax = plt.subplots(figsize=(6.6, 2.8))
ax.plot(ts[::10], vs[::10], color=COB, lw=1)
A = 4/np.pi*(I0/2)*Rp
ax.axhline(A, color=ACC, ls='--', lw=1); ax.axhline(-A, color=ACC, ls='--', lw=1)
ax.text(ts[-1], A*1.06, rf'$(2/\pi)\,I_0 R_p \approx {A:.2f}$ V'.replace('.', '{,}' if LANG == 'tr' else '.'), ha='right', va='bottom', fontsize=9, color=ACC)
ax.set_xlabel(T('zaman (ns)', 'time (ns)')); ax.set_ylabel(T('tank gerilimi (V)', 'tank voltage (V)')); ax.grid(alpha=0.3)
ax.set_ylim(-0.6, 0.6)
save_mpl(fig, str(OUT / f"rf-28-acilis{SUF}.svg"))
print('genlik', vs[-20000:].max(), A)

# 4) Kutuplar: net direnç R'' küçüldükçe kutuplar sağa kayar, sonra gerçel eksene iner
fig, ax = plt.subplots(figsize=(4.4, 3.2))
for Rn, c in ((1e9, COB), (300, COB), (100, COB), (40, ACC), (20, ACC), (12, ACC)):
    p = np.roots([L*C, -L/Rn, 1])
    ax.plot(p.real/1e9, p.imag/1e9, 'x', color=c, ms=9, mew=2)
ax.axhline(0, color=GR, lw=1); ax.axvline(0, color=GR, lw=1)
ax.annotate(T("R'' küçülür", "R'' decreases"), xy=(25, 22), xytext=(3, 40), fontsize=8, arrowprops=dict(arrowstyle='->', color=GR)); ax.set_ylim(-45, 48)
ax.set_xlabel(T('σ (Grad/s)', 'σ (Grad/s)')); ax.set_ylabel('jω (Grad/s)'); ax.grid(alpha=0.3)
save_mpl(fig, str(OUT / f"rf-28-kutup{SUF}.svg"))
