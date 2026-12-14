"""E1-01 şekilleri: alıcı-verici blok diyagramı, Si kristali, n_i(T), boşluk hareketi, katkılama."""
import math, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
import schemdraw, schemdraw.elements as elm, schemdraw.dsp as dsp
schemdraw.use('matplotlib')
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/razavi/img"
OUT.mkdir(parents=True, exist_ok=True)
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""

# 1) Basit alıcı-verici
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=1.6)
d += dsp.Box(w=2.3, h=1).label(T('Mikrofon','Microphone'))
d += dsp.Arrow().right(0.8)
d += dsp.Amp().label(T('Ses\nkuvv.','Audio\namp'), 'bottom', ofst=0.15)
d += dsp.Arrow().right(0.8)
mix = dsp.Mixer().anchor('W'); d += mix
d += dsp.Arrow().right(0.8).at(mix.E)
pa = dsp.Amp().label('PA', 'bottom', ofst=0.15); d += pa
d += dsp.Line().right(0.6).at(pa.out)
d += dsp.Antenna()
d += dsp.Arrow().down(1.2).at(mix.S).reverse()
d += dsp.Oscillator().anchor('N').label(T('Osilatör\n(taşıyıcı, ör. 1 GHz)','Oscillator\n(carrier, e.g. 1 GHz)'), 'bottom', ofst=0.15)
d += elm.Label().at((mix.center[0], mix.center[1] + 0.95)).label(T('Modülatör','Modulator'))
# alıcı
y = -5.2
ant = dsp.Antenna().at((1.4, y)); d += ant
d += dsp.Line().down(0.6).at((1.4, y))
d += dsp.Line().right(0.6)
d += dsp.Amp().label('LNA', 'bottom', ofst=0.15)
d += dsp.Arrow().right(0.8)
d += dsp.Box(w=2.4, h=1).label(T('İşleme /\ndemodülasyon','Processing /\ndemodulation'))
d += dsp.Arrow().right(0.8)
d += dsp.Speaker()
d += elm.Label().at((-0.6, 1.4)).label(T('Verici','Transmitter'), halign='left', fontsize=12)
d += elm.Label().at((-0.6, y + 0.9)).label(T('Alıcı','Receiver'), halign='left', fontsize=12)
save_sd(d, str(OUT / f"e1-01-alici-verici{SUF}.svg"))

# ortak kristal çizimi
def lattice(ax, n=4, special=None, broken=None, free=None, hole=None, label_center=None):
    """n×n Si kafesi; her bağ iki noktalı çizgi (paylaşılan elektron çifti)."""
    s = 1.0
    for i in range(n):
        for j in range(n):
            x, y = i * s, j * s
            for dx, dy in ((1, 0), (0, 1)):
                if i + dx < n and j + dy < n:
                    ax.plot([x, x + dx * s], [y, y + dy * s], color='black', lw=1.2, alpha=.35)
                    for f in (0.38, 0.62):
                        key = (i, j, dx, dy, f)
                        px, py = x + dx * s * f, y + dy * s * f
                        px += -dy * 0.06 * (1 if f < .5 else -1) * 0
                        if broken and key in broken:
                            ax.add_patch(plt.Circle((px, py), .07, fill=False, ec=ACC, lw=1.6))
                        else:
                            ax.plot(px, py, 'o', ms=4.2, color=COB)
            lab = 'Si'
            fc = 'none'
            if special and (i, j) == special[0]:
                lab = special[1]; fc = ACC
            ax.add_patch(plt.Circle((x, y), .24, fc='#fefefe' if fc == 'none' else fc, ec='black', lw=1.3, alpha=1))
            ax.text(x, y, lab, ha='center', va='center', fontsize=10, color='#111111' if fc == 'none' else '#fefefe', weight='bold')
    if free:
        ax.plot(*free, 'o', ms=6, color=ACC)
        ax.annotate(T('serbest\nelektron','free\nelectron'), free, (n - .2, free[1] + .3), color=ACC, fontsize=10,
                    arrowprops=dict(arrowstyle='->', color=ACC))
    ax.set_xlim(-.6, n + .9); ax.set_ylim(-.6, n - .4); ax.set_aspect('equal'); ax.axis('off')

# 2) Saf Si kristali + termal olarak kopan elektron
fig, ax = plt.subplots(figsize=(5.4, 4.2))
lattice(ax, broken={(1, 1, 1, 0, 0.62)}, free=(1.75, 1.35))
ax.annotate(T('boşluk\n(hole)','hole'), (1.62, 1.0), (3.8, 0.6), color=ACC, fontsize=10, arrowprops=dict(arrowstyle='->', color=ACC))
save_mpl(fig, str(OUT / f"e1-01-si-kristal{SUF}.svg"))

# 3) n_i(T): Si ve Ge, aynı ifade, farklı Eg
k = 8.617e-5
TT = np.linspace(150, 500, 300)
fig, ax = plt.subplots(figsize=(6, 3.6))
for Eg, name, c in ((0.66, T('Ge  ($E_g$≈0,66 eV)','Ge  ($E_g$≈0.66 eV)'), ACC), (1.12, T('Si  ($E_g$≈1,12 eV)','Si  ($E_g$≈1.12 eV)'), COB)):
    ax.semilogy(TT, 5.2e15 * TT**1.5 * np.exp(-Eg / (2 * k * TT)), color=c, lw=2.2, label=name)
ax.axvline(300, color='black', ls=':', lw=1)
ax.plot(300, 1.06e10, 'o', color=COB); ax.annotate(r'$n_i \approx 10^{10}$ cm$^{-3}$ (300 K)', (300, 1.06e10), (320, 1e7), fontsize=10,
                                                     arrowprops=dict(arrowstyle='->', color='black'))
ax.set_xlabel(T('Mutlak sıcaklık T (K)','Absolute temperature T (K)')); ax.set_ylabel(T('$n_i$ (elektron/cm$^3$)','$n_i$ (electrons/cm$^3$)'))
ax.legend(frameon=False, loc='lower right'); ax.grid(alpha=.25, which='both')
for s_ in ax.spines.values(): s_.set_color('black')
ax.tick_params(colors='black')
save_mpl(fig, str(OUT / f"e1-01-ni-sicaklik{SUF}.svg"))

# 4) Boşluk hareketi: üç anlık görüntü (alt alta)
fig, axs = plt.subplots(3, 1, figsize=(5.4, 4.6))
for k_, ax in enumerate(axs):
    n = 5
    for i in range(n - 1):
        ax.plot([i, i + 1], [0, 0], color='black', alpha=.3, lw=1.2)
    for i in range(n - 1):
        for f in (.38, .62):
            if i == k_ + 1 and f == .38:
                ax.add_patch(plt.Circle((i + f, 0), .07, fill=False, ec=ACC, lw=1.8))
            else:
                ax.plot(i + f, 0, 'o', ms=5, color=COB)
    for i in range(n):
        ax.add_patch(plt.Circle((i, 0), .24, fc='#fefefe', ec='black', lw=1.3))
        ax.text(i, 0, 'Si', ha='center', va='center', fontsize=10, weight='bold', color='#111111')
    if k_ < 2:
        ax.annotate('', (k_ + 1.42, .1), (k_ + 2.38, .1), arrowprops=dict(arrowstyle='->', color=COB, lw=1.4, connectionstyle='arc3,rad=.45'))
    ax.text(-.75, 0, ['$t=0$', '$t=t_1$', '$t=t_2$'][k_], fontsize=11, ha='right', va='center', color='black')
    ax.set_xlim(-1.6, n - .5); ax.set_ylim(-.45, .6); ax.set_aspect('equal'); ax.axis('off')
fig.text(.55, .02, T('elektron sağdan sola atlar  ⇒  boşluk (+) soldan sağa ilerler','electrons hop right to left  ⇒  the hole (+) moves left to right'), ha='center', fontsize=10.5, color=ACC)
save_mpl(fig, str(OUT / f"e1-01-bosluk-hareketi{SUF}.svg"))

# 5) Fosfor katkılama
fig, ax = plt.subplots(figsize=(5.4, 4.2))
lattice(ax, special=((1, 2), 'P'), free=(1.3, 2.4))
ax.text(1, 2.62, 'fazla (5.) elektron', fontsize=9.5, color=ACC, ha='left') if False else None
save_mpl(fig, str(OUT / f"e1-01-fosfor-katki{SUF}.svg"))
print("ok")
