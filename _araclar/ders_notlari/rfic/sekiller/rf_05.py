"""RF-05 şekilleri: ideal transformatör, dört L ağı, PA örneği frekans cevabı, π ve T ağları."""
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

# 1) Kaynak + kayıpsız ağ + yük; ideal transformatör
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=1.6)
t = d.add(elm.Transformer(t1=4, t2=4).at((4, 0)).anchor('p1').label('1 : N', loc='top'))
py1, py2 = t.p1[1], t.p2[1]
d.add(elm.Line().at(t.p1).left(1.0)); d.add(elm.Dot(open=True))
d.add(elm.Label().at((3.0, py1 + 0.55)).label(r'$Z_{in}$', color=ACC))
d.add(elm.Resistor().left(2.2).label('$R_S$'))
d.add(elm.SourceSin().down(py1 - py2).label('$v_s$', loc='bottom'))
d.add(elm.Line().right().tox(t.p2[0]))
d.add(elm.Line().at(t.s1).right(1.0))
d.add(elm.Resistor().down(t.s1[1] - t.s2[1]).label('$R_L$', loc='bottom'))
d.add(elm.Line().left().tox(t.s2[0]))
d.add(elm.Label().at((t.s1[0] + 2.6, py1 - 0.3)).label(r'$Z_{in}=R_L/N^2$', halign='left', color=COB))
d.add(elm.Label().at((t.s1[0] + 2.6, py1 - 1.3)).label(r'$N=\sqrt{R_L/R_S}$', halign='left', color=COB))
save_sd(d, str(OUT / f"rf-05-trafo{SUF}.svg"))

# 2) Dört L ağı (kaynak solda, yük sağda)
def lnet(d, x0, y0, shunt_side, shunt, series, ls, lp, title, cond):
    # shunt_side: 'load' -> şönt eleman yük tarafında; 'src' -> kaynak tarafında
    h = 2.2
    d.add(elm.Dot(open=True).at((x0, y0)))
    d.add(elm.Label().at((x0 - 0.2, y0 + 0.45)).label(T('kaynak', 'source'), fontsize=10))
    if shunt_side == 'src':
        d.add(elm.Line().right(0.8).at((x0, y0))); d.add(elm.Dot())
        d.add(shunt().down(h).label(lp, loc='bottom'))
        d.add(series().right(2.2).at((x0 + 0.8, y0)).label(ls))
    else:
        d.add(series().right(2.2).at((x0, y0)).label(ls))
        d.add(elm.Line().right(0.8)); d.add(elm.Dot())
        d.add(shunt().down(h).at((x0 + 3.0, y0)).label(lp, loc='bottom'))
    d.add(elm.Line().right(1.4).at((x0 + 3.0, y0)))
    d.add(elm.Resistor().down(h).label('$R_L$', loc='bottom'))
    d.add(elm.Line().left(4.4)); d.add(elm.Dot(open=True))
    d.add(elm.Label().at((x0 + 2.2, y0 + 1.25)).label(title, fontsize=11))
    d.add(elm.Label().at((x0 + 2.2, y0 - h - 0.75)).label(cond, fontsize=11, color=ACC))
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=1.6)
lnet(d, 0, 0, 'load', elm.Inductor2, elm.Capacitor, '$C$', '$L$', '(a)', '$R_L>R_S$')
lnet(d, 7.4, 0, 'src', elm.Capacitor, elm.Inductor2, '$L$', '$C$', '(b)', '$R_L<R_S$')
lnet(d, 0, -5.6, 'load', elm.Capacitor, elm.Inductor2, '$L$', '$C$', '(c)', '$R_L>R_S$')
lnet(d, 7.4, -5.6, 'src', elm.Inductor2, elm.Capacitor, '$C$', '$L$', '(d)', '$R_L<R_S$')
save_sd(d, str(OUT / f"rf-05-dortL{SUF}.svg"))

# 3) Dönüşüm adımı: şönt L || RL  ->  seri RL/(1+Q^2) + L', C rezonansla siler
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=1.6)
h = 2.2
d.add(elm.Dot(open=True).at((0, 0))); d.add(elm.Capacitor().right(2.2).label('$C$'))
d.add(elm.Dot()); d.add(elm.Inductor2().down(h).label('$L$', loc='bottom'))
d.add(elm.Line().right(1.4).at((2.2, 0))); d.add(elm.Resistor().down(h).label('$R_L$', loc='bottom'))
d.add(elm.Line().left(3.6)); d.add(elm.Dot(open=True))
d.add(elm.Label().at((4.9, -1.1)).label('⇔', fontsize=20))
d.add(elm.Dot(open=True).at((6.2, 0))); d.add(elm.Capacitor().right(2.0).label('$C$'))
d.add(elm.Inductor2().right(2.0).label("$L'$")); d.add(elm.Resistor().down(h).label(r'$R_L/(1+Q^2)$', loc='bottom'))
d.add(elm.Line().left(4.0)); d.add(elm.Dot(open=True))
d.add(elm.Label().at((6.2, -3.35)).label(T(r"$\omega_0^2 L'C=1$ ise $Z_{in}=R_L/(1+Q^2)$", r"if $\omega_0^2 L'C=1$, $Z_{in}=R_L/(1+Q^2)$"), halign='left', color=COB, fontsize=11))
d.add(elm.Label().at((6.2, -4.1)).label(r"$Q=R_L/(\omega_0 L)$,  $L'=L\,Q^2/(1+Q^2)$", halign='left', color=COB, fontsize=11))
save_sd(d, str(OUT / f"rf-05-adim{SUF}.svg"))

# 4) PA örneği: 0.25 ohm -> 50 ohm, tek L ağı vs iki kademe
RS, RL, f0 = 0.25, 50.0, 1.7e9; w0 = 2 * np.pi * f0
def Lsec(Rhi, Rlo):
    Q = np.sqrt(Rhi / Rlo - 1); L = Rhi / (w0 * Q); C = 1 / (w0**2 * L * Q * Q / (1 + Q * Q)); return L, C
def zstage(z, L, C, w): return 1 / (1 / z + 1 / (1j * w * L)) + 1 / (1j * w * C)
f = np.linspace(1.3e9, 2.1e9, 1200); w = 2 * np.pi * f
L, C = Lsec(RL, RS); z1 = zstage(RL, L, C, w)
Rm = np.sqrt(RS * RL); L1, C1 = Lsec(RL, Rm); L2, C2 = Lsec(Rm, RS)
z2 = zstage(zstage(RL, L1, C1, w), L2, C2, w)
def pt(z): g = (z - RS) / (z + RS); return 1 - np.abs(g)**2
fig, ax = plt.subplots(figsize=(6.6, 3.5))
ax.axvspan(1.6, 1.8, color=ACC, alpha=0.12, lw=0)
ax.plot(f / 1e9, pt(z1), color=COB, lw=2, label=T('tek L ağı (Q ≈ 14)', 'single L (Q ≈ 14)'))
ax.plot(f / 1e9, pt(z2), color=ACC, lw=2, ls='--', label=T('iki kademe L (Q ≈ 3,6 + 3,6)', 'two-step L (Q ≈ 3.6 + 3.6)'))
ax.text(1.7, 0.05, T('GSM bandı\n1,6–1,8 GHz', 'GSM band\n1.6–1.8 GHz'), ha='center', fontsize=9, color=ACC)
ax.set_xlabel(T('frekans (GHz)', 'frequency (GHz)')); ax.set_ylabel(T('aktarılan güç / mümkün olan', 'delivered / available power'))
ax.set_ylim(0, 1.05); ax.grid(alpha=0.3); ax.legend(fontsize=9, loc='upper right')
save_mpl(fig, str(OUT / f"rf-05-pa{SUF}.svg"))

# 5) π ve T ağları
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=1.6)
h = 2.2
d.add(elm.Dot(open=True).at((0, 0))); d.add(elm.Line().right(0.8)); d.add(elm.Dot())
d.add(elm.Capacitor().down(h).label('$C_1$', loc='bottom'))
d.add(elm.Inductor2().right(2.4).at((0.8, 0)).label('$L$')); d.add(elm.Dot())
d.add(elm.Capacitor().down(h).label('$C_2$', loc='bottom'))
d.add(elm.Line().right(0.8).at((3.2, 0))); d.add(elm.Dot(open=True))
d.add(elm.Line().at((0, -h)).right(4.0))
d.add(elm.Label().at((2.0, 1.2)).label(T('π ağı', 'π network')))
x = 7
d.add(elm.Dot(open=True).at((x, 0))); d.add(elm.Capacitor().right(1.8).label('$C_1$')); d.add(elm.Dot())
d.add(elm.Inductor2().down(h).label('$L$', loc='bottom'))
d.add(elm.Capacitor().right(1.8).at((x + 1.8, 0)).label('$C_2$')); d.add(elm.Dot(open=True))
d.add(elm.Line().at((x, -h)).right(3.6))
d.add(elm.Label().at((x + 1.8, 1.2)).label(T('T ağı', 'T network')))
save_sd(d, str(OUT / f"rf-05-pit{SUF}.svg"))
