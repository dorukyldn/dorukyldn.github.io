"""M6-02 şekilleri: N kapılı ağ ve uç düzlemleri; T ve Π eşdeğer devreleri."""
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
schemdraw.use('matplotlib')

# ---- 1) N kapılı ağ kutusu
fig, ax = plt.subplots(figsize=(5.6, 3.0)); ax.set_xlim(-4.4, 4.4); ax.set_ylim(-2.4, 2.2); ax.axis('off'); ax.set_aspect('equal')
ax.add_patch(plt.Rectangle((-1.1, -1.5), 2.2, 3.0, fc='#e8eeff', ec=COB, lw=1.4))
ax.text(0, 0, T('N kapılı\nağ', 'N-port\nnetwork'), ha='center', va='center', fontsize=9)
def port(y0, side, n):
    s_ = -1 if side == 'L' else 1; x0 = 1.1*s_; x1 = 3.4*s_
    for dy in (0.12, -0.12): ax.plot([x0, x1], [y0 + dy, y0 + dy], color='#555555', lw=1.2)
    tx = 2.0*s_; ax.plot([tx, tx], [y0 - 0.3, y0 + 0.3], color=ACC, lw=1.6, ls='--')
    ax.text(tx, y0 - 0.55, f'$t_{{{n}}}$', color=ACC, fontsize=8, ha='center')
    ax.annotate('', xy=(2.6*s_, y0 + 0.38), xytext=(3.3*s_, y0 + 0.38), arrowprops=dict(arrowstyle='-|>', color=COB, lw=1.0, mutation_scale=9))
    ax.annotate('', xy=(3.3*s_, y0 - 0.38), xytext=(2.6*s_, y0 - 0.38), arrowprops=dict(arrowstyle='-|>', color=GR, lw=1.0, mutation_scale=9))
    ax.text(3.75*s_, y0 + 0.38, f'$V_{n}^+$', fontsize=8, color=COB, ha='center', va='center')
    ax.text(3.75*s_, y0 - 0.38, f'$V_{n}^-$', fontsize=8, color=GR, ha='center', va='center')
port(0.8, 'L', '1'); port(-0.8, 'L', '2'); port(0.8, 'R', '3'); port(-0.8, 'R', 'N')
ax.text(2.0, -0.05, '⋮', fontsize=12, ha='center', va='center', color='#555555')
ax.text(0, -2.1, T('kesikli: uç düzlemleri (faz referansı); mavi gelen, gri yansıyan dalga', 'dashed: terminal planes (phase reference); blue incident, grey reflected wave'), ha='center', fontsize=7.3, color='#333333')
fig.tight_layout()
save_mpl(fig, str(OUT / f"m6-02-nkapi{SUF}.svg"))

# ---- 2) T ve Π eşdeğerleri
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=2)
d += elm.Dot(open=True).label('1', 'left')
d += elm.ResistorIEC().right().label('$Z_A$')
d += (t := elm.Dot())
d += elm.ResistorIEC().right().label('$Z_B$')
d += elm.Dot(open=True).label('2', 'right')
d += elm.ResistorIEC().down().at(t.center).label('$Z_C$', loc='bottom')
bot = d.here
d += elm.Line().left(2).at(bot); d += elm.Dot(open=True)
d += elm.Line().right(2).at(bot); d += elm.Dot(open=True)
d += elm.Label().at((2, -3.3)).label('T')
x0 = 7.5
d += elm.Dot(open=True).at((x0, 0)).label('1', 'left')
d += elm.Line().right(1)
a = d.here
d += elm.ResistorIEC().right(2.5).label('$Y_C$')
b = d.here
d += elm.Line().right(1)
d += elm.Dot(open=True).label('2', 'right')
d += elm.ResistorIEC().down().at(a).label('$Y_A$', loc='bottom')
d += elm.ResistorIEC().down().at(b).label('$Y_B$', loc='top')
d += elm.Line().left(1).at((a[0], a[1] - 2)); d += elm.Dot(open=True)
d += elm.Line().right(3.5).at((a[0], a[1] - 2)); d += elm.Dot(open=True)
d += elm.Label().at((x0 + 2.25, -3.3)).label('Π')
save_sd(d, str(OUT / f"m6-02-tpi{SUF}.svg"))
