"""RF-33 şekilleri: bölücülü PLL, oturma (sönüm oranına göre), UP/DN çakışması ve denetim gerilimindeki çıkıntı, çıkış spektrumunda referans çıkıntıları."""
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
fmt = (lambda s: s.replace('.', ',')) if LANG == 'tr' else (lambda s: s)

# 1) Bölücülü PLL
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=1.0)
d.add(elm.Label().at((-0.15, 0)).label(r'$f_{ref}$', loc='left'))
d.add(dsp.Arrow().at((0, 0)).right(0.9))
pd = d.add(dsp.Box(w=1.2, h=1.0).anchor('W').label('PFD', fontsize=10))
d.add(dsp.Arrow().at(pd.E).right(0.8))
cp = d.add(dsp.Box(w=1.8, h=1.0).anchor('W').label(T('yük pompası\n+ süzgeç', 'charge pump\n+ filter'), fontsize=9))
d.add(dsp.Arrow().at(cp.E).right(0.8))
vco = d.add(dsp.Box(w=1.2, h=1.0).anchor('W').label('VCO', fontsize=10))
d.add(dsp.Line().at(vco.E).right(0.5)); d.add(dsp.Dot())
d.add(dsp.Arrow().right(0.8)); d.add(elm.Label().label(r'$f_{out} = N f_{ref}$', loc='right'))
xd = vco.E[0] + 0.5
d.add(dsp.Line().at((xd, 0)).down(1.6))
dv = d.add(dsp.Box(w=1.2, h=0.8).at((cp.S[0] + 0.6, -1.6)).anchor('center').label('÷N', fontsize=11))
d.add(dsp.Arrow().at((xd, -1.6)).to(dv.E)); d.add(dsp.Line().at(dv.W).tox(pd.S[0])); d.add(dsp.Arrow().to(pd.S))
save_sd(d, str(OUT / f"rf-33-blok{SUF}.svg"))

# 2) Oturma: ikinci derece döngü, frekans basamağına normalize yanıt
t = np.linspace(0, 12, 1200)
fig, ax = plt.subplots(figsize=(6.4, 3.0))
for z, ls in ((0.3, ':'), (0.707, '-'), (1.5, '--')):
    # H(s) = (2ζωn s + ωn²)/(s² + 2ζωn s + ωn²), ωn = 1; basamak yanıtı sayısal
    dt = t[1] - t[0]; x = np.zeros(2); y = []
    A = np.array([[0, 1], [-1, -2*z]]); B = np.array([0, 1]); Cm = np.array([1, 2*z])
    for _ in t:
        y.append(Cm @ x); k1 = A @ x + B; k2 = A @ (x + dt/2*k1) + B; k3 = A @ (x + dt/2*k2) + B; k4 = A @ (x + dt*k3) + B
        x = x + dt/6*(k1 + 2*k2 + 2*k3 + k4)
    ax.plot(t, y, color=COB, lw=1.8, ls=ls, label=f'ζ = {fmt(str(z))}')
ax.axhline(1, color=GR, lw=1)
ax.set_xlabel(r'$\omega_n t$'); ax.set_ylabel(T('$V_{ctrl}$ (normalize)', '$V_{ctrl}$ (normalised)')); ax.grid(alpha=0.3); ax.legend(fontsize=8)
save_mpl(fig, str(OUT / f"rf-33-oturma{SUF}.svg"))

# 3) UP/DN çakışması ve V_ctrl çıkıntısı
tt = np.linspace(0, 3, 3001)
pulse = lambda t0, w: ((tt % 1 >= t0) & (tt % 1 < t0 + w)).astype(float)
up = pulse(0.1, 0.04); dn = pulse(0.1, 0.04)
v = np.cumsum(0.01*(1.03*up - dn))*1.0; v = v - v[0]
fig, ax = plt.subplots(figsize=(6.6, 2.8))
for k, (y, lab, c) in enumerate(((up, 'UP', COB), (dn, 'DN', ACC))):
    ax.plot(tt, y*0.7 - 1.1*k, color=c, lw=1.8); ax.text(-0.08, -1.1*k + 0.3, lab, ha='right', va='center', fontsize=10)
ax.plot(tt, -2.6 + v*12, color='#111111', lw=1.8); ax.text(-0.08, -2.4, '$V_{ctrl}$', ha='right', va='center', fontsize=10)
ax.text(1.5, -3.4, T('her referans periyodunda kısa çakışma: uyumsuz akımlar küçük bir yük bırakır', 'a short overlap every reference period: mismatched currents leave a small charge'), ha='center', fontsize=8.5, color=GR)
ax.set_xlim(-0.45, 3.05); ax.axis('off')
save_mpl(fig, str(OUT / f"rf-33-cakisma{SUF}.svg"))

# 4) Çıkış spektrumu: N f_ref çevresinde ±k f_ref çıkıntıları
fig, ax = plt.subplots(figsize=(6.4, 2.8))
ks = np.arange(-3, 4)
lev = np.where(ks == 0, 0, -72 - 12*(np.abs(ks) - 1))
ax.vlines(ks, -100, lev, color=[COB if k == 0 else ACC for k in ks], lw=2.5)
ax.set_xticks(ks); ax.set_xticklabels([('$N f_{ref}$' if k == 0 else f'${"+" if k > 0 else "−"}{abs(k)}f_{{ref}}$') for k in ks])
ax.set_ylabel('dBc'); ax.set_ylim(-100, 5); ax.grid(alpha=0.3, axis='y')
ax.text(1.1, -66, T('referans çıkıntıları', 'reference spurs'), color=ACC, fontsize=9)
save_mpl(fig, str(OUT / f"rf-33-spur{SUF}.svg"))
