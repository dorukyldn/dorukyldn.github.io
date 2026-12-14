"""E1-03 şekilleri: difüzyon profili ve akımı, direnç vs pn I-V, n/p yoğunlukları, dengede pn eklemi."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
from matplotlib.patches import FancyArrowPatch
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/razavi/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""

def clean(ax):
    ax.spines[['top', 'right']].set_visible(False)
    ax.set_xticks([]); ax.set_yticks([])

# 1) Difüzyon: yeniden birleşmeli ve birleşmesiz
x = np.linspace(0, 1, 200)
fig, axs = plt.subplots(1, 2, figsize=(7.4, 3.0))
axs[0].plot(x, np.exp(-3 * x), color=ACC, lw=2.2, label=T('yeniden birleşme var', 'with recombination'))
axs[0].plot(x, 1 - .8 * x, color=COB, lw=2.2, ls='--', label=T('yeniden birleşme yok', 'no recombination'))
axs[0].set_title(T('elektron yoğunluğu $n(x)$', 'electron density $n(x)$'), fontsize=11, color='black')
axs[1].plot(x, -3 * np.exp(-3 * x), color=ACC, lw=2.2)
axs[1].plot(x, np.full_like(x, -.8), color=COB, lw=2.2, ls='--')
axs[1].axhline(0, color='black', lw=.8)
axs[1].set_title(T('difüzyon akımı $J_n = qD_n\\,dn/dx$', 'diffusion current $J_n = qD_n\\,dn/dx$'), fontsize=11, color='black')
for ax in axs:
    clean(ax); ax.set_xlabel(T('$x$ (enjeksiyon noktasından uzaklık)', '$x$ (distance from injection point)'), fontsize=10)
axs[0].legend(frameon=False, fontsize=9.5)
axs[1].set_ylim(-3.2, .4)
fig.tight_layout()
save_mpl(fig, str(OUT / f"e1-03-difuzyon{SUF}.svg"))

# 2) Direnç ve pn ekleminin I-V karakteristiği
v = np.linspace(-1, 1, 300)
fig, axs = plt.subplots(1, 2, figsize=(7.4, 3.0))
axs[0].plot(v, v, color=COB, lw=2.2)
axs[0].set_title(T('n tipi parça (direnç)', 'n-type piece (resistor)'), fontsize=11, color='black')
axs[0].text(.35, .15, T('eğim $= 1/R$', 'slope $= 1/R$'), fontsize=10, color=COB)
i = 1e-4 * (np.exp(v / .08) - 1); m = i < 1.05
axs[1].plot(v[m], i[m], color=ACC, lw=2.2)
axs[1].set_title(T('pn eklemi', 'pn junction'), fontsize=11, color='black')
axs[1].text(-.95, .15, T('ters yönde\n$I_X \\approx 0$', 'reverse\n$I_X \\approx 0$'), fontsize=10, color='black')
axs[1].text(.12, .4, T('ileri yönde\nüstel artış', 'forward:\nexponential'), fontsize=10, color=ACC)
for ax in axs:
    ax.axhline(0, color='black', lw=.8); ax.axvline(0, color='black', lw=.8)
    ax.set_xlim(-1, 1); ax.set_ylim(-1.05, 1.05); ax.axis('off')
    ax.text(1.0, -.12, '$V_X$', fontsize=11, ha='right', color='black'); ax.text(.04, .98, '$I_X$', fontsize=11, color='black')
fig.tight_layout()
save_mpl(fig, str(OUT / f"e1-03-iv-karsilastirma{SUF}.svg"))

# 3) Ayrı n ve p parçalarında taşıyıcı yoğunlukları (log)
fig, axs = plt.subplots(1, 2, figsize=(7.4, 3.0), sharey=True)
for ax, (maj, mi, lmaj, lmi, title) in zip(axs, [
        (1e16, 1e4, '$n_n \\approx N_D$', '$p_n \\approx n_i^2/N_D$', T('n tipi', 'n-type')),
        (1e16, 1e4, '$p_p \\approx N_A$', '$n_p \\approx n_i^2/N_A$', T('p tipi', 'p-type'))]):
    ax.semilogy([0, 1], [maj, maj], color=COB if 'n_n' in lmaj else ACC, lw=2.4)
    ax.semilogy([0, 1], [mi, mi], color=ACC if 'n_n' in lmaj else COB, lw=2.4)
    ax.text(.5, maj * 6, lmaj, ha='center', fontsize=11, color='black'); ax.text(.5, mi * 8, lmi, ha='center', fontsize=11, color='black')
    ax.set_title(title, fontsize=11, color='black'); ax.set_xticks([]); ax.set_xlabel('$x$')
    ax.set_ylim(1e2, 1e18); ax.spines[['top', 'right']].set_visible(False)
axs[0].set_ylabel(T('yoğunluk (cm$^{-3}$)', 'density (cm$^{-3}$)'))
fig.text(.5, -.02, T('(örnek: $N_D = N_A = 10^{16}$ cm$^{-3}$; mavi = elektron, turuncu = boşluk)', '(example: $N_D = N_A = 10^{16}$ cm$^{-3}$; blue = electrons, orange = holes)'),
         ha='center', fontsize=9.5, color='black')
fig.tight_layout()
save_mpl(fig, str(OUT / f"e1-03-yogunluklar{SUF}.svg"))

# 4) Dengede pn eklemi (n solda, p sağda — derstekiyle aynı)
fig, ax = plt.subplots(figsize=(7.0, 3.4))
ax.add_patch(plt.Rectangle((0, 0), 4, 2, fc='#9db4f5', ec='black', lw=1.3, alpha=.35))
ax.add_patch(plt.Rectangle((4, 0), 4, 2, fc='#ffb59e', ec='black', lw=1.3, alpha=.35))
ax.add_patch(plt.Rectangle((3.1, 0), 1.8, 2, fc='#fefefe', ec='none', alpha=.85))
ax.plot([4, 4], [0, 2], color='black', lw=1, ls=':')
ax.text(1.4, 2.2, 'n', fontsize=14, ha='center', color=COB, weight='bold'); ax.text(6.6, 2.2, 'p', fontsize=14, ha='center', color=ACC, weight='bold')
rng = np.random.default_rng(3)
for _ in range(16):  # serbest elektronlar (n bölgesi)
    xx, yy = rng.uniform(.2, 2.9), rng.uniform(.2, 1.8); ax.plot(xx, yy, 'o', ms=5, color=COB)
for _ in range(16):  # boşluklar (p bölgesi)
    xx, yy = rng.uniform(5.1, 7.8), rng.uniform(.2, 1.8); ax.plot(xx, yy, 'o', ms=5.5, mfc='none', mec=ACC, mew=1.6)
for yy in (.35, .85, 1.35, 1.8):
    for xx in (3.3, 3.7):
        ax.add_patch(plt.Circle((xx, yy), .14, fc='#fefefe', ec=COB, lw=1.2)); ax.text(xx, yy, '+', ha='center', va='center', fontsize=10, color=COB, weight='bold')
    for xx in (4.3, 4.7):
        ax.add_patch(plt.Circle((xx, yy), .14, fc='#fefefe', ec=ACC, lw=1.2)); ax.text(xx, yy, '−', ha='center', va='center', fontsize=10, color=ACC, weight='bold')
ax.add_patch(FancyArrowPatch((3.15, -.35), (4.85, -.35), arrowstyle='-|>', mutation_scale=14, color='black', lw=1.8))
ax.text(4, -.7, '$E$', ha='center', fontsize=12, color='black')
ax.annotate('', (3.1, 2.55), (4.9, 2.55), arrowprops=dict(arrowstyle='<->', color='black'))
ax.text(4, 2.68, T('fakirleşmiş bölge', 'depletion region'), ha='center', fontsize=10, color='black')
ax.text(1.5, -.6, T('elektron difüzyonu →', 'electron diffusion →'), ha='center', fontsize=9.5, color=COB)
ax.text(6.5, -.6, T('← boşluk difüzyonu', '← hole diffusion'), ha='center', fontsize=9.5, color=ACC)
ax.set_xlim(-.2, 8.2); ax.set_ylim(-1.0, 3.0); ax.set_aspect('equal'); ax.axis('off')
save_mpl(fig, str(OUT / f"e1-03-pn-denge{SUF}.svg"))
print("ok")
