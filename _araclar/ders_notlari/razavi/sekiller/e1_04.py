"""E1-04 şekilleri: Bluetooth FM verici, dengede akım dengesi ve V0, V0-katkı, ters kutuplama, Cj(VR)."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/razavi/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
def arrow(ax, a, b, c='black', lw=1.6, ms=13):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle='-|>', mutation_scale=ms, color=c, lw=lw))

# 1) Bluetooth FM verici: veri -> VCO -> PA -> anten, dalga biçimleriyle
fig = plt.figure(figsize=(6.4, 3.8))
ax = fig.add_axes([0, .45, 1, .55]); ax.axis('off'); ax.set_xlim(0, 10); ax.set_ylim(0, 3)
def blk(x, w, txt):
    ax.add_patch(FancyBboxPatch((x, 1.0), w, 1.0, boxstyle='round,pad=0.02', fc='none', ec='black', lw=1.5))
    ax.text(x + w / 2, 1.5, txt, ha='center', va='center', fontsize=10.5, color='black')
ax.text(.8, 1.5, T('veri\n1 Mb/s', 'data\n1 Mb/s'), ha='center', va='center', fontsize=10, color=COB)
arrow(ax, (1.5, 1.5), (2.4, 1.5)); blk(2.4, 2.2, 'VCO'); ax.text(3.5, .7, T('gerilim kontrollü osilatör\n(≈2,4 GHz)', 'voltage-controlled oscillator\n(≈2.4 GHz)'), ha='center', va='top', fontsize=9, color='black')
arrow(ax, (4.6, 1.5), (5.6, 1.5))
ax.add_patch(plt.Polygon([(5.6, 1.0), (5.6, 2.0), (6.6, 1.5)], fc='none', ec='black', lw=1.5)); ax.text(6.1, .7, 'PA', ha='center', va='top', fontsize=10, color='black')
ax.plot([6.6, 7.6, 7.6], [1.5, 1.5, 2.1], color='black', lw=1.5)
ax.add_patch(plt.Polygon([(7.25, 2.7), (7.95, 2.7), (7.6, 2.1)], fc='none', ec='black', lw=1.5))
ax.text(8.3, 2.4, T('anten', 'antenna'), fontsize=10, color='black')
t = np.linspace(0, 4, 4000)
bits = np.array([1, 0, 1, 1, 0, 1, 0, 0])
d = bits[np.minimum((t / .5).astype(int), 7)]
a1 = fig.add_axes([.06, .25, .9, .17]); a1.step(t, d, where='post', color=COB, lw=1.8); a1.axis('off'); a1.set_ylim(-.3, 1.3)
a1.text(-.05, .5, T('veri', 'data'), ha='right', va='center', fontsize=10, color=COB, transform=a1.transData)
f = 4 + 4 * d; ph = 2 * np.pi * np.cumsum(f) * (t[1] - t[0])
a2 = fig.add_axes([.06, .02, .9, .2]); a2.plot(t, np.sin(ph), color=ACC, lw=1.1); a2.axis('off')
a2.text(-.05, 0, T('FM\nçıkış', 'FM\noutput'), ha='right', va='center', fontsize=10, color=ACC, transform=a2.transData)
save_mpl(fig, str(OUT / f"e1-04-bluetooth{SUF}.svg"))

# pn çubuğu çizim yardımcısı
def junction(ax, x0, w, dep_l, dep_r, ions=True, y0=0, h=2):
    ax.add_patch(plt.Rectangle((x0, y0), w / 2, h, fc='#9db4f5', ec='black', lw=1.3, alpha=.35))
    ax.add_patch(plt.Rectangle((x0 + w / 2, y0), w / 2, h, fc='#ffb59e', ec='black', lw=1.3, alpha=.35))
    m = x0 + w / 2
    ax.add_patch(plt.Rectangle((m - dep_l, y0), dep_l + dep_r, h, fc='#fefefe', ec='none', alpha=.85))
    ax.plot([m, m], [y0, y0 + h], color='black', lw=.8, ls=':')
    ax.text(x0 + .25, y0 + h - .45, 'n', fontsize=13, ha='center', color=COB, weight='bold')
    ax.text(x0 + w - .25, y0 + h - .45, 'p', fontsize=13, ha='center', color=ACC, weight='bold')
    if ions:
        for yy in np.linspace(y0 + .3, y0 + h - .3, 4):
            for xx in np.arange(m - dep_l + .2, m, .4):
                ax.text(xx, yy, '+', ha='center', va='center', fontsize=11, color=COB, weight='bold')
            for xx in np.arange(m + .2, m + dep_r, .4):
                ax.text(xx, yy, '−', ha='center', va='center', fontsize=11, color=ACC, weight='bold')
    return m

# 2) Denge: difüzyon = sürüklenme, V0 = V(x1) - V(x2)
fig, ax = plt.subplots(figsize=(7.0, 3.6))
m = junction(ax, 0, 8, .9, .9)
for xx, lab in ((m - .9, '$x_1$'), (m + .9, '$x_2$')):
    ax.plot([xx, xx], [-.25, 2.0], color='black', lw=1, ls='--'); ax.text(xx, -.55, lab, ha='center', fontsize=11, color='black')
arrow(ax, (6.6, 1.4), (5.3, 1.4), ACC); ax.text(6.0, 2.25, T('boşluk difüzyonu', 'hole diffusion'), fontsize=9.5, color=ACC, ha='center')
arrow(ax, (5.3, .6), (6.6, .6), ACC, ms=11); ax.text(6.0, -.45, T('boşluk sürüklenmesi', 'hole drift'), fontsize=9.5, color=ACC, ha='center')
arrow(ax, (1.4, 1.4), (2.7, 1.4), COB); ax.text(2.0, 2.25, T('elektron difüzyonu', 'electron diffusion'), fontsize=9.5, color=COB, ha='center')
arrow(ax, (2.7, .6), (1.4, .6), COB, ms=11); ax.text(2.0, -.45, T('elektron sürüklenmesi', 'electron drift'), fontsize=9.5, color=COB, ha='center')
arrow(ax, (m - .8, 2.35), (m + .8, 2.35), 'black'); ax.text(m, 2.5, '$E$', ha='center', fontsize=12, color='black')
ax.text(m - 1.25, -1.05, '+', fontsize=14, color='black', ha='center'); ax.text(m + 1.25, -1.05, '−', fontsize=14, color='black', ha='center')
ax.text(m, -1.05, '$V_0$', fontsize=13, color='black', ha='center')
ax.set_xlim(-.2, 8.2); ax.set_ylim(-1.3, 2.9); ax.set_aspect('equal'); ax.axis('off')
save_mpl(fig, str(OUT / f"e1-04-denge-akimlar{SUF}.svg"))

# 3) V0'ın katkıya bağlılığı (NA = ND = N)
N = np.logspace(14, 18, 200)
VT = .02585; ni = 1.08e10
fig, ax = plt.subplots(figsize=(6, 3.4))
ax.semilogx(N, VT * np.log(N * N / ni**2), color=COB, lw=2.2, label='$N_A = N_D = N$')
ax.semilogx(N, VT * np.log(1e18 * N / ni**2), color=ACC, lw=2.2, ls='--', label='$N_A = 10^{18}$, $N_D = N$')
ax.plot(1e16, VT * np.log(1e32 / ni**2), 'o', color=COB)
ax.annotate('≈ 0,71 V' if LANG == 'tr' else '≈ 0.71 V', (1e16, VT * np.log(1e32 / ni**2)), (2e16, .55), fontsize=10, arrowprops=dict(arrowstyle='->', color='black'))
ax.set_xlabel(T('katkı yoğunluğu $N$ (cm$^{-3}$)', 'doping density $N$ (cm$^{-3}$)')); ax.set_ylabel('$V_0$ (V)')
ax.grid(alpha=.25, which='both'); ax.legend(frameon=False, fontsize=10)
save_mpl(fig, str(OUT / f"e1-04-v0-katki{SUF}.svg"))

# 4) Ters kutuplama: fakirleşmiş bölge genişler, kondansatör benzetmesi
fig, axs = plt.subplots(1, 2, figsize=(8.0, 3.4))
for ax, (dl, title) in zip(axs, ((.6, T('denge ($V_R = 0$)', 'equilibrium ($V_R = 0$)')), (1.3, T('ters kutuplama ($V_R > 0$)', 'reverse bias ($V_R > 0$)')))):
    m = junction(ax, 0, 6, dl, dl)
    ax.add_patch(plt.Rectangle((m - dl - .12, 2.55), .12, .9, fc='black', ec='black'))
    ax.add_patch(plt.Rectangle((m + dl, 2.55), .12, .9, fc='black', ec='black'))
    ax.plot([m - dl - .7, m - dl - .12], [3.0, 3.0], color='black', lw=1.4); ax.plot([m + dl + .12, m + dl + .7], [3.0, 3.0], color='black', lw=1.4)
    ax.text(m, 3.65, title, ha='center', fontsize=10.5, color='black')
    ax.set_xlim(-.2, 6.2); ax.set_ylim(-1.3, 4.0); ax.set_aspect('equal'); ax.axis('off')
ax = axs[1]
ax.plot([0, 0, 2.6], [1, -.8, -.8], color='black', lw=1.3); ax.plot([3.4, 6, 6], [-.8, -.8, 1], color='black', lw=1.3)
ax.plot([2.6, 2.6], [-1.15, -.45], color='black', lw=2.2); ax.plot([3.4, 3.4], [-1.0, -.6], color='black', lw=3.5)
ax.text(2.45, -.35, '+', fontsize=12, color='black', ha='right'); ax.text(3.55, -.35, '−', fontsize=12, color='black')
ax.text(3.0, -1.25, '$V_R$', ha='center', va='top', fontsize=11, color='black')
axs[0].text(3, -.6, T('dar bölge → büyük $C_j$', 'narrow region → large $C_j$'), ha='center', fontsize=10, color='black')
fig.text(.5, .0, T('n ve p bölgeleri iletken "plakalar", fakirleşmiş bölge yalıtkan gibidir', 'the n and p regions act as conductive "plates", the depletion region as the insulator'), ha='center', fontsize=9.5, color='black')
save_mpl(fig, str(OUT / f"e1-04-ters-kutuplama{SUF}.svg"))

# 5) Cj(VR)
VR = np.linspace(0, 5, 200); V0 = .75
fig, ax = plt.subplots(figsize=(6, 3.3))
ax.plot(VR, 1 / np.sqrt(1 + VR / V0), color=COB, lw=2.2)
ax.set_xlabel(T('ters kutuplama gerilimi $V_R$ (V)', 'reverse-bias voltage $V_R$ (V)')); ax.set_ylabel('$C_j / C_{j0}$')
ax.set_ylim(0, 1.05); ax.grid(alpha=.25)
ax.text(2.2, .7, '$C_j = \\dfrac{C_{j0}}{\\sqrt{1 + V_R/V_0}}$', fontsize=13, color='black')
ax.text(3.5, .15, '$V_0 = 0{,}75$ V' if LANG == 'tr' else '$V_0 = 0.75$ V', fontsize=10, color='black')
save_mpl(fig, str(OUT / f"e1-04-cj-vr{SUF}.svg"))
print("ok")
