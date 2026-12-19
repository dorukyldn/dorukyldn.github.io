"""RF-19 şekilleri: şönt-seri katın zaman sabitleri (ders ve tam), özdeş kutuplu ve Butterworth kaskad, direnç gürültü modelleri ve gürültü yoğunluğu."""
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

# 1) Zaman sabitleri: derste söylenen / tam
lab = ['$C_{gs}$', '$C_{gd}$', '$C_{db}$', '$C_{sb}$', '$C_L$']
ders = [70, 1100, 330, 90, 3300]; tam = [75, 290, 329, 63, 3293]
fig, ax = plt.subplots(figsize=(6.4, 2.8)); y = np.arange(5)
ax.barh(y + 0.2, ders, 0.4, color=GR, label=T('derste', 'lecture')); ax.barh(y - 0.2, tam, 0.4, color=COB, label=T('tam (Python)', 'exact (Python)'))
ax.set_yticks(y); ax.set_yticklabels(lab); ax.invert_yaxis(); ax.set_xlabel(r'$\tau_i$ (ps)'); ax.legend(fontsize=8, loc='center right'); ax.grid(alpha=0.3, axis='x')
save_mpl(fig, str(OUT / f"rf-19-tau{SUF}.svg"))

# 2) Kaskad: özdeş kutuplar ve Butterworth
w = np.logspace(-1.5, 1, 600); s = 1j*w
H1 = 1/(1 + s)**3; H2 = 1/(1 + 2*s + 2*s**2 + s**3)
fig, axs = plt.subplots(1, 2, figsize=(8.4, 3.2), gridspec_kw=dict(width_ratios=[1.4, 1]))
axs[0].semilogx(w, 20*np.log10(abs(H1)), color=GR, lw=2, label=T('3 özdeş kutup', '3 identical poles'))
axs[0].semilogx(w, 20*np.log10(abs(H2)), color=COB, lw=2, label='Butterworth')
axs[0].axhline(-3, color='#555555', lw=0.8, ls=':'); axs[0].set_ylim(-30, 3); axs[0].grid(alpha=0.3, which='both')
axs[0].set_xlabel(r'$\omega/\omega_p$'); axs[0].set_ylabel(T('|H| (dB, 60 dB kazanca göre)', '|H| (dB, relative to 60 dB)')); axs[0].legend(fontsize=8)
axs[0].plot(0.51, -3, 'o', color=GR); axs[0].plot(1, -3, 'o', color=COB)
axs[0].text(0.5, -7, '0,51' if LANG == 'tr' else '0.51', color=GR, ha='right', fontsize=9); axs[0].text(1.1, -1.5, '1,00' if LANG == 'tr' else '1.00', color=COB, fontsize=9)
th = np.linspace(np.pi/2, 3*np.pi/2, 100); axs[1].plot(np.cos(th), np.sin(th), color=GR, lw=1, ls='--')
axs[1].plot([-1], [0], 'x', color=GR, ms=11, mew=2); axs[1].text(-1.05, -0.28, '×3', color=GR, fontsize=10, ha='center')
p = np.exp(1j*np.pi*np.array([2/3, 1, 4/3])); axs[1].plot(p.real, p.imag, 'x', color=COB, ms=9, mew=2)
axs[1].axhline(0, color='#555555', lw=0.8); axs[1].axvline(0, color='#555555', lw=0.8)
axs[1].set_xlim(-1.4, 0.4); axs[1].set_ylim(-1.2, 1.2); axs[1].set_aspect('equal'); axs[1].set_xlabel(r'Re$(s)/\omega_p$'); axs[1].set_ylabel(r'Im$(s)/\omega_p$')
fig.tight_layout(); save_mpl(fig, str(OUT / f"rf-19-kaskad{SUF}.svg"))

# 3) Direnç gürültü modelleri
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=1.5)
d.add(elm.Dot(open=True).at((0, 3))); d.add(elm.Resistor().down(1.5).at((0, 3)).label('$R$', loc='bottom'))
d.add(elm.Source().down(1.5).label(r'$\overline{v_n^2} = 4kTR\Delta f$', loc='bottom').color(ACC)); d.add(elm.Dot(open=True))
d.add(elm.Label().at((0, 3.6)).label(T('(a) Thevenin', '(a) Thevenin'), fontsize=11))
d.add(elm.Label().at((3.4, 1.5)).label('≡', fontsize=22))
x = 5.2
d.add(elm.Dot(open=True).at((x, 3))); d.add(elm.Line().at((x, 3)).right(1.8)); d.add(elm.Line().at((x, 0)).right(1.8)); d.add(elm.Dot(open=True).at((x, 0)))
d.add(elm.Resistor().at((x + 0.9, 3)).down(3).label('$R$', loc='top'))
d.add(elm.SourceI().at((x + 1.8, 3)).down(3).label(r'$\overline{i_n^2} = \frac{4kT}{R}\Delta f$', loc='bottom').color(ACC))
d.add(elm.Line().at((x + 0.9, 3)).to((x + 1.8, 3))); d.add(elm.Line().at((x + 0.9, 0)).to((x + 1.8, 0)))
d.add(elm.Label().at((x + 0.9, 3.6)).label(T('(b) Norton', '(b) Norton'), fontsize=11))
save_sd(d, str(OUT / f"rf-19-model{SUF}.svg"))

# 4) Gürültü yoğunluğu
k, Tk = 1.380649e-23, 290
R = np.logspace(0, 6, 200)
fig, ax = plt.subplots(figsize=(6.4, 3.2))
ax.loglog(R, np.sqrt(4*k*Tk*R)*1e9, color=COB, lw=2, label=r'$\sqrt{4kTR}$ (nV/√Hz)')
ax.loglog(R, np.sqrt(4*k*Tk/R)*1e12, color=ACC, lw=2, label=r'$\sqrt{4kT/R}$ (pA/√Hz)')
for r, t in ((50, '50 Ω'), (1e3, '1 kΩ')):
    ax.plot(r, np.sqrt(4*k*Tk*r)*1e9, 'o', color=COB); ax.annotate(t, (r, np.sqrt(4*k*Tk*r)*1e9), xytext=(-30, 6), textcoords='offset points', fontsize=9, color=COB)
ax.set_xlabel(T('direnç (Ω)', 'resistance (Ω)')); ax.grid(alpha=0.3, which='both'); ax.legend(fontsize=9)
ax.set_title('T = 290 K', fontsize=9)
save_mpl(fig, str(OUT / f"rf-19-yogunluk{SUF}.svg"))
