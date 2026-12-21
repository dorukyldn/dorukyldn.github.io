"""PA-01 şekilleri: A sınıfı temel devre, zaman bölgesi dalga biçimleri ve güç, yük doğrusu ve optimum yük."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/pa/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GR = '#888888'
import matplotlib.pyplot as plt
import schemdraw, schemdraw.elements as elm
from matplotlib.ticker import FuncFormatter
def dec(v, p=None):
    s = f'{v:g}'; return s.replace('.', ',') if LANG == 'tr' else s
FMT = FuncFormatter(dec)

# 1) Temel devre: besleme, RF şok, akım kaynağı (transistör), DC blok, yük
d = schemdraw.Drawing(show=False); d.config(unit=2.2, fontsize=13)
d += (vdd := elm.Vdd().label('$V_{DD}$'))
d += (rfc := elm.Inductor2().down().label(T('RF şok', 'RF choke'), loc='bottom'))
d += elm.Dot()
top = d.here
d += (cs := elm.SourceI().down().label('$i_D(t)$', loc='bottom'))
d += elm.Ground()
d.move_from(top, 0, 0)
d += elm.Line().right(1.2)
d += elm.Capacitor().right().label(T('DC blok', 'DC block'))
d += elm.Line().right(0.8)
d += elm.Resistor().down().label('$R_L$', loc='bottom')
d += elm.Ground()
d += elm.Label().at((top[0] - 0.9, top[1] + 0.05)).label('$v_D(t)$')
save_sd(d, str(OUT / f'pa-01-devre{SUF}.svg'))

# 2) A sınıfı dalga biçimleri (tam salınım) ve anlık güçler
Vdd, Idc = 5.0, 0.25
t = np.linspace(0, 2, 600)
v = Vdd * (1 + np.sin(2*np.pi*t)); i = Idc * (1 - np.sin(2*np.pi*t))
fig, ax = plt.subplots(2, 1, figsize=(7.2, 5.6), sharex=True)
a2 = ax[0].twinx()
ax[0].plot(t, v, color=COB, lw=2, label='$v_D$'); ax[0].axhline(Vdd, color=COB, lw=1, ls='--')
a2.plot(t, i*1e3, color=ACC, lw=2, label='$i_D$'); a2.axhline(Idc*1e3, color=ACC, lw=1, ls='--')
ax[0].set_ylabel(T('$v_D$ (V)', '$v_D$ (V)'), color=COB); a2.set_ylabel('$i_D$ (mA)', color=ACC)
ax[0].set_ylim(-0.5, 11); a2.set_ylim(-25, 550)
ax[0].set_title(T('A sınıfı: gerilim ve akım ters fazda', 'Class A: voltage and current out of phase'), fontsize=12)
pd = v*i; prf = (v - Vdd)*(i - Idc); Pdc = Vdd*Idc
ax[1].plot(t, pd, color=GR, lw=2, label=T('transistörde harcanan $v_D i_D$', 'dissipated in device $v_D i_D$'))
ax[1].fill_between(t, 0, pd, color=GR, alpha=.25)
ax[1].plot(t, prf, color=ACC, lw=2, label=T('RF bileşenlerin çarpımı (üretilen)', 'product of RF parts (generated)'))
ax[1].fill_between(t, 0, prf, color=ACC, alpha=.2)
ax[1].axhline(Pdc, color=COB, lw=1.5, ls='--', label=T('$P_{DC}$ = 1,25 W', '$P_{DC}$ = 1.25 W'))
ax[1].axhline(0, color=GR, lw=.6)
ax[1].set_ylabel(T('anlık güç (W)', 'instantaneous power (W)')); ax[1].set_xlabel(T('zaman ($t/T$)', 'time ($t/T$)'))
ax[1].set_ylim(-1.6, 2.9); ax[1].legend(loc='upper center', ncol=2, fontsize=9, frameon=False)
for a in (ax[0], ax[1], a2): a.yaxis.set_major_formatter(FMT)
ax[1].xaxis.set_major_formatter(FMT)
fig.tight_layout(); save_mpl(fig, str(OUT / f'pa-01-dalga{SUF}.svg'))

# 3) Yük doğrusu ve çıkış gücü - yük direnci
Vk = 0.5
vds = np.linspace(0, 10, 400)
fig, ax = plt.subplots(1, 2, figsize=(9.6, 4.0))
for k in np.linspace(0.2, 1.0, 5):
    ax[0].plot(vds, 2*Idc*k*1e3*np.tanh(vds/(Vk*0.6)), color=GR, lw=1)
ax[0].plot([Vk, 2*Vdd - Vk], [2*Idc*1e3, 0], color=ACC, lw=2.2)
ax[0].plot([Vdd], [Idc*1e3], 'o', color=COB, ms=7)
ax[0].annotate(T('çalışma noktası\n5 V, 250 mA', 'bias point\n5 V, 250 mA'), (Vdd, Idc*1e3), (6.2, 430), fontsize=10,
               arrowprops=dict(arrowstyle='->', color=COB))
ax[0].text(7.0, 225, T('eğim $-1/R_{opt}$\n$R_{opt}$ = 18 Ω', 'slope $-1/R_{opt}$\n$R_{opt}$ = 18 Ω'), color=ACC, fontsize=10)
ax[0].axvline(Vk, color=COB, ls=':', lw=1); ax[0].text(Vk + 0.1, 540, '$V_k$', color=COB)
ax[0].set_xlabel('$v_{DS}$ (V)'); ax[0].set_ylabel('$i_D$ (mA)'); ax[0].set_ylim(0, 580); ax[0].set_xlim(0, 10)
ax[0].set_title(T('Yük doğrusu (ideal I-V eğrileri)', 'Load line (idealised I-V curves)'), fontsize=12)
RL = np.linspace(4, 60, 400)
Ia = np.minimum(Idc, (Vdd - Vk)/RL); P = Ia**2*RL/2
ax[1].plot(RL, 10*np.log10(P*1e3), color=COB, lw=2.2)
ax[1].plot([18], [10*np.log10(562.5)], 'o', color=ACC, ms=7)
ax[1].text(19.5, 27.7, T('$R_{opt}$ = 18 Ω\n27,5 dBm', '$R_{opt}$ = 18 Ω\n27.5 dBm'), color=ACC, fontsize=10)
ax[1].plot([50], [10*np.log10(202.5)], 's', color=GR, ms=6); ax[1].text(43, 21.6, T('50 Ω: 23,1 dBm', '50 Ω: 23.1 dBm'), fontsize=10)
ax[1].text(9, 20, T('akım sınırlı', 'current-limited'), fontsize=10, color=GR)
ax[1].text(33, 25.6, T('gerilim sınırlı', 'voltage-limited'), fontsize=10, color=GR)
ax[1].set_xlabel(T('$R_L$ (Ω)', '$R_L$ (Ω)')); ax[1].set_ylabel(T('$P_{out}$ (dBm)', '$P_{out}$ (dBm)'))
ax[1].set_ylim(18, 29.5); ax[1].grid(alpha=.3)
ax[1].set_title(T('Çıkış gücü ve yük direnci', 'Output power vs load resistance'), fontsize=12)
for a in ax: a.xaxis.set_major_formatter(FMT); a.yaxis.set_major_formatter(FMT)
fig.tight_layout(); save_mpl(fig, str(OUT / f'pa-01-yuk{SUF}.svg'))
