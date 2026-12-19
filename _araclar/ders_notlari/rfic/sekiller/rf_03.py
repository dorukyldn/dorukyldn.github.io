"""RF-03 şekilleri: güç aktarımı eğrisi, MOS girişi modeli, aktif devrede güç dengesi, paralel/seri RLC ve |Z| eğrisi."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
import schemdraw, schemdraw.elements as elm, schemdraw.dsp as dsp
schemdraw.use('matplotlib')
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/rfic/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""

# 1) Yük gücü ve verim, R_L/R_S'ye göre
x = np.logspace(-2, 2, 500)
P = 4 * x / (1 + x) ** 2          # P_L / P_max
eta = x / (1 + x)                 # yükte harcanan / toplam
fig, ax = plt.subplots(figsize=(6.4, 3.4))
ax.semilogx(x, P, color=COB, lw=2, label=T('$P_L/P_{L,max}$', '$P_L/P_{L,max}$'))
ax.semilogx(x, eta, color=ACC, lw=2, ls='--', label=T('verim $P_L/(P_L+P_{R_S})$', 'efficiency $P_L/(P_L+P_{R_S})$'))
ax.axvline(1, color='#888', lw=0.8, ls=':'); ax.plot([1], [1], 'o', color=COB); ax.plot([1], [0.5], 'o', color=ACC)
ax.annotate(T('$R_L=R_S$: en çok güç,\nverim %50', '$R_L=R_S$: maximum power,\n50% efficiency'), (1, 0.5), (0.011, 0.55), fontsize=9.5, arrowprops=dict(arrowstyle='->', lw=0.8))
ax.set_xlabel('$R_L/R_S$'); ax.set_ylim(0, 1.08); ax.grid(alpha=0.3, which='both'); ax.legend(fontsize=9, loc='upper right')
save_mpl(fig, str(OUT / f"rf-03-guc-aktarimi{SUF}.svg"))

# 2) MOS girişi: ideal (yalnız kapasitif) ve gerçek (R_g seri)
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=1.8)
d += elm.Dot(open=True).label(T('kapı', 'gate'), 'left')
d += elm.Line().right(0.8)
d += elm.Capacitor().down().label('$C_{in}$', loc='bottom')
d += elm.Ground()
d += elm.Label().at((0.4, -3.4)).label(T('(a) ideal: yalnız kapasite\ngüç harcanmaz', '(a) ideal: capacitance only\nno power burnt'), fontsize=10)
x0 = 5
d += elm.Dot(open=True).at((x0, 0)).label(T('kapı', 'gate'), 'left')
d += elm.Resistor().right().label('$R_g$').color(ACC)
d += elm.Capacitor().down().label('$C_{gs}$', loc='bottom')
d += elm.Ground()
d += elm.Label().at((x0 + 0.9, -3.4)).label(T('(b) gerçek: seri kapı direnci\ngüç $R_g$\'de harcanır', '(b) real: series gate resistance\npower is burnt in $R_g$'), fontsize=10)
save_sd(d, str(OUT / f"rf-03-mos-giris{SUF}.svg"))

# 3) Aktif devrede güç dengesi
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=1.5)
box = dsp.Box(w=3.2, h=2).label(T('Aktif devre\n(MOSFET, BJT)', 'Active circuit\n(MOSFET, BJT)')).at((0, 0)).anchor('W'); d += box
d += dsp.Arrow().right(1.6).at((-1.6, 0)).label('$P_{sig}$', 'top').color(COB)
d += dsp.Arrow().right(1.8).at(box.E).label('$P_{load}$', 'top').color(COB)
d += dsp.Arrow().down(1.3).at((box.N[0], box.N[1] + 1.3)).label(T('$P_{DC}$ (besleme)', '$P_{DC}$ (supply)'), 'right').color(ACC)
d += dsp.Arrow().down(1.3).at(box.S).color('#888888')
d += elm.Label().at((box.S[0] + 0.25, box.S[1] - 0.8)).label(T('$P_{ısı}$', '$P_{heat}$'), halign='left', color='#888888')
d += elm.Label().at((box.N[0], box.S[1] - 2.0)).label(T("$P_{sig}+P_{DC}=P_{load}+P_{ısı}$   ⇒   $G_P=P_{load}/P_{sig}$ 1'den büyük olabilir",
                                                          r'$P_{sig}+P_{DC}=P_{load}+P_{heat}$   ⇒   $G_P=P_{load}/P_{sig}$ can exceed 1'), fontsize=10.5)
save_sd(d, str(OUT / f"rf-03-guc-dengesi{SUF}.svg"))

# 4) Paralel ve seri RLC
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
d += (src := elm.SourceI().up().label('$I$'))
d += elm.Line().right(1.5)
d += elm.Dot()
d += (r := elm.Resistor().down().label('$R$', loc='bottom'))
d += elm.Line().right(1.5).at(r.start); d += elm.Dot()
d += elm.Inductor2().down().label('$L$', loc='bottom').color(COB)
d += elm.Line().right(1.5).at((r.start[0] + 1.5, r.start[1]))
d += elm.Capacitor().down().label('$C$', loc='bottom').color(ACC)
d += elm.Line().left().tox(src.start)
d += elm.Line().right(0.8).at((r.start[0] + 3, r.start[1])); d += elm.Dot(open=True).label('$V_{out}$', 'right')
d += elm.Label().at((r.start[0] + 1.2, -0.8)).label(T('(a) paralel RLC', '(a) parallel RLC'), fontsize=10.5)
x0 = 9
d += (vs := elm.SourceSin().up().at((x0, 0)).label('$V$'))
d += elm.Inductor2().right().label('$L$').color(COB)
d += elm.Capacitor().right().label('$C$').color(ACC)
d += elm.Dot()
d += elm.Resistor().down().label('$R$', loc='bottom')
d += elm.Line().left().tox(vs.start)
d += elm.Line().right(0.8).at((x0 + 4, 2)); d += elm.Dot(open=True).label('$V_{out}$', 'right')
d += elm.Label().at((x0 + 2, -0.8)).label(T('(b) seri RLC', '(b) series RLC'), fontsize=10.5)
save_sd(d, str(OUT / f"rf-03-rlc{SUF}.svg"))

# 5) Paralel RLC |Z|/R, farklı Q
w = np.logspace(-1, 1, 1000)
fig, ax = plt.subplots(figsize=(6.4, 3.4))
for Q, c in [(1, '#888888'), (5, ACC), (25, COB)]:
    # Z/R = 1 / (1 + jQ(w - 1/w)),  w = ω/ω0
    Z = 1 / np.abs(1 + 1j * Q * (w - 1 / w))
    ax.semilogx(w, Z, color=c, lw=2, label=f'Q = {Q}')
ax.set_xlabel(r'$\omega/\omega_0$'); ax.set_ylabel(r'$|Z|/R$'); ax.set_ylim(0, 1.05); ax.grid(alpha=0.3, which='both'); ax.legend(fontsize=9)
save_mpl(fig, str(OUT / f"rf-03-z-egrisi{SUF}.svg"))
