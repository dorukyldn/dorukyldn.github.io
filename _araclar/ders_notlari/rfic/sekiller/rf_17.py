"""RF-17 şekilleri: şönt tepede bant genişliği artışı ve tepe, grup gecikmesi, basamak cevabı, T-coil eşdeğeri."""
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
GR = '#888888'; MOR = '#7a3cff'
dec = (lambda v, n=2: f'{v:.{n}f}'.replace('.', ',')) if LANG == 'tr' else (lambda v, n=2: f'{v:.{n}f}')

def ext(eta):
    a = eta**2 - 2*eta - 2
    return np.sqrt(0.5*(-a + np.sqrt(a**2 + 4*eta**2)))
w = np.linspace(1e-4, 6, 60001)
def peak(eta):
    s = 1j*w; return 20*np.log10(abs((1+s/eta)/(1+s+s**2/eta)).max())

# 1) Artış ve tepe - eta
eta = np.linspace(0.8, 8, 300)
fig, ax = plt.subplots(figsize=(6.8, 3.4)); ax2 = ax.twinx()
ax.plot(eta, ext(eta), color=COB, lw=2); ax2.plot(eta, [peak(e) for e in eta], color=ACC, lw=2)
ax.set_xlabel(r'$\eta = R_L^2 C_L / L$'); ax.set_ylabel(T('bant genişliği artışı (×)', 'bandwidth extension (×)'), color=COB); ax2.set_ylabel(T('tepe (dB)', 'peaking (dB)'), color=ACC)
ax.set_ylim(1, 2); ax2.set_ylim(0, 4); ax.grid(alpha=0.3)
for e, t in ((np.sqrt(2), T('en geniş', 'max BW')), (1 + np.sqrt(2), T('en düz genlik', 'max flat')), (3.1, T('düz gecikme', 'flat delay'))):
    ax.plot(e, ext(e), 'o', color=COB); ax.annotate(t, (e, ext(e)), xytext=(e + 0.25, ext(e) + 0.06), fontsize=8, color=COB)
for e, t in ((1.8, T('derste "en düz"', 'lecture "max flat"')), (1.9, T('derste "düz gecikme"', 'lecture "flat delay"'))):
    ax.plot(e, ext(e), 'x', color=GR, ms=8, mew=2)
ax.text(4.3, 1.9, T('× derste söylenen 1,8 ve 1,9', '× values stated in lecture: 1.8, 1.9'), fontsize=8, color=GR)
save_mpl(fig, str(OUT / f"rf-17-eta{SUF}.svg"))

# 2) Grup gecikmesi ve basamak cevabı
sets = [(None, '#bbbbbb', T('L yok', 'no L')), (3.1, GR, r'$\eta$ = 3,1' if LANG == 'tr' else r'$\eta$ = 3.1'), (1 + np.sqrt(2), COB, r'$\eta$ = 1+√2'), (np.sqrt(2), ACC, r'$\eta$ = √2')]
fig, axs = plt.subplots(1, 2, figsize=(8.6, 3.3))
wg = np.linspace(1e-3, 3, 3000)
for e, c, t in sets:
    s = 1j*wg; Z = 1/(1+s) if e is None else (1+s/e)/(1+s+s**2/e)
    gd = -np.gradient(np.unwrap(np.angle(Z)), wg); axs[0].plot(wg, gd, color=c, lw=2, label=t)
    bw = 1 if e is None else ext(e); axs[0].plot(bw, np.interp(bw, wg, gd), 'o', color=c, ms=5)
axs[0].set_xlabel(r'$\omega\tau_C$'); axs[0].set_ylabel(T(r'grup gecikmesi / $\tau_C$', r'group delay / $\tau_C$')); axs[0].set_ylim(0, 1.6); axs[0].grid(alpha=0.3); axs[0].legend(fontsize=8)
axs[0].set_title(T('nokta: −3 dB frekansı', 'dot: −3 dB frequency'), fontsize=9)
dt = 1e-3; tt = np.arange(0, 8, dt)
for e, c, t in sets:
    if e is None: y = 1 - np.exp(-tt)
    else:
        A = np.array([[0, 1], [-e, -e]]); x = np.zeros(2); y = []
        for _ in tt:
            y.append(e*x[0] + x[1]); k1 = A @ x + [0, 1]; k2 = A @ (x + dt/2*k1) + [0, 1]; k3 = A @ (x + dt/2*k2) + [0, 1]; k4 = A @ (x + dt*k3) + [0, 1]
            x = x + dt/6*(k1 + 2*k2 + 2*k3 + k4)
        y = np.array(y)
    axs[1].plot(tt, y, color=c, lw=2, label=t)
axs[1].axhline(1, color='#555555', lw=0.8, ls=':'); axs[1].set_xlabel(r'$t/\tau_C$'); axs[1].set_ylabel(T('normalize çıkış', 'normalized output')); axs[1].set_ylim(0, 1.25); axs[1].grid(alpha=0.3)
fig.tight_layout(); save_mpl(fig, str(OUT / f"rf-17-gecikme{SUF}.svg"))

# 3) T-coil eşdeğeri
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=1.4)
d.add(elm.Dot(open=True).at((0, 2)).label('A', loc='left'))
d.add(elm.Inductor2(loops=3).right(2).at((0, 2)).label('$L_1$'))
d.add(elm.Dot()); c1 = (2, 2)
d.add(elm.Inductor2(loops=3).right(2).label('$L_2$'))
d.add(elm.Dot(open=True).label('B', loc='right'))
d.add(elm.Line().at(c1).down(1.2)); d.add(elm.Dot(open=True).label('C', loc='bottom'))
d.add(elm.Label().at((3.6, 0.9)).label('$k = M/\\sqrt{L_1L_2}$', fontsize=11))
d.add(elm.Label().at((5.8, 1.7)).label('≡', fontsize=22))
x0 = 7.2
d.add(elm.Dot(open=True).at((x0, 2)).label('A', loc='left'))
d.add(elm.Inductor2(loops=3).right(2).at((x0, 2)).label('$L_1+M$'))
d.add(elm.Dot()); c2 = (x0 + 2, 2)
d.add(elm.Inductor2(loops=3).right(2).label('$L_2+M$'))
d.add(elm.Dot(open=True).label('B', loc='right'))
d.add(elm.Inductor2(loops=2).at(c2).down(1.6).label('$-M$', loc='bottom').color(ACC))
d.add(elm.Dot(open=True).label('C', loc='bottom'))
save_sd(d, str(OUT / f"rf-17-tcoil{SUF}.svg"))
