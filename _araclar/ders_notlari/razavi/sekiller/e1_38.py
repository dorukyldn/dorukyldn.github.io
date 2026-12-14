"""E1-38 şekilleri: kaynak dejenerasyonlu CS ve küçük sinyal modeli, kazancın g_m duyarlılığı, diyot yüklü dejenere örnek, beyin sinyali izleme sistemi, dejenere akım kaynağı ve çıkış empedansı, kaskod."""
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
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
M = Fet(d, (2.4, 0)); inp(d, M)
d.add(elm.Resistor().at(M.source).down(1.6).label('$R_S$', loc='bottom', color=ACC).color(ACC)); d.add(elm.Ground())
d.add(elm.Resistor().at(M.drain).up(1.8).label('$R_D$', loc='bottom')); vdd(d, (M.drain[0], M.drain[1] + 1.8)); outp(d, M.drain)
L(d, (5.8, -.6), '⇒', fontsize=20)
x0 = 7.4; yb = -3.2; yg = .4; ys = -1.2; yt = 1.8
d.add(elm.SourceSin().at((x0, yb)).up().toy(yg).label('$v_{in}$', loc='top', color=ACC).color(ACC)); d.add(elm.Line().right(1.2))
d.add(elm.Gap().down().toy(ys).label(['+', '$v_1$', '−'], loc='bottom')); d.add(elm.Line().right(1.6)); d.add(elm.Dot())
d.add(elm.Resistor().at((x0 + 2.8, ys)).down().toy(yb).label('$R_S$', loc='bottom', color=ACC).color(ACC))
d.add(elm.SourceControlledI().at((x0 + 2.8, yt)).down().toy(ys).label('$g_m v_1$', loc='bottom', color=COB).color(COB))
d.add(elm.Line().at((x0 + 2.8, yt)).right(1.8)); d.add(elm.Resistor().down().toy(yb).label('$R_D$', loc='bottom'))
d.add(elm.Line().at((x0, yb)).tox(x0 + 4.6)); d.add(elm.Ground().at((x0 + 1.4, yb)))
d.add(elm.Line().at((x0 + 4.6, yt)).right(.6)); d.add(elm.Dot(open=True)); L(d, (x0 + 5.4, yt), '$v_{out}$', halign='left')
L(d, (6.0, -5.0), '$A_v = -R_D\\,/\\,(1/g_m + R_S)$   ($\\lambda = 0$)', fontsize=13)
save_sd(d, str(OUT / f"e1-38-dejenere{SUF}.svg"))

# 2) Kazancın g_m'ye duyarlılığı
gm = np.linspace(.2e-3, 3e-3, 300); RD = 10e3
fig, axs = plt.subplots(1, 2, figsize=(8.4, 3.0))
ax = axs[0]
for rs, c in ((0, ACC), (1e3, GRN), (5e3, COB)):
    ax.plot(gm * 1e3, RD / (1 / gm + rs), color=c, lw=2, label=DEC(f'$R_S$ = {rs / 1e3:g} kΩ'))
ax.axvspan(.7, 1.3, color=GRY, alpha=.12); ax.text(1.0, 27, '±30 %', ha='center', fontsize=9, color=GRY)
ax.set_xlabel('$g_m$ (mS)'); ax.set_ylabel('$|A_v|$'); ax.set_ylim(0, 30); ax.legend(fontsize=8.5, frameon=False, loc='upper left'); ax.grid(alpha=.25); clean(ax)
ax.set_title(T('$R_D$ = 10 kΩ: $R_S$ büyüdükçe eğri düzleşir', '$R_D$ = 10 kΩ: the curve flattens as $R_S$ grows'), fontsize=9.5)
ax = axs[1]; rs = np.array([0, .5, 1, 2, 5, 10]) * 1e3
ch = [(RD / (1 / 1.3e-3 + r) - RD / (1 / .7e-3 + r)) / (RD / (1 / 1e-3 + r)) * 100 for r in rs]; g0 = [RD / (1 / 1e-3 + r) for r in rs]
ax.bar(np.arange(len(rs)) - .2, ch, width=.4, color=ACC, label=T('kazanç değişimi (%)', 'gain change (%)'))
ax2 = ax.twinx(); ax2.bar(np.arange(len(rs)) + .2, g0, width=.4, color=COB, label=T('nominal $|A_v|$', 'nominal $|A_v|$'))
ax.set_xticks(np.arange(len(rs))); ax.set_xticklabels([DEC(f'{r / 1e3:g}') for r in rs]); ax.set_xlabel('$R_S$ (kΩ)')
ax.set_ylabel(T('$g_m$ ±%30 iken değişim (%)', 'change for $g_m$ ±30 % (%)'), color=ACC); ax2.set_ylabel('$|A_v|$ ($g_m$ = 1 mS)', color=COB)
ax.set_title(T('daha az duyarlılık, daha az kazanç', 'less sensitivity, less gain'), fontsize=9.5); ax.spines['top'].set_visible(False); ax2.spines['top'].set_visible(False)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-38-duyarlilik{SUF}.svg"))

# 3) Diyot yüklü, dejenere örnek
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
M = Fet(d, (2.4, 0)); inp(d, M)
d.add(elm.Resistor().at(M.source).down(1.6).label('$R_S$', loc='bottom', color=ACC).color(ACC)); d.add(elm.Ground())
M2 = Fet(d, (M.drain[0], M.drain[1] + .6), a='source'); d.add(elm.Line().at(M.drain).toy(M2.source[1]))
d.add(elm.Line().at(M2.gate).left(.5)); d.add(elm.Line().toy(M2.drain[1] + .4)); d.add(elm.Line().tox(M2.drain[0])); d.add(elm.Line().at(M2.drain).toy(M2.drain[1] + .4)); d.add(elm.Line().up(.2)); vdd(d, (M2.drain[0], M2.drain[1] + .6))
outp(d, (M.drain[0], M.drain[1] + .3)); L(d, (M.drain[0] + .3, M.drain[1] - .9), '$M_1$', halign='left'); L(d, (M2.drain[0] + .3, M2.drain[1] - .5), '$M_2$', halign='left')
L(d, (2.6, -5.0), '$A_v = -(1/g_{m2})\\,/\\,(1/g_{m1} + R_S)$', fontsize=13)
save_sd(d, str(OUT / f"e1-38-ornek{SUF}.svg"))

# 4) Beyin sinyali izleme sistemi
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=2)
b0 = d.add(dsp.Box(w=2.0, h=1.4).at((0, 0)).anchor('W').label(T('elektrotlar\n(32 kanal)', 'electrodes\n(32 channels)')))
d.add(elm.Line().at(b0.E).right(.5)); a = d.add(dsp.Amp().anchor('input').label('LNA ×32', loc='bottom'))
d.add(elm.Line().at(a.out).right(.5)); b1 = d.add(dsp.Box(w=2.2, h=1.0).anchor('W').label(T('darbe genişlik\nmodülasyonu', 'pulse-width\nmodulation')))
d.add(elm.Line().at(b1.E).right(.5)); b2 = d.add(dsp.Box(w=1.4, h=1.0).anchor('W').label('VCO'))
d.add(elm.Line().at(b2.E).right(.5)); pa = d.add(dsp.Amp().anchor('input').label('PA', loc='bottom'))
d.add(elm.Line().at(pa.out).right(.4)); d.add(elm.Line().up(.4)); d.add(dsp.Antenna())
L(d, (6.0, -1.6), T('hasta üzerindeki çip: çok düşük güç (doku ısınmamalı, pil uzun dayanmalı)', 'chip on the patient: very low power (tissue must not heat up, battery must last)'), fontsize=10, color=ACC)
L(d, (6.0, -2.3), T('→ kablosuz alıcı (FSK) → işleme → doktorun ekranı', '→ wireless receiver (FSK) → processing → the doctor\'s screen'), fontsize=10, color=GRY)
save_sd(d, str(OUT / f"e1-38-beyin{SUF}.svg"))

# 5) Dejenere akım kaynağı: devre, test ve I-V
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
M = Fet(d, (1.6, 0)); inp(d, M, sin=False, lbl='$V_b$'); d.add(elm.Ground().at(M.source)); d.add(elm.Line().at(M.drain).up(.4)); d.add(elm.Dot(open=True))
L(d, (1.8, -3.6), '$R_{eq} = r_o$', fontsize=12)
M = Fet(d, (5.6, 0)); inp(d, M, sin=False, lbl='$V_b$'); d.add(elm.Resistor().at(M.source).down(1.6).label('$R_S$', loc='bottom', color=ACC).color(ACC)); d.add(elm.Ground()); d.add(elm.Line().at(M.drain).up(.4)); d.add(elm.Dot(open=True))
L(d, (5.8, -3.6), '$R_{eq} = (1 + g_m R_S)\\,r_o + R_S$', fontsize=12)
x0 = 10.4; yt = 1.6; ym = -.4; yb = -2.4
d.add(elm.SourceV().at((x0, yb)).up().toy(yt).label('$v_X$', loc='top', color=ACC).color(ACC)); d.add(elm.Line().right(2.6)); L(d, (x0 + .9, yt + .35), '$i_X$ →', color=ACC)
d.add(elm.Dot()); d.add(elm.SourceControlledI().at((x0 + 2.6, yt)).down().toy(ym).label('$g_m v_1$', loc='top', color=COB).color(COB))
d.add(elm.Line().at((x0 + 2.6, yt)).right(1.4)); d.add(elm.Resistor().down().toy(ym).label('$r_o$', loc='bottom')); d.add(elm.Line().left(1.4)); d.add(elm.Dot())
d.add(elm.Resistor().at((x0 + 2.6, ym)).down().toy(yb).label('$R_S$', loc='bottom', color=ACC).color(ACC)); d.add(elm.Line().left(2.6))
d.add(elm.Line().at((x0 + 1.2, ym)).tox(x0 + 2.6).color(GRY)); d.add(elm.Gap().at((x0 + 1.2, ym)).down().toy(yb).label(['−', '$v_1$', '+'], loc='top'))
L(d, (x0 + 4.2, ym - 1.0), '$i_X R_S$', halign='left', fontsize=10, color=GRY)
L(d, (x0 + 1.4, -3.6), T('kapı AC toprakta: $v_1 = -i_X R_S$', 'gate at AC ground: $v_1 = -i_X R_S$'), fontsize=10.5, color=GRY)
save_sd(d, str(OUT / f"e1-38-dejenere-akim{SUF}.svg"))

fig, ax = plt.subplots(figsize=(5.8, 2.8)); v = np.linspace(0, 3, 300); I0 = .2e-3
for r, c, lbl in ((20e3, ACC, T('$r_o$ = 20 kΩ', '$r_o$ = 20 kΩ')), (41e3, COB, T('$R_S$ = 1 kΩ ile 41 kΩ', 'with $R_S$ = 1 kΩ: 41 kΩ')), (1e12, GRY, T('ideal', 'ideal'))):
    vmin = .5; vv = v[v >= vmin]; ax.plot(vv, (I0 + (vv - 1.5) / r) * 1e3, color=c, lw=2 if r < 1e9 else 1.2, ls='-' if r < 1e9 else ':', label=lbl)
ax.set_xlabel('$V_1$ (V)'); ax.set_ylabel('$I_1$ (mA)'); ax.set_xlim(0, 3); ax.set_ylim(.1, .3); ax.legend(fontsize=8.5, frameon=False, loc='upper left'); ax.grid(alpha=.25); clean(ax)
ax.set_title(DEC(T('doymada akım: empedans büyüdükçe daha düz ($g_m$ = 1 mS)', 'current in saturation: flatter as the impedance rises ($g_m$ = 1 mS)')), fontsize=9.5)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-38-iv{SUF}.svg"))

# 6) Kaskod
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
M1 = Fet(d, (1.6, 1.0)); d.add(elm.Line().at(M1.gate).left(.9)); d.add(elm.Battery().down(1.6).reverse().label('$V_{b1}$', loc='top')); d.add(elm.Ground())
M2 = Fet(d, (M1.source[0], M1.source[1] - .6), a='drain'); d.add(elm.Line().at(M1.source).toy(M2.drain[1]))
d.add(elm.Line().at(M2.gate).left(.5)); d.add(elm.Battery().down(1.0).reverse().label('$V_{b2}$', loc='top')); d.add(elm.Ground()); d.add(elm.Ground().at(M2.source))
d.add(elm.Line().at(M1.drain).up(.4)); d.add(elm.Dot(open=True))
L(d, (M1.drain[0] + .3, M1.drain[1] - .9), '$M_1$', halign='left'); L(d, (M2.drain[0] + .3, M2.drain[1] - .9), '$M_2$', halign='left')
L(d, (4.6, -.6), '≡', fontsize=20)
M = Fet(d, (6.6, 1.0)); d.add(elm.Line().at(M.gate).left(.6)); d.add(elm.Line().at(M.drain).up(.4)); d.add(elm.Dot(open=True))
d.add(elm.Resistor().at(M.source).down(1.8).label('$r_{o2}$', loc='bottom', color=ACC).color(ACC)); d.add(elm.Ground())
L(d, (5.2, -4.0), '$R_{eq} = (1 + g_{m1} r_{o1})\\,r_{o2} + r_{o1}$', fontsize=13)
save_sd(d, str(OUT / f"e1-38-kaskod{SUF}.svg"))
