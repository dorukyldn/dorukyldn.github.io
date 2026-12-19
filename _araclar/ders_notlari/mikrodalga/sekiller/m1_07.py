"""M1-07 şekilleri: Maxwell'den durgunluğa ve dalgaya harita; devre teorisinin geçerli olduğu en yüksek frekans."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
from matplotlib.patches import FancyBboxPatch
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/mikrodalga/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GR = '#888888'

fig, ax = plt.subplots(figsize=(6.6, 3.6)); ax.set_xlim(0, 12); ax.set_ylim(0, 6.6); ax.axis('off')
def box(x, y, w, h, t, c=COB, lw=1.3):
    ax.add_patch(FancyBboxPatch((x - w/2, y - h/2), w, h, boxstyle='round,pad=0.06', fc='none', ec=c, lw=lw))
    ax.text(x, y, t, ha='center', va='center', fontsize=8.6, linespacing=1.3)
def arr(x1, y1, x2, y2, t=None, c=GR):
    ax.annotate('', xy=(x2, y2), xytext=(x1, y1), arrowprops=dict(arrowstyle='->', color=c, lw=1.1))
    if t: ax.text((x1 + x2)/2 + 0.1, (y1 + y2)/2, t, fontsize=7.8, color=c)
box(6, 5.9, 6.4, 0.9, T('Maxwell denklemleri + kurucu bağıntılar\n(+ Lorentz kuvveti)', "Maxwell's equations + constitutive relations\n(+ Lorentz force)"), ACC, 2)
box(2.0, 3.8, 3.2, 0.9, T('Elektrostatik\nyalnız E, D, ρ', 'Electrostatics\nonly E, D, ρ'))
box(6.0, 3.8, 3.2, 0.9, T('Manyetostatik\nyalnız H, B, J', 'Magnetostatics\nonly H, B, J'))
box(10.0, 3.8, 3.2, 0.9, T('Dalga denklemi\n(iki rotasyonel birlikte)', 'Wave equation\n(both curls together)'))
box(2.0, 1.9, 3.2, 0.9, T('∇×E = 0 → potansiyel V\n+ Gauss → Laplace', '∇×E = 0 → potential V\n+ Gauss → Laplace'))
box(2.0, 0.5, 3.2, 0.7, T('kapasitans', 'capacitance'))
box(6.0, 1.9, 3.2, 0.9, T('∇·B = 0, ∇×H = J\nendüktans', '∇·B = 0, ∇×H = J\ninductance'))
box(10.0, 1.9, 3.2, 0.9, T('iletim hatları, dalga\nkılavuzları, antenler', 'transmission lines,\nwaveguides, antennas'))
arr(4.2, 5.45, 2.4, 4.25, 'ω = 0'); arr(6.0, 5.45, 6.0, 4.25, 'ω = 0'); arr(7.8, 5.45, 9.6, 4.25, 'ω ≠ 0', ACC)
arr(2.0, 3.35, 2.0, 2.35); arr(2.0, 1.45, 2.0, 0.85); arr(6.0, 3.35, 6.0, 2.35); arr(10.0, 3.35, 10.0, 2.35, None, ACC)
save_mpl(fig, str(OUT / f"m1-07-harita{SUF}.svg"))

L = np.logspace(-4, 0, 200)
fig, ax = plt.subplots(figsize=(5.8, 3.0))
for ee, n, c in [(1, T('hava (εeff = 1)', 'air (εeff = 1)'), GR), (3.3, T('FR-4 mikroşerit (εeff ≈ 3,3)', 'FR-4 microstrip (εeff ≈ 3.3)'), COB), (7.0, T('yonga üstü (εeff ≈ 7)', 'on chip (εeff ≈ 7)'), ACC)]:
    ax.loglog(L*1e3, 299792458/(10*L*np.sqrt(ee))/1e9, color=c, lw=1.8, label=n)
ax.plot([40], [0.75], 'o', color=GR); ax.text(46, 0.85, '4 cm → 750 MHz', fontsize=8)
ax.plot([40], [0.413], 'o', color=COB); ax.text(9, 0.2, '413 MHz', fontsize=8, color=COB)
ax.set_xlabel(T('devrenin en büyük boyutu (mm)', 'largest circuit dimension (mm)'))
ax.set_ylabel(T('f_max (GHz), boyut = λ/10', 'f_max (GHz), size = λ/10'))
ax.grid(alpha=0.3, which='major'); ax.legend(fontsize=8, loc='upper right')
save_mpl(fig, str(OUT / f"m1-07-sinir{SUF}.svg"))
