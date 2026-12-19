"""M6-04 şekilleri: iki kapılı ağda S parametreleri; 3 dB T zayıflatıcı."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/mikrodalga/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GR = '#888888'
import matplotlib.pyplot as plt
import schemdraw, schemdraw.elements as elm

# ---- 1) İki kapılı ağda S parametrelerinin anlamı
fig, ax = plt.subplots(figsize=(6.0, 2.9)); ax.set_xlim(-4.6, 4.6); ax.set_ylim(-1.9, 1.9); ax.axis('off'); ax.set_aspect('equal')
ax.add_patch(plt.Rectangle((-1.0, -1.1), 2.0, 2.2, fc='#e8eeff', ec=COB, lw=1.4))
ax.text(0, 0, T('iki kapılı\nağ', 'two-port\nnetwork'), ha='center', va='center', fontsize=9)
def ok(x0, x1, y, c):
    ax.annotate('', xy=(x1, y), xytext=(x0, y), arrowprops=dict(arrowstyle='-|>', color=c, lw=1.3, mutation_scale=10))
ok(-3.6, -1.1, 0.55, COB); ax.text(-4.0, 0.55, '$V_1^+$', color=COB, ha='center', va='center', fontsize=9)
ok(-1.1, -3.6, -0.55, GR); ax.text(-4.0, -0.55, '$V_1^-$', color=GR, ha='center', va='center', fontsize=9)
ok(3.6, 1.1, 0.55, COB); ax.text(4.0, 0.55, '$V_2^+$', color=COB, ha='center', va='center', fontsize=9)
ok(1.1, 3.6, -0.55, GR); ax.text(4.0, -0.55, '$V_2^-$', color=GR, ha='center', va='center', fontsize=9)
ax.text(-2.35, 0.0, '$S_{11}$', color=ACC, ha='center', va='center', fontsize=9)
ax.text(2.35, 0.0, '$S_{22}$', color=ACC, ha='center', va='center', fontsize=9)
ax.text(0, 1.45, T('$S_{21}$: 1 → 2 iletim (ileri)    $S_{12}$: 2 → 1 iletim (geri)', '$S_{21}$: 1 → 2 transmission (forward)    $S_{12}$: 2 → 1 transmission (reverse)'), ha='center', fontsize=8, color=ACC)
ax.text(0, -1.55, T('$S_{11}$, $S_{22}$: yansıma (diğer kapı $Z_0$ ile sonlandırılmış)', '$S_{11}$, $S_{22}$: reflection (other port terminated in $Z_0$)'), ha='center', fontsize=8, color='#333333')
fig.tight_layout()
save_mpl(fig, str(OUT / f"m6-04-akis{SUF}.svg"))

# ---- 2) 3 dB T zayıflatıcı, iki kapısı 50 Ω ile sonlandırılmış
d = schemdraw.Drawing(show=False); d.config(fontsize=10, unit=2)
d += elm.SourceV().up().label('$2V_1^+$', loc='left')
d += elm.ResistorIEC().right().label('$Z_0$ = 50 Ω')
d += elm.Dot(open=True).label(T('kapı 1', 'port 1'), 'bottom', ofst=(0, -0.1))
d += elm.ResistorIEC().right().label(T('8,56 Ω', '8.56 Ω'))
d += (m := elm.Dot())
d += elm.ResistorIEC().right().label(T('8,56 Ω', '8.56 Ω'))
d += (p2 := elm.Dot(open=True).label(T('kapı 2', 'port 2'), 'bottom', ofst=(0, -0.1)))
d += elm.Line().right(1)
d += elm.ResistorIEC().down().label('$Z_0$ = 50 Ω', loc='bottom')
gnd = d.here
d += elm.ResistorIEC().down().at(m.center).label(T('141,8 Ω', '141.8 Ω'), loc='bottom')
d += elm.Line().at(gnd).to((0, gnd[1]))
save_sd(d, str(OUT / f"m6-04-zayif{SUF}.svg"))
