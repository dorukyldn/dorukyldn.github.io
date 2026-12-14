"""E1-36 şekilleri: sade gösterim, savaktan AC toprağa dirençler, sayısal örnek ve R_D sınırı, g_m üst sınırı, r_o ve akım kaynağı yükü, kapı empedansları."""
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
k1 = 100e-6 * 10; vth = .5
Fet = lambda d, xy, a='gate': d.add(elm.AnalogNFet().theta(0).at(xy).anchor(a).reverse())
def vdd(d, xy, t='$V_{DD}$'):
    d.add(elm.Line().at((xy[0] - .5, xy[1])).right(1.0).linewidth(3)); L(d, (xy[0] + .6, xy[1] + .05), t, halign='left')
def inp(d, M, sin=True):
    d.add(elm.Line().at(M.gate).left(.9))
    if sin: d.add(elm.SourceSin().down(1.2).label('$v_{in}$', loc='top', color=ACC).color(ACC))
    d.add(elm.Battery().down(1.0).reverse().label('$V_0$', loc='top')); d.add(elm.Ground())

# 1) Sade gösterim
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
M = Fet(d, (2.4, 1.2)); ys = M.source[1] - .6
d.add(elm.Line().at(M.gate).left(.9)); d.add(elm.SourceSin().down(1.2).label('$v_{in}$', loc='top', color=ACC).color(ACC)); d.add(elm.Battery().down().toy(ys).reverse().label('$V_0$', loc='top'))
d.add(elm.Line().at(M.source).toy(ys)); d.add(elm.Line().at((M.gate[0] - .9, ys)).tox(M.source[0] + 2.4))
d.add(elm.Resistor().at(M.drain).up(1.6).label('$R_D$', loc='bottom')); d.add(elm.Line().right().tox(M.source[0] + 2.4)); d.add(elm.Battery().down().toy(ys).reverse().label('$V_1$', loc='bottom'))
d.add(elm.Line().at(M.drain).right(1.0)); d.add(elm.Dot(open=True)); d.add(elm.Line().at((M.drain[0] + 1.0, ys)).up(.4)); d.add(elm.Dot(open=True))
L(d, (M.drain[0] + 1.2, (M.drain[1] + ys) / 2 + .2), '$V_{out}$', halign='left')
L(d, (7.4, .6), '≡', fontsize=22)
M = Fet(d, (10.4, 1.2)); inp(d, M); d.add(elm.Ground().at(M.source))
d.add(elm.Resistor().at(M.drain).up(1.6).label('$R_D$', loc='bottom')); vdd(d, (M.drain[0], M.drain[1] + 1.6))
d.add(elm.Line().at(M.drain).right(1.0)); d.add(elm.Dot(open=True)); L(d, (M.drain[0] + 1.2, M.drain[1]), '$V_{out}$', halign='left')
L(d, (6.0, -3.6), T('besleme hattı $V_{DD}$, ayrı toprak sembolleri; $V_{out}$ toprağa göre', 'supply rail $V_{DD}$, separate ground symbols; $V_{out}$ is relative to ground'), fontsize=10, color=GRY)
save_sd(d, str(OUT / f"e1-36-gosterim{SUF}.svg"))

# 2) Savaktan AC toprağa giden dirençler
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
M = Fet(d, (2.4, 1.2)); inp(d, M); d.add(elm.Ground().at(M.source))
d.add(elm.Line().at(M.drain).up(.3)); top = (M.drain[0], M.drain[1] + .3)
d.add(elm.Line().at(top).left(.0))
d.add(elm.Resistor().at(top).up(1.6).label('$R_D$', loc='bottom')); vdd(d, (top[0], top[1] + 1.6))
d.add(elm.Line().at(top).right(1.6)); d.add(elm.Resistor().up(1.6).label('$R_2$', loc='bottom', color=COB).color(COB)); vdd(d, (top[0] + 1.6, top[1] + 1.6), '')
d.add(elm.Line().at((top[0] + 1.6, top[1])).right(1.6)); d.add(elm.Resistor().down(1.8).label('$R_3$', loc='bottom', color=ACC).color(ACC)); d.add(elm.Ground())
d.add(elm.Dot().at(top)); d.add(elm.Dot().at((top[0] + 1.6, top[1])))
d.add(elm.Line().at((top[0] + 3.2, top[1])).right(.8)); d.add(elm.Dot(open=True)); L(d, (top[0] + 4.2, top[1]), '$V_{out}$', halign='left')
L(d, (top[0] + 1.4, -2.6), '$A_v = -g_m\\,(R_D \\parallel R_2 \\parallel R_3)$', fontsize=13)
save_sd(d, str(OUT / f"e1-36-paralel{SUF}.svg"))

# 3) Sayısal örnek: R_D'yi büyütmenin sınırı
VDD, V0, iD = 2.0, 1.2, k1 * .7 ** 2 / 2; gm = 2 * iD / .7
rd = np.linspace(0, 8e3, 400); vds = VDD - iD * rd; rmax = (VDD - .7) / iD
fig, axs = plt.subplots(1, 2, figsize=(8.4, 3.0))
ax = axs[0]; ax.plot(rd / 1e3, vds, color=COB, lw=2); ax.axhline(.7, color=ACC, ls='--', lw=1.2); ax.axvspan(rmax / 1e3, 8, color=ACC, alpha=.08)
ax.text(rmax / 1e3 + .15, 1.6, T('triyot', 'triode'), color=ACC, fontsize=10)
ax.text(.2, .76, DEC(T('$V_{GS} - V_{TH}$ = 0.7 V', '$V_{GS} - V_{TH}$ = 0.7 V')), color=ACC, fontsize=9)
for r, c in ((3e3, GRN), (6e3, ACC)): ax.plot(r / 1e3, VDD - iD * r, 'o', color=c); ax.text(r / 1e3 + .15, VDD - iD * r + .08, DEC(f'{VDD - iD * r:.3f} V'), fontsize=9, color=c)
ax.set_xlabel('$R_D$ (kΩ)'); ax.set_ylabel('$V_{DS}$ (V)'); ax.set_ylim(0, 2.1); ax.grid(alpha=.25); clean(ax)
ax.set_title(DEC(T('$I_D$ = 245 µA sabit: $V_{DS} = V_{DD} - I_D R_D$', '$I_D$ = 245 µA fixed: $V_{DS} = V_{DD} - I_D R_D$')), fontsize=9.5)
ax = axs[1]; m = rd <= rmax; ax.plot(rd[m] / 1e3, gm * rd[m], color=GRN, lw=2); ax.plot(rd[~m] / 1e3, gm * rd[~m], color=GRY, lw=1.2, ls=':')
ax.axvspan(rmax / 1e3, 8, color=ACC, alpha=.08); ax.plot(rmax / 1e3, gm * rmax, 'o', color=ACC)
ax.text(rmax / 1e3 - .2, gm * rmax + .25, DEC(f'$|A_v|_{{max}}$ ≈ {gm * rmax:.1f}\n$R_D$ ≈ {rmax / 1e3:.2f} kΩ'), fontsize=9, color=ACC, ha='right')
ax.plot(3, gm * 3e3, 'o', color=GRN); ax.text(3.15, gm * 3e3 - .45, DEC('2.1'), fontsize=9, color=GRN)
ax.set_xlabel('$R_D$ (kΩ)'); ax.set_ylabel('$|A_v| = g_m R_D$'); ax.grid(alpha=.25); clean(ax)
ax.set_title(DEC(T('$g_m$ = 0.7 mS; triyot sınırının ötesi geçersiz', '$g_m$ = 0.7 mS; beyond the triode edge is invalid')), fontsize=9.5)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-36-rd-sinir{SUF}.svg"))

# 4) g_m üst sınırı (I_D sabit, W/L büyür)
wl = np.logspace(0, 4, 300); iD = 245e-6; gsq = np.sqrt(2 * 100e-6 * wl * iD); gmax = iD / (1.5 * .026)
fig, ax = plt.subplots(figsize=(6.0, 3.0))
ax.semilogx(wl, gsq * 1e3, color=COB, lw=2, label=T('kare yasası: $\\sqrt{2\\mu_n C_{ox}(W/L)I_D}$', 'square law: $\\sqrt{2\\mu_n C_{ox}(W/L)I_D}$'))
ax.semilogx(wl, (gsq ** -2 + gmax ** -2) ** -.5 * 1e3, color=GRN, lw=1.6, ls='--', label=T('gerçek davranış (nitel)', 'actual behaviour (qualitative)'))
ax.axhline(gmax * 1e3, color=ACC, lw=1.4); ax.text(1.2, gmax * 1e3 + .25, DEC(f'$I_D/(1.5\\,V_T)$ ≈ {gmax * 1e3:.1f} mS'), color=ACC, fontsize=9.5)
ax.plot(10, np.sqrt(2 * 100e-6 * 10 * iD) * 1e3, 'o', color=COB); ax.text(12, .3, DEC(T('örnek: $W/L$ = 10, 0.7 mS', 'example: $W/L$ = 10, 0.7 mS')), fontsize=9, color=COB)
ax.set_xlabel('$W/L$'); ax.set_ylabel('$g_m$ (mS)'); ax.set_ylim(0, 9); ax.legend(fontsize=8.5, frameon=False, loc='center left'); ax.grid(alpha=.25, which='both'); clean(ax)
ax.set_title(DEC(T('$I_D$ = 245 µA sabit; $V_T$ = 26 mV', '$I_D$ = 245 µA fixed; $V_T$ = 26 mV')), fontsize=9.5)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-36-gm-sinir{SUF}.svg"))

# 5) r_o ve akım kaynağı yükü
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
M = Fet(d, (2.4, 1.2)); inp(d, M); d.add(elm.Ground().at(M.source))
d.add(elm.Resistor().at(M.drain).up(1.6).label('$R_D$', loc='bottom')); vdd(d, (M.drain[0], M.drain[1] + 1.6))
d.add(elm.Line().at(M.drain).right(1.2)); d.add(elm.Resistor().down().toy(M.source[1]).label('$r_o$', loc='bottom', color=COB).linestyle('--').color(COB)); d.add(elm.Line().tox(M.source[0]).linestyle('--').color(COB))
d.add(elm.Line().at((M.drain[0] + 1.2, M.drain[1])).right(.8)); d.add(elm.Dot(open=True)); L(d, (M.drain[0] + 2.2, M.drain[1]), '$V_{out}$', halign='left')
L(d, (2.6, -3.0), '$A_v = -g_m (R_D \\parallel r_o)$', fontsize=12)
M = Fet(d, (9.6, 1.2)); inp(d, M); d.add(elm.Ground().at(M.source))
d.add(elm.SourceI().at(M.drain).up(1.6).reverse().label('$I_1$', loc='bottom', color=ACC).color(ACC)); vdd(d, (M.drain[0], M.drain[1] + 1.6))
d.add(elm.Line().at(M.drain).right(1.0)); d.add(elm.Dot(open=True)); L(d, (M.drain[0] + 1.2, M.drain[1]), '$V_{out}$', halign='left')
L(d, (9.8, -3.0), T('ideal akım kaynağı: $A_v = -g_m r_o$', 'ideal current source: $A_v = -g_m r_o$'), fontsize=12)
save_sd(d, str(OUT / f"e1-36-ro{SUF}.svg"))

# 6) Kapı empedansları
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
d.add(elm.SourceV().at((0, -1)).up(2.4).label('$v_X$', loc='top', color=ACC).color(ACC)); d.add(elm.Line().right(1.2)); L(d, (.6, 1.75), '$i_X$ →', color=ACC)
d.add(elm.Resistor().down(1.2).label('$R_1$', loc='bottom')); d.add(elm.Resistor().down(1.2).label('$R_2$', loc='bottom')); d.add(elm.Line().left(1.2))
L(d, (.8, -2.3), T('$R_{in} = v_X/i_X = R_1 + R_2$', '$R_{in} = v_X/i_X = R_1 + R_2$'), fontsize=11)
x0 = 6.0
d.add(elm.Line().at((x0, 1.4)).down(2.4).color(GRY)); L(d, (x0 - .2, .2), T('giriş\nkısa devre', 'input\nshorted'), halign='right', fontsize=9.5, color=GRY)
d.add(elm.Line().at((x0, 1.4)).right(1.2)); d.add(elm.Resistor().down(1.2).label('$R_1$', loc='bottom')); d.add(elm.Dot()); d.add(elm.Resistor().down(1.2).label('$R_2$', loc='bottom')); d.add(elm.Line().left(1.2))
d.add(elm.Line().at((x0 + 1.2, .2)).right(1.4)); d.add(elm.SourceV().at((x0 + 2.6, -1.0)).up(1.2).label('$v_X$', loc='bottom', color=ACC).color(ACC)); d.add(elm.Line().at((x0 + 2.6, -1.0)).left(1.4))
L(d, (x0 + 1.6, -2.3), '$R_{out} = R_1 \\parallel R_2$', fontsize=11)
save_sd(d, str(OUT / f"e1-36-port{SUF}.svg"))
