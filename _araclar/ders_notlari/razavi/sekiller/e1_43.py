"""E1-43 şekilleri: gerilim regülatörü, birim kazançlı tampon ve op-amp modeli, genel eviren yapı, integral alıcı ve basamak yanıtı, sonlu A0 ile integral alıcı, türev alıcı ve frekans yanıtları, gerilim toplayıcı (mikser)."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
import schemdraw, schemdraw.elements as elm
schemdraw.use('matplotlib')
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/razavi/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
DEC = (lambda s: s.replace('.', ',')) if LANG == 'tr' else (lambda s: s)
GRN = '#1f9e5a'; GRY = '#9a9a9a'
def clean(ax):
    for s in ('top', 'right'): ax.spines[s].set_visible(False)
L = lambda d, xy, t, **k: d.add(elm.Label().at(xy).label(t, **k))
from schemdraw import dsp
k1 = 100e-6 * 10; vth = .5
Fet = lambda d, xy, a='gate': d.add(elm.AnalogNFet().theta(0).at(xy).anchor(a).reverse())
def vdd(d, xy, t='$V_{DD}$'):
    d.add(elm.Line().at((xy[0] - .5, xy[1])).right(1.0).linewidth(3)); L(d, (xy[0] + .6, xy[1] + .05), t, halign='left')
def inp(d, M, sin=True, lbl='$V_0$'):
    d.add(elm.Line().at(M.gate).left(.9))
    if sin: d.add(elm.SourceSin().down(1.2).label('$v_{in}$', loc='top', color=ACC).color(ACC))
    d.add(elm.Battery().down(1.0).reverse().label(lbl, loc='top')); d.add(elm.Ground())
def outp(d, xy, t='$V_{out}$', l=1.0):
    d.add(elm.Line().at(xy).right(l)); d.add(elm.Dot(open=True)); L(d, (xy[0] + l + .2, xy[1]), t, halign='left')

# 1) Dejenere CS ve küçük sinyal modeli
def rail(d, x1, x2, y, t='$V_{DD}$'):
    d.add(elm.Line().at((x1, y)).tox(x2).linewidth(3)); L(d, (x2 + .15, y + .05), t, halign='left')
import matplotlib.pyplot as plt
OA = lambda d, xy, a='in1', flip=False: d.add((elm.Opamp(leads=True).right().flip() if flip else elm.Opamp(leads=True).right()).anchor(a).at(xy))
def invcfg(d, ox, z1, z2, l1, l2, inlab='$V_{in}$', c1=None, c2=None):
    o = OA(d, (ox + 2.6, .625)); X = (o.in1[0] - .5, o.in1[1]); d.add(elm.Line().at(o.in1).tox(X[0])); d.add(elm.Dot())
    e1 = z1.at(X).left(2.0).label(l1, loc='bottom'); d.add(e1.color(c1) if c1 else e1); d.add(elm.Dot(open=True)); L(d, (X[0] - 2.2, X[1]), inlab, halign='right', color=ACC)
    d.add(elm.Line().at(o.in2).left(.4)); d.add(elm.Ground())
    d.add(elm.Line().at(X).up(1.2)); e2 = z2.right().tox(o.out[0] + .5).label(l2, loc='top'); d.add(e2.color(c2) if c2 else e2); d.add(elm.Line().toy(o.out[1])); d.add(elm.Dot())
    d.add(elm.Line().at(o.out).right(1.0)); d.add(elm.Dot(open=True)); L(d, (o.out[0] + 1.2, o.out[1]), '$V_{out}$', halign='left')
    return o, X

# 1) Gerilim regülatörü
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
M = Fet(d, (5.0, 0)); top = M.drain[1] + .6
d.add(elm.Line().at(M.drain).toy(top)); d.add(elm.Line().tox(M.drain[0] + 2.0)); d.add(elm.Dot(open=True)); L(d, (M.drain[0] + 2.2, top), T('$V_{in}$ (dalgalı DC)', '$V_{in}$ (fluctuating DC)'), halign='left', color=ACC)
S0 = (M.source[0], M.source[1] - .5); d.add(elm.Line().at(M.source).toy(S0[1])); d.add(elm.Dot())
d.add(elm.Line().at(S0).right(1.4)); d.add(elm.Dot(open=True)); L(d, (S0[0] + 1.6, S0[1]), '$V_{out}$', halign='left')
d.add(elm.Resistor().at(S0).down(1.6).label('$R_1$', loc='bottom')); d.add(elm.Dot()); F = (S0[0], S0[1] - 1.6)
d.add(elm.Resistor().down(1.6).label('$R_2$', loc='bottom')); d.add(elm.Ground())
o = OA(d, (M.gate[0] - .7, M.gate[1]), a='out', flip=True)
d.add(elm.Line().at(o.out).tox(M.gate[0]))
d.add(elm.Line().at(F).tox(o.in1[0] - .4)); d.add(elm.Line().toy(o.in1[1])); d.add(elm.Line().tox(o.in1[0]))
d.add(elm.Line().at(o.in2).left(1.2)); d.add(elm.Battery().down(1.4).label('$V_{ref}$', loc='bottom', color=COB).color(COB)); d.add(elm.Ground())
L(d, (M.gate[0] + .9, M.gate[1] - .1), T('triyotta MOSFET:\ndeğişken direnç', 'MOSFET in triode:\nvariable resistor'), fontsize=10, color=GRY, halign='left')
L(d, (3.0, F[1] - 2.4), '$V_{out} \\approx V_{ref}\\,(1 + R_1/R_2)$', fontsize=13)
save_sd(d, str(OUT / f"e1-43-regulator{SUF}.svg"))

# 2) Birim kazançlı tampon ve op-amp modeli
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
o = OA(d, (0, .625), a='in2', flip=True)  # + üstte
d.add(elm.Line().at(o.in2).left(.8)); d.add(elm.Dot(open=True)); L(d, (o.in2[0] - 1.0, o.in2[1]), '$V_{in}$', halign='right', color=ACC)
d.add(elm.Line().at(o.in1).left(.4)); d.add(elm.Line().down(1.0)); d.add(elm.Line().tox(o.out[0] + .5)); d.add(elm.Line().toy(o.out[1])); d.add(elm.Dot())
d.add(elm.Line().at(o.out).right(1.0)); d.add(elm.Dot(open=True)); L(d, (o.out[0] + 1.2, o.out[1]), '$V_{out}$', halign='left')
L(d, (1.7, -2.6), '$R_{in} = \\infty$,  $V_{out} \\approx V_{in}$', fontsize=12)
# model
x0 = 8.0; yt = 1.0; yb = -1.6
d.add(elm.SourceControlledV().at((x0, yb)).up().toy(yt).label('$A_0(V_{in1} - V_{in2})$', loc='bottom', color=COB).color(COB))
d.add(elm.Resistor().right(2.0).label('$R_{out}$', loc='top')); d.add(elm.Dot(open=True)); L(d, (x0 + 2.2, yt), T('çıkış', 'out'), halign='left')
d.add(elm.Ground().at((x0, yb)))
L(d, (x0 + 1.0, yb - 1.4), T('op-amp modeli (741: $A_0$ ≈ $10^5$, $R_{out}$ ≈ 75 Ω)', 'op-amp model (741: $A_0$ ≈ $10^5$, $R_{out}$ ≈ 75 Ω)'), fontsize=10, color=GRY)
L(d, (x0 + 1.0, yb - 2.3), T('tamponda $V_{in2} = V_X$ ⇒ $R_{Th} = R_{out}/(1 + A_0)$', 'in the buffer $V_{in2} = V_X$ ⇒ $R_{Th} = R_{out}/(1 + A_0)$'), fontsize=12)
save_sd(d, str(OUT / f"e1-43-tampon{SUF}.svg"))

# 3) Genel eviren yapı
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
invcfg(d, 0, elm.ResistorIEC(), elm.ResistorIEC(), '$Z_1$', '$Z_2$')
L(d, (2.4, -2.4), '$V_{out}/V_{in} \\approx -Z_2/Z_1$', fontsize=13)
save_sd(d, str(OUT / f"e1-43-genel{SUF}.svg"))

# 4) İntegral alıcı + türev alıcı şemaları
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
invcfg(d, 0, elm.Resistor(), elm.Capacitor(), '$R_1$', '$C_1$', c2=COB)
L(d, (2.4, -2.4), T('integral alıcı:  $-1/(R_1 C_1 s)$', 'integrator:  $-1/(R_1 C_1 s)$'), fontsize=13, color=COB)
invcfg(d, 9.2, elm.Capacitor(), elm.Resistor(), '$C_1$', '$R_1$', c1=ACC)
L(d, (11.6, -2.4), T('türev alıcı:  $-R_1 C_1 s$', 'differentiator:  $-R_1 C_1 s$'), fontsize=13, color=ACC)
save_sd(d, str(OUT / f"e1-43-int-turev{SUF}.svg"))

# 5) Basamak yanıtı: op-amp integral alıcı ve pasif RC
RC = 10e-6; V0 = 1.0; t = np.linspace(-5e-6, 40e-6, 500); u = (t >= 0).astype(float)
fig, axs = plt.subplots(1, 3, figsize=(9.0, 2.8))
axs[0].plot(t * 1e6, V0 * u, color=ACC, lw=2); axs[0].set_title('$V_{in}$', fontsize=10)
axs[1].plot(t * 1e6, V0 / 10e3 * u * 1e3, color=COB, lw=2, label=T('op-amp ile', 'with op-amp'))
axs[1].plot(t * 1e6, V0 / 10e3 * u * np.exp(-np.clip(t, 0, None) / RC) * 1e3, color=GRY, lw=1.6, ls='--', label=T('pasif RC', 'passive RC'))
axs[1].set_title(T('$R_1$ akımı (mA)', 'current in $R_1$ (mA)'), fontsize=10); axs[1].legend(fontsize=8, frameon=False)
axs[2].plot(t * 1e6, -V0 * np.clip(t, 0, None) / RC, color=COB, lw=2, label=T('op-amp: $-V_0 t/(R_1C_1)$', 'op-amp: $-V_0 t/(R_1C_1)$'))
axs[2].plot(t * 1e6, V0 * u * (1 - np.exp(-np.clip(t, 0, None) / RC)), color=GRY, lw=1.6, ls='--', label=T('pasif RC: $V_0(1 - e^{-t/RC})$', 'passive RC: $V_0(1 - e^{-t/RC})$'))
axs[2].set_title('$V_{out}$ (V)', fontsize=10); axs[2].legend(fontsize=7.5, frameon=False, loc='lower left')
for a in axs: a.set_xlabel('t (µs)'); a.grid(alpha=.25); clean(a)
fig.suptitle(DEC(T('$R_1$ = 10 kΩ, $C_1$ = 1 nF, $V_0$ = 1 V', '$R_1$ = 10 kΩ, $C_1$ = 1 nF, $V_0$ = 1 V')), fontsize=9)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-43-basamak{SUF}.svg"))

# 6) Frekans yanıtları: ideal ve sonlu A0 integral alıcı, türev alıcı
w = np.logspace(0, 7, 400); s = 1j * w
fig, ax = plt.subplots(figsize=(6.4, 3.4))
ax.loglog(w, 1 / (w * RC), color=COB, lw=2, label=T('integral alıcı (ideal)', 'integrator (ideal)'))
for A0, ls in ((100, '--'), (1000, ':')):
    H = 1 / (1 / A0 + (1 + 1 / A0) * RC * s); ax.loglog(w, abs(H), color=COB, lw=1.4, ls=ls, label=T(f'integral alıcı, $A_0$ = {A0}', f'integrator, $A_0$ = {A0}'))
ax.loglog(w, w * RC, color=ACC, lw=2, label=T('türev alıcı (ideal)', 'differentiator (ideal)'))
ax.axvline(1 / RC, color=GRY, lw=.8, ls=':'); ax.text(1 / RC * 1.15, 3e-2, '$1/(R_1C_1)$', color=GRY, fontsize=9)
ax.set_xlabel('ω (rad/s)'); ax.set_ylabel('$|V_{out}/V_{in}|$'); ax.set_ylim(1e-2, 1e5); ax.grid(alpha=.25, which='major'); clean(ax); ax.legend(fontsize=8, frameon=False, loc='upper right')
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-43-frekans{SUF}.svg"))

# 7) Toplayıcı (mikser)
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
o = OA(d, (4.6, .625)); X = (o.in1[0] - 1.1, o.in1[1]); d.add(elm.Line().at(o.in1).tox(X[0])); d.add(elm.Dot())
d.add(elm.Resistor().at(X).left(2.2).label('$R_1$', loc='bottom')); d.add(elm.Dot(open=True)); L(d, (X[0] - 2.4, X[1]), T('$V_{in1}$ (gitar)', '$V_{in1}$ (guitar)'), halign='right', color=ACC)
d.add(elm.Line().at(X).down(2.2)); d.add(elm.Resistor().left(2.2).label('$R_2$', loc='bottom')); d.add(elm.Dot(open=True)); L(d, (X[0] - 2.4, X[1] - 2.2), T('$V_{in2}$ (keman)', '$V_{in2}$ (violin)'), halign='right', color=COB)
d.add(elm.Line().at(o.in2).left(.2)); d.add(elm.Line().down(.4)); d.add(elm.Ground())
d.add(elm.Line().at(X).up(1.2)); d.add(elm.Resistor().right().tox(o.out[0] + .5).label('$R_F$', loc='top')); d.add(elm.Line().toy(o.out[1])); d.add(elm.Dot())
d.add(elm.Line().at(o.out).right(1.0)); d.add(elm.Dot(open=True)); L(d, (o.out[0] + 1.2, o.out[1]), '$V_{out}$', halign='left')
L(d, (4.0, -3.6), '$V_{out} \\approx -R_F\\,(V_{in1}/R_1 + V_{in2}/R_2)$', fontsize=13)
save_sd(d, str(OUT / f"e1-43-toplayici{SUF}.svg"))
