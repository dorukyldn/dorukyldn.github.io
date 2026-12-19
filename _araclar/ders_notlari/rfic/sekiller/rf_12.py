"""RF-12 şekilleri: NMOS kesitinde kanalın oluşumu, I-V eğrileri, küçük işaret modeli, Cgs/Cgd'nin VDS ile değişimi."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
from matplotlib.patches import Rectangle, Polygon
import schemdraw, schemdraw.elements as elm
schemdraw.use('matplotlib')
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/rfic/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GR = '#888888'

# 1) Dört aşama
fig, axs = plt.subplots(2, 2, figsize=(8.4, 5.2))
ttl = [T('(a) $V_G$ = 0: yalnız eklem tükenimleri', '(a) $V_G$ = 0: junction depletion only'),
       T('(b) küçük $V_G$: delikler itilir', '(b) small $V_G$: holes repelled'),
       T('(c) $V_G > V_T$: evirtim kanalı', '(c) $V_G > V_T$: inversion channel'),
       T('(d) $V_{DS}$ > 0: kanal kaynağa yığılır, kısılır', '(d) $V_{DS}$ > 0: channel tapers, pinches off')]
rng = np.random.default_rng(1)
for k, ax in enumerate(axs.flat):
    ax.add_patch(Rectangle((0, 0), 10, 4, fc=GR, alpha=0.15))
    for x0 in (0.5, 7.0):
        ax.add_patch(Rectangle((x0, 2.6), 2.5, 1.4, fc=COB, alpha=0.45))
    ax.text(1.75, 3.2, 'n+', ha='center', fontsize=9); ax.text(8.25, 3.2, 'n+', ha='center', fontsize=9)
    ax.text(1.75, 4.9, 'S', ha='center', fontsize=9); ax.text(8.25, 4.9, 'D', ha='center', fontsize=9)
    ax.add_patch(Rectangle((3.0, 4.0), 4.0, 0.25, fc=ACC, alpha=0.5)); ax.add_patch(Rectangle((3.0, 4.25), 4.0, 0.45, fc='#555555', alpha=0.8))
    ax.text(5, 4.85, 'G', ha='center', fontsize=9)
    ax.text(9.6, 0.4, 'p', ha='center', fontsize=9)
    for x0 in (0.5, 7.0):
        ax.plot([x0 - 0.15, x0 - 0.15, x0 + 2.65, x0 + 2.65], [4, 2.45, 2.45, 4], color=GR, ls=':', lw=1)
    hx = rng.uniform(0.3, 9.7, 60); hy = rng.uniform(0.3, 2.2, 60)
    if k >= 1:
        m = ~((hx > 3.0) & (hx < 7.0) & (hy > 1.3)); hx, hy = hx[m], hy[m]
        for x in np.linspace(3.3, 6.7, 9):
            for y in (2.0, 2.8, 3.5): ax.text(x, y, '−', ha='center', va='center', fontsize=7, color=GR)
    ax.plot(hx, hy, 'o', ms=3, mfc='none', mec=ACC)
    if k == 2: ax.add_patch(Rectangle((3.0, 3.75), 4.0, 0.22, fc=COB))
    if k == 3: ax.add_patch(Polygon([(3.0, 3.97), (6.3, 3.97), (3.0, 3.62)], fc=COB))
    ax.set_title(ttl[k], fontsize=9); ax.set_xlim(0, 10); ax.set_ylim(0, 5.2); ax.set_aspect('equal'); ax.axis('off')
fig.tight_layout(); save_mpl(fig, str(OUT / f"rf-12-kanal{SUF}.svg"))

# 2) I-V (kare yasası, VT = 0.4 V, k = 2 mA/V^2, lambda = 0.1)
VT, k, lam = 0.4, 2e-3, 0.1
fig, axs = plt.subplots(1, 2, figsize=(8.4, 3.2))
vg = np.linspace(0, 1.2, 300); axs[0].plot(vg, 1e3 * 0.5 * k * np.clip(vg - VT, 0, None) ** 2, color=COB, lw=2)
axs[0].axvline(VT, color=ACC, ls='--', lw=1); axs[0].text(VT + 0.02, 0.5, '$V_T$', color=ACC)
axs[0].set_xlabel('$V_{GS}$ (V)'); axs[0].set_ylabel('$I_D$ (mA)'); axs[0].grid(alpha=0.3)
vd = np.linspace(0, 1.2, 300)
for vgs, c in ((0.6, GR), (0.8, ACC), (1.0, COB)):
    vov = vgs - VT
    i = np.where(vd < vov, k * (vov * vd - vd ** 2 / 2), 0.5 * k * vov ** 2) * (1 + lam * vd)
    axs[1].plot(vd, 1e3 * i, color=c, lw=2, label=f'$V_{{GS}}$ = {vgs:.1f} V'.replace('.', ',' if LANG == 'tr' else '.'))
vov = np.linspace(0, 0.6, 50); axs[1].plot(vov, 1e3 * 0.5 * k * vov ** 2 * (1 + lam * vov), color='#555555', ls=':', lw=1)
axs[1].set_xlabel('$V_{DS}$ (V)'); axs[1].set_ylabel('$I_D$ (mA)'); axs[1].grid(alpha=0.3); axs[1].legend(fontsize=8, loc='lower right')
axs[1].text(0.95, 0.30, T('doyma (kısılma)', 'saturation (pinch-off)'), fontsize=8, ha='center')
axs[1].text(0.03, 0.33, T('doğrusal', 'linear'), fontsize=8)
fig.tight_layout(); save_mpl(fig, str(OUT / f"rf-12-iv{SUF}.svg"))

# 3) Küçük işaret modeli
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=1.6)
d.add(elm.Dot(open=True).at((0, 1.5))); d.add(elm.Label().at((-0.3, 1.5)).label('G', halign='right'))
d.add(elm.Gap().down().at((0, 1.5)).to((0, -1.5)).label(['+', '$v_{gs}$', '−']))
d.add(elm.Line().at((0, -1.5)).to((3, -1.5)))
d.add(elm.Dot().at((3, 1.5))); d.add(elm.Line().right(5).at((3, 1.5)))
d.add(elm.SourceControlledI().down(3).at((3, 1.5)).label('$g_m v_{gs}$', loc='top').reverse())
d.add(elm.SourceControlledI().down(3).at((5.5, 1.5)).label('$g_{mb} v_{bs}$', loc='bottom').reverse())
d.add(elm.Resistor().down(3).at((8, 1.5)).label('$r_o$', loc='bottom'))
d.add(elm.Line().right(5).at((3, -1.5)))
d.add(elm.Dot(open=True).at((8, 1.5))); d.add(elm.Label().at((8.4, 1.5)).label('D', halign='left'))
d.add(elm.Dot(open=True).at((3, -1.5))); d.add(elm.Label().at((2.6, -1.5)).label('S', halign='right'))
d.add(elm.Label().at((0, 2.2)).label(T('(kapı akımı yok)', '(no gate current)'), fontsize=10))
save_sd(d, str(OUT / f"rf-12-kucuk{SUF}.svg"))

# 4) Cgs ve Cgd (Meyer, kesişme hariç) - VDS ile
vov = 0.4; vds = np.linspace(0, 0.8, 400)
v = np.minimum(vds, vov)
cgs = 2 / 3 * (1 - ((vov - v) / (2 * vov - v)) ** 2)
cgd = 2 / 3 * (1 - (vov / (2 * vov - v)) ** 2)
fig, ax = plt.subplots(figsize=(6.4, 3.2))
ax.plot(vds / vov, cgs, color=COB, lw=2, label='$C_{gs}$'); ax.plot(vds / vov, cgd, color=ACC, lw=2, label='$C_{gd}$')
ax.plot([1, 1], [2 / 3, 1 / 3], 'x', color=GR, ms=9, mew=2, label=T('derste söylenen (2/3, 1/3)', 'stated in lecture (2/3, 1/3)'))
ax.axvline(1, color=GR, ls=':', lw=1)
ax.set_xlabel(T('$V_{DS}/(V_{GS}-V_T)$ (1 = kısılma)', '$V_{DS}/(V_{GS}-V_T)$ (1 = pinch-off)')); ax.set_ylabel(r'$C / (W L C_{ox})$')
ax.set_ylim(0, 0.75); ax.grid(alpha=0.3); ax.legend(fontsize=9, loc='center right')
save_mpl(fig, str(OUT / f"rf-12-cgs{SUF}.svg"))
