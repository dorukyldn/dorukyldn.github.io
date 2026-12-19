"""M6-05 şekilleri: ABCD kaskadı; λ/4 hatlı gerilim bölücü ve S21 karşılaştırması."""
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
from matplotlib.ticker import FuncFormatter
def dec(v, p=None):
    s = f'{v:g}'; return s.replace('.', ',') if LANG == 'tr' else s
FMT = FuncFormatter(dec)

# ---- 1) Kaskad: üç ABCD kutusu
fig, ax = plt.subplots(figsize=(6.4, 2.2)); ax.set_xlim(-0.4, 10.4); ax.set_ylim(-1.3, 1.35); ax.axis('off'); ax.set_aspect('equal')
xs = [1.2, 4.2, 7.2]
for k, x in enumerate(xs):
    ax.add_patch(plt.Rectangle((x, -0.7), 1.6, 1.4, fc='#e8eeff', ec=COB, lw=1.3))
    ax.text(x + 0.8, 0, f'$\\begin{{bmatrix}}A_{k+1}&B_{k+1}\\\\C_{k+1}&D_{k+1}\\end{{bmatrix}}$' if False else f'$[M_{k+1}]$', ha='center', va='center', fontsize=10)
for xa, xb in [(0.0, 1.2), (2.8, 4.2), (5.8, 7.2), (8.8, 10.0)]:
    ax.plot([xa, xb], [0.45, 0.45], color='#555555', lw=1.1); ax.plot([xa, xb], [-0.45, -0.45], color='#555555', lw=1.1)
    ax.annotate('', xy=(xb - 0.15, 0.75), xytext=(xa + 0.2, 0.75), arrowprops=dict(arrowstyle='-|>', color=ACC, lw=1.0, mutation_scale=8))
ax.text(0.6, 1.05, '$V_1, I_1$', ha='center', fontsize=8.5); ax.text(3.5, 1.05, '$V_2, I_2$', ha='center', fontsize=8.5)
ax.text(6.5, 1.05, '$V_3, I_3$', ha='center', fontsize=8.5); ax.text(9.4, 1.05, '$V_4, I_4$', ha='center', fontsize=8.5)
ax.text(5.0, -1.15, T('toplam: $[M] = [M_1][M_2][M_3]$ (sıra önemli); akım her kapıda sağa doğru tanımlı',
                      'total: $[M] = [M_1][M_2][M_3]$ (order matters); current defined to the right at every port'), ha='center', fontsize=7.8, color='#333333')
fig.tight_layout()
save_mpl(fig, str(OUT / f"m6-05-kaskad{SUF}.svg"))

# ---- 2) Gerilim bölücü: R1 seri, λ/4 hat, R2 şönt
d = schemdraw.Drawing(show=False); d.config(fontsize=10, unit=2)
d += elm.Dot(open=True).label(T('kapı 1', 'port 1'), 'left')
d += elm.ResistorIEC().right().label('$R_1$ = 1 kΩ')
d += elm.Coax(length=4).label(T('λ/4, $Z_0$ = 50 Ω', 'λ/4, $Z_0$ = 50 Ω'))
d += (n := elm.Line().right(1.5))
d += elm.Dot(open=True).label(T('kapı 2', 'port 2'), 'right')
d += elm.ResistorIEC().down().at(n.center).label('$R_2$ = 1 kΩ', loc='bottom')
g = d.here
d += elm.Line().at(g).to((0, g[1])); d += elm.Dot(open=True)
d += elm.Line().at(g).right(0.75); d += elm.Dot(open=True)
save_sd(d, str(OUT / f"m6-05-bolucu{SUF}.svg"))

# ---- 3) |S21| frekansa göre: λ/4 hatlı vs toplu bölücü (50 Ω sistem)
Z0 = 50.0; R1 = R2 = 1000.0
def ser(z): return np.array([[1, z], [0, 1]], complex)
def sh(y): return np.array([[1, 0], [y, 1]], complex)
def line(bl): return np.array([[np.cos(bl), 1j*Z0*np.sin(bl)], [1j*np.sin(bl)/Z0, np.cos(bl)]])
def s21(M):
    A, B, C, D = M.ravel(); return 2/(A + B/Z0 + C*Z0 + D)
f = np.linspace(0, 3, 601)
hat = np.array([abs(s21(ser(R1) @ line(np.pi/2*x) @ sh(1/R2))) for x in f])
top = abs(s21(ser(R1) @ sh(1/R2)))
fig, ax = plt.subplots(figsize=(6.0, 3.0))
ax.plot(f, 20*np.log10(hat), color=COB, lw=1.6, label=T('λ/4 hatlı bölücü (ℓ = λ/4, $f_0$\'da)', 'divider with λ/4 line (ℓ = λ/4 at $f_0$)'))
ax.axhline(20*np.log10(top), color=ACC, lw=1.4, ls='--', label=T('toplu bölücü, 50 Ω sistemde', 'lumped divider in a 50 Ω system'))
ax.set_xlim(0, 3); ax.set_ylim(-21.6, -20.6)
ax.set_xlabel('$f / f_0$'); ax.set_ylabel('$|S_{21}|$ (dB)')
ax.xaxis.set_major_formatter(FMT); ax.yaxis.set_major_formatter(FMT); ax.grid(alpha=0.25); ax.legend(fontsize=8, loc='lower right')
ax.text(1.0, -20.72, T('−20,85 dB ($|S_{21}|$ = 0,0907)', '−20.85 dB ($|S_{21}|$ = 0.0907)'), ha='center', fontsize=7.5, color=COB)
fig.tight_layout()
save_mpl(fig, str(OUT / f"m6-05-s21{SUF}.svg"))
