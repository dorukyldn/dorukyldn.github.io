"""M2-01 şekilleri: RLGC hat parçası; koaksiyel hatta zayıflamanın frekansa bağlılığı."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
import schemdraw, schemdraw.elements as elm
schemdraw.use('matplotlib')
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/mikrodalga/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GR = '#888888'

# 1) RLGC parçası
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
d += elm.Dot(open=True).label('$V(z,t)$', 'left')
d += elm.Line().right(1.5)
d += elm.Resistor().right().label(r'$R\,\Delta z$')
d += elm.Inductor().right().label(r'$L\,\Delta z$')
d += elm.Line().right(1.2)
top = d.here
d += elm.Line().right(1.4)
d += elm.Line().right(1.4)
right = d.here
d += elm.Dot(open=True).label(r'$V(z+\Delta z,t)$', 'right')
d += elm.Resistor().down().at(top).label(r'$G\,\Delta z$', loc='bottom')
bot = d.here
d += elm.Capacitor().down().at((top[0]+1.4, top[1])).label(r'$C\,\Delta z$', loc='bottom')
d += elm.Line().left(top[0]).at(bot)
d += elm.Dot(open=True)
d += elm.Line().right(right[0]-bot[0]).at(bot)
d += elm.Dot(open=True)
d += elm.Arrow().right(0.7).at((0.4, 0.35)).color('#888888').label('$I(z,t)$', 'top')
d += elm.Label().at((top[0]/2+1, bot[1]-0.9)).label(r'$\leftarrow\ \Delta z\ \rightarrow$')
save_sd(d, str(OUT / f"m2-01-rlgc{SUF}.svg"))

# 2) Zayıflama: sabit RLGC tablosu vs deri etkisi + dielektrik kayıp modeli
f = np.logspace(6, 9.5, 300)
mu0 = 4e-7*np.pi; sig = 5.8e7; a, b = 0.29e-3, 1.85e-3; er = 2.25; tand = 2e-4; Z0 = 60/np.sqrt(er)*np.log(b/a)
Rs = np.sqrt(np.pi*f*mu0/sig); R = Rs/(2*np.pi)*(1/a + 1/b)
ac = R/(2*Z0)*868.6; ad = np.pi*f*np.sqrt(er)/3e8*tand*868.6
const = (0.036/(2*78.9) + 10e-6*78.9/2)*868.6
fig, ax = plt.subplots(figsize=(6.0, 2.8))
ax.loglog(f/1e6, ac+ad, color=COB, lw=1.8, label=T('toplam (model)', 'total (model)'))
ax.loglog(f/1e6, ac, color=COB, lw=1.0, ls='--', label=T('iletken (R ∝ √f)', 'conductor (R ∝ √f)'))
ax.loglog(f/1e6, ad, color=ACC, lw=1.0, ls='--', label=T('dielektrik (G ∝ f)', 'dielectric (G ∝ f)'))
ax.loglog(f/1e6, np.full_like(f, const), color=GR, lw=1.2, ls=':', label=T('sabit tablo değerleri', 'constant table values'))
ax.set_xlabel(T('frekans (MHz)', 'frequency (MHz)')); ax.set_ylabel(T('zayıflama (dB/100 m)', 'attenuation (dB/100 m)'))
ax.set_ylim(1e-2, 100); ax.legend(fontsize=8, frameon=False, loc='upper left')
ax.spines[['top', 'right']].set_visible(False)
save_mpl(fig, str(OUT / f"m2-01-zayiflama{SUF}.svg"))
print('Z0', Z0, 'at 100MHz', np.interp(100e6, f, ac+ad), np.interp(100e6, f, R))
