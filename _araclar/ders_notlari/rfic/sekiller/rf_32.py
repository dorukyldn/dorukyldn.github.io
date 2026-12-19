"""RF-32 şekilleri: PFD çıkış darbeleri, yük pompası ve döngü süzgeci, açık döngü Bode (faz payı), faz gürültüsünün döngü bant genişliğiyle şekillenmesi."""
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
fmt = (lambda s: s.replace('.', ',')) if LANG == 'tr' else (lambda s: s)

# 1) PFD darbeleri: V_out 90° geride
t = np.linspace(0, 3, 3001)
sq = lambda t, ph: (((t - ph) % 1) < 0.5).astype(float)
vr = sq(t, 0); vo = sq(t, 0.25)
up = (((t % 1) < 0.25)).astype(float)
fig, ax = plt.subplots(figsize=(6.6, 2.8))
for k, (y, lab, c) in enumerate(((vr, '$V_{ref}$', '#111111'), (vo, '$V_{out}$', '#111111'), (up, 'UP', COB), (0*t, 'DN', ACC))):
    ax.plot(t, y*0.7 - 1.1*k, color=c, lw=1.8); ax.text(-0.08, -1.1*k + 0.3, lab, ha='right', va='center', fontsize=10)
ax.set_xlim(-0.45, 3.05); ax.axis('off')
ax.text(1.5, -4.0, T('UP periyodun 1/4\'ünde açık → ortalama $V_{DD}/4$', 'UP on for 1/4 of the period → average $V_{DD}/4$'), ha='center', fontsize=9, color=COB)
save_mpl(fig, str(OUT / f"rf-32-darbe{SUF}.svg"))

# 2) Yük pompası + döngü süzgeci
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=1.2)
d.add(elm.Vdd().at((0, 5)).label('$V_{DD}$'))
d.add(elm.SourceI().at((0, 5)).down(1.3).label('$I_0$', loc='top'))
d.add(elm.Switch().down(1.2).label('UP', loc='bottom'))
d.add(elm.Dot()); n = (0, 2.5)
d.add(elm.Switch().at(n).down(1.2).label('DN', loc='bottom'))
d.add(elm.SourceI().down(1.3).label('$I_0$', loc='top')); d.add(elm.Ground())
d.add(elm.Line().at(n).right(1.6)); d.add(elm.Dot())
d.add(elm.Resistor().down(1.3).label('$R$', loc='bottom')); d.add(elm.Capacitor().down(1.2).label('$C$', loc='bottom')); d.add(elm.Ground())
d.add(elm.Line().at((1.6, 2.5)).right(1.6)); d.add(elm.Dot())
d.add(elm.Capacitor().down(2.5).label('$C_x$', loc='bottom')); d.add(elm.Ground())
d.add(elm.Line().at((3.2, 2.5)).right(1.0)); d.add(elm.Dot(open=True)); d.add(elm.Label().label(T('$V_{ctrl}$ → VCO', '$V_{ctrl}$ → VCO'), loc='right'))
save_sd(d, str(OUT / f"rf-32-pompa{SUF}.svg"))

# 3) Açık döngü Bode: I0 = 100 µA, Kvco = 2π·100 MHz/V, ωc = 2π·1 MHz, Cx = C/10
I0 = 100e-6; K = 2*np.pi*100e6; wc = 2*np.pi*1e6; b = 11
Ct = I0*K*np.sqrt(b)/(2*np.pi*wc**2); C = Ct*10/11; Cx = Ct/11; R = 1/((wc/np.sqrt(b))*C); C1 = C*Cx/(C + Cx)
f = np.logspace(4, 8, 600); s = 2j*np.pi*f
G = I0*K*(1 + s*R*C)/(2*np.pi*s**2*(C + Cx)*(1 + s*R*C1))
fig, axs = plt.subplots(2, 1, figsize=(6.4, 4.4), sharex=True)
axs[0].semilogx(f, 20*np.log10(np.abs(G)), color=COB, lw=2); axs[0].axhline(0, color=GR, lw=1)
axs[0].set_ylabel(T('|G| (dB)', '|G| (dB)'))
for x, lab in ((1/(2*np.pi*R*C), T('sıfır', 'zero')), (1/(2*np.pi*R*C1), T('kutup', 'pole'))):
    for a in axs: a.axvline(x, color=GR, ls=':', lw=1)
    axs[0].text(x*1.08, 55, lab, fontsize=8, color=GR)
ph = np.degrees(np.angle(G)); axs[1].semilogx(f, ph, color=COB, lw=2); axs[1].axhline(-180, color=GR, lw=1)
axs[1].plot(1e6, -180 + 56.4, 'o', color=ACC); axs[1].annotate(fmt(T('faz payı 56.4°', 'phase margin 56.4°')), (1e6, -123.6), xytext=(10, 8), textcoords='offset points', color=ACC, fontsize=9)
axs[1].set_ylabel(T('faz (°)', 'phase (°)')); axs[1].set_xlabel(T('frekans (Hz)', 'frequency (Hz)')); axs[1].set_ylim(-185, -100)
for a in axs: a.grid(alpha=0.3, which='both')
fig.tight_layout(); save_mpl(fig, str(OUT / f"rf-32-bode{SUF}.svg"))

# 4) Faz gürültüsünün şekillenmesi
Hcl = G/(1 + G)
Lref = -140 + 0*f                                  # referans (VARSAYIM, çıkış frekansına taşınmış)
Lvco = -113.9 - 20*np.log10(f/1e6)                 # serbest VCO (RF-29 örneği, 1/f^2)
out_ref = Lref + 20*np.log10(np.abs(Hcl)); out_vco = Lvco + 20*np.log10(np.abs(1 - Hcl))
tot = 10*np.log10(10**(out_ref/10) + 10**(out_vco/10))
fig, ax = plt.subplots(figsize=(6.4, 3.2))
ax.semilogx(f, Lvco, color=GR, ls='--', lw=1.2, label=T('serbest VCO', 'free-running VCO'))
ax.semilogx(f, Lref, color=GR, ls=':', lw=1.2, label=T('referans', 'reference'))
ax.semilogx(f, tot, color=COB, lw=2.2, label=T('kilitli çıkış', 'locked output'))
ax.axvline(1e6, color=ACC, lw=1, ls=':'); ax.text(1.1e6, -75, T('döngü\nbant gen.', 'loop\nbandwidth'), color=ACC, fontsize=8)
ax.set_xlabel(T('ofset frekansı (Hz)', 'offset frequency (Hz)')); ax.set_ylabel('dBc/Hz'); ax.set_ylim(-160, -60)
ax.grid(alpha=0.3, which='both'); ax.legend(fontsize=8, loc='upper right')
save_mpl(fig, str(OUT / f"rf-32-gurultu{SUF}.svg"))
