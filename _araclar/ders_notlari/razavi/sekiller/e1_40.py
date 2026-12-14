"""E1-40 şekilleri: ortak kapılı kat ve küçük sinyal modeli, giriş empedansı ve anten eşleştirmesi, CS ile CG çıkış empedansı, CS+CG kademesi, kaynak dirençli CG çıkış empedansı, V anten ve kutuplama, akım bölüşümü, tasarım örneği."""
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
def cg(d, xy, vin=True, lbl='$V_b$', rd='$R_D$', h=1.6):
    M = Fet(d, xy); d.add(elm.Line().at(M.gate).left(.5)); d.add(elm.Dot(open=True)); L(d, (M.gate[0] - .65, M.gate[1]), lbl, halign='right')
    d.add(elm.Resistor().at(M.drain).up(h).label(rd, loc='bottom')); rail(d, M.drain[0] - .5, M.drain[0] + .5, M.drain[1] + h)
    return M

# 1) CG ve küçük sinyal modeli
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
M = cg(d, (2.0, 0)); d.add(elm.SourceSin().at(M.source).down(1.6).label('$v_{in}$', loc='bottom', color=ACC).color(ACC)); d.add(elm.Ground())
outp(d, (M.drain[0], M.drain[1] + .3))
L(d, (6.4, 0), '⇒', fontsize=16)
x0 = 7.6; yt = 1.4; ym = -.6; yb = -2.6
d.add(elm.Dot().at((x0 + 1.4, yt))); L(d, (x0 + 1.4, yt + .35), 'D')
d.add(elm.SourceControlledI().at((x0 + 1.4, yt)).down().toy(ym).label('$g_m v_1$', loc='bottom', color=COB).color(COB))
d.add(elm.Dot()); L(d, (x0 + 1.15, ym - .05), 'S', halign='right')
d.add(elm.SourceSin().at((x0 + 1.4, ym)).down().toy(yb).label('$v_{in}$', loc='bottom', color=ACC).color(ACC))
d.add(elm.Line().at((x0 + 1.4, yt)).right(1.8)); d.add(elm.Resistor().down().toy(yb).label('$R_D$', loc='bottom'))
d.add(elm.Line().at((x0 + 1.4, yb)).tox(x0 + 3.2)); d.add(elm.Ground().at((x0 + 2.3, yb)))
d.add(elm.Line().at((x0 + 3.2, yt)).right(.6)); d.add(elm.Dot(open=True)); L(d, (x0 + 4.0, yt), '$v_{out}$', halign='left')
d.add(elm.Line().at((x0 - .6, ym + 1.0)).down(.3)); d.add(elm.Ground()); L(d, (x0 - .6, ym + 1.35), T('G (AC 0)', 'G (AC 0)'))
L(d, (5.6, yb - 2.1), '$v_1 = v_G - v_S = -v_{in}$', color=GRY, fontsize=11)
L(d, (5.6, yb - 1.3), '$v_{out}/R_D = -g_m v_1 = g_m v_{in}$  ⇒  $A_v = +g_m R_D$   ($\\lambda = 0$)', fontsize=13)
save_sd(d, str(OUT / f"e1-40-cg-model{SUF}.svg"))

# 2) Giriş empedansı ve anten eşleştirmesi
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
x0 = 0; yt = 1.4; yb = -1.4
d.add(elm.SourceControlledI().at((x0 + 2.0, yt)).down().toy(yb).label('$g_m v_1$', loc='bottom', color=COB).color(COB))
d.add(elm.Line().at((x0 + 2.0, yt)).left(.8)); d.add(elm.Ground()); L(d, (x0 + .6, yt + .35), T('D (AC 0)', 'D (AC 0)'))
d.add(elm.Dot().at((x0 + 2.0, yb))); d.add(elm.Line().at((x0 + 2.0, yb)).right(2.2)); d.add(elm.SourceV().down(1.6).reverse().label('$v_X$', loc='bottom', color=ACC).color(ACC)); d.add(elm.Ground())
L(d, (x0 + 3.1, yb + .35), '← $i_X$', color=ACC, fontsize=11); L(d, (x0 + 1.4, yb - 1.0), T('S; G = 0 ⇒ $v_1 = -v_X$', 'S; G = 0 ⇒ $v_1 = -v_X$'), color=GRY, fontsize=10)
L(d, (x0 + 2.4, yb - 2.6), '$i_X - g_m v_X = 0$ ⇒ $R_{in} = 1/g_m$', fontsize=13)
# anten + CG LNA
M = cg(d, (9.6, 1.0)); outp(d, (M.drain[0], M.drain[1] + .3))
d.add(elm.Line().at(M.source).down(.4)); A = (M.source[0], M.source[1] - .4)
d.add(elm.Resistor().at(A).right(1.8).label(T('$R_{ant}$ = 50 Ω', '$R_{ant}$ = 50 Ω'), loc='top', color=ACC).color(ACC)); d.add(elm.SourceSin().down(1.6).label('$v_{ant}$', loc='bottom', color=ACC).color(ACC)); d.add(elm.Ground())
L(d, (A[0] - .2, A[1] - .1), '$1/g_m$ = 50 Ω ↑', color=COB, fontsize=11, halign='right')
L(d, (A[0] + .6, A[1] - 2.8), T('eşleştirme: $R_{in} = R_{ant}$', 'matching: $R_{in} = R_{ant}$'), fontsize=12)
save_sd(d, str(OUT / f"e1-40-rin{SUF}.svg"))

# 3) CS ve CG çıkış empedansı testi aynı devre
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
for i, (t, gnd_gate) in enumerate([(T('CS: giriş kapıda (sıfırlandı)', 'CS: input at the gate (zeroed)'), True), (T('CG: giriş kaynakta (sıfırlandı)', 'CG: input at the source (zeroed)'), False)]):
    ox = i * 6.4; M = Fet(d, (ox + 1.6, 0)); d.add(elm.Line().at(M.gate).left(.6)); d.add(elm.Ground()); d.add(elm.Ground().at(M.source))
    d.add(elm.Resistor().at(M.drain).up(1.4).label('$R_D$', loc='bottom')); rail(d, M.drain[0] - .5, M.drain[0] + .5, M.drain[1] + 1.4, 'AC 0')
    d.add(elm.Line().at(M.drain).right(1.4)); d.add(elm.SourceV().down().reverse().toy(M.source[1] - .6).label('$v_X$', loc='bottom', color=COB).color(COB)); d.add(elm.Ground())
    L(d, (ox + 2.2, -2.6), t, fontsize=10, color=ACC if gnd_gate else COB)
L(d, (5.3, 0), '≡', fontsize=18)
L(d, (5.3, -3.5), '$R_{out} = R_D$  ($\\lambda = 0$)', fontsize=13)
save_sd(d, str(OUT / f"e1-40-rout{SUF}.svg"))

# 4) Dejenere CS + CG kademesi
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
M1 = Fet(d, (2.0, 0)); inp(d, M1)
d.add(elm.Resistor().at(M1.source).down(1.6).label('$R_S$', loc='bottom', color=ACC).color(ACC)); d.add(elm.Ground())
ytop = 99
Xn = (M1.drain[0], M1.drain[1] + .4)
M2 = cg(d, (Xn[0] + 2.6, Xn[1] + 1.2), rd='$R_{D2}$', h=1.0); ytop = M2.drain[1] + 1.0
d.add(elm.Resistor().at(M1.drain).up().toy(ytop).label('$R_{D1}$', loc='bottom'))
Xn = (M1.drain[0], M1.drain[1] + .4); d.add(elm.Dot().at(Xn)); L(d, (Xn[0] - .15, Xn[1] + .3), '$X$', halign='right')

d.add(elm.Line().at(Xn).tox(M2.source[0])); d.add(elm.Line().toy(M2.source[1]))
d.add(elm.Line().at((M1.drain[0] - .5, ytop)).tox(M2.drain[0] - .5).linewidth(3))
outp(d, (M2.drain[0], M2.drain[1] + .3))
L(d, (M1.source[0] + .35, M1.source[1] + .5), '$M_1$', halign='left'); L(d, (M2.source[0] + .35, M2.source[1] + .5), '$M_2$', halign='left')
L(d, (Xn[0] + .5, Xn[1] - .45), T('→ $1/g_{m2}$', '→ $1/g_{m2}$'), color=COB, fontsize=11, halign='left')
L(d, (4.0, -4.4), '$v_{out}/v_{in} = [-(R_{D1} \\parallel 1/g_{m2})/(1/g_{m1} + R_S)]\\cdot g_{m2} R_{D2}$', fontsize=13)
save_sd(d, str(OUT / f"e1-40-cs-cg{SUF}.svg"))

# 5) Kaynak dirençli CG çıkış empedansı = dejenere CS
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
M = Fet(d, (1.6, 0)); d.add(elm.Line().at(M.gate).left(.6)); d.add(elm.Ground()); L(d, (M.gate[0] - .6, M.gate[1] + .4), T('$V_b$ → AC 0', '$V_b$ → AC 0'), fontsize=10, color=GRY)
d.add(elm.Resistor().at(M.source).down(1.6).label('$R_S$', loc='bottom', color=ACC).color(ACC)); d.add(elm.Ground())
d.add(elm.Resistor().at(M.drain).up(1.4).label('$R_D$', loc='bottom')); rail(d, M.drain[0] - .5, M.drain[0] + .5, M.drain[1] + 1.4, 'AC 0')
d.add(elm.Line().at(M.drain).right(1.6)); d.add(elm.SourceV().down().reverse().toy(M.source[1] - 1.6).label('$v_X$', loc='bottom', color=COB).color(COB)); d.add(elm.Ground())
L(d, (6.2, .6), T('kapı solda çizilince:\nkaynak dejenerasyonlu CS', 'drawn with the gate on the left:\na source-degenerated CS'), halign='left', fontsize=11, color=GRY)
L(d, (6.2, -1.4), '$R_{out} = R_D \\parallel [(1 + g_m r_o)R_S + r_o]$', halign='left', fontsize=13)
save_sd(d, str(OUT / f"e1-40-rout-rs{SUF}.svg"))

# 6) V anten: DC'de açık devre; R_S ile kutuplama
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
for i, rs in enumerate((False, True)):
    ox = i * 7.6; M = cg(d, (ox + 3.6, 1.0)); outp(d, (M.drain[0], M.drain[1] + .3), l=.6)
    yS = M.source[1] - .5; d.add(elm.Line().at(M.source).toy(yS)); d.add(elm.Dot())
    A = (M.source[0] - 1.6, yS); d.add(elm.Line().at((M.source[0], yS)).tox(A[0]))
    B = (A[0], yS - .6); d.add(elm.Line().at(B).down(.5)); d.add(elm.Ground())
    d.add(elm.Line().at(A).to((A[0] - 1.1, A[1] + 1.0)).color(ACC)); d.add(elm.Line().at(B).to((B[0] - 1.1, B[1] - 1.0)).color(ACC))
    L(d, (A[0] - 1.3, yS - .3), T('V anten', 'V antenna'), color=ACC, fontsize=10, halign='right')
    if rs:
        d.add(elm.Resistor().at((M.source[0], yS)).down(1.6).label('$R_S$', loc='bottom', color=COB).color(COB)); d.add(elm.Ground())
        L(d, (ox + 2.6, -3.4), T('$R_S$ DC akımına yol açar', '$R_S$ gives the DC current a path'), color=COB, fontsize=11)
    else:
        L(d, (ox + 2.6, -3.4), T('DC\'de açık devre: $I_D$ = 0, $g_m$ = 0', 'open at DC: $I_D$ = 0, $g_m$ = 0'), color=ACC, fontsize=11)
save_sd(d, str(OUT / f"e1-40-v-anten{SUF}.svg"))

# 7) Akım bölüşümü ve toplam kazanç
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
M = cg(d, (4.4, 1.0)); outp(d, (M.drain[0], M.drain[1] + .3))
yS = M.source[1] - .6; d.add(elm.Line().at(M.source).toy(yS)); X = (M.source[0], yS); d.add(elm.Dot().at(X)); L(d, (X[0] + .2, X[1] - .3), '$X$', halign='left')
d.add(elm.Resistor().at(X).down(1.6).label('$R_S$', loc='bottom', color=COB).color(COB)); d.add(elm.Ground())
d.add(elm.Resistor().at(X).left(2.0).label('$R_{ant}$', loc='top', color=ACC).color(ACC)); d.add(elm.SourceSin().down(1.6).label('$v_{ant}$', loc='top', color=ACC).color(ACC)); d.add(elm.Ground())
L(d, (X[0] - 1.0, X[1] - .5), '$i_{ant}$ →', color=ACC, fontsize=11); L(d, (X[0] + .25, X[1] + .55), '↑ $i_1$', color=GRY, halign='left', fontsize=11); L(d, (X[0] + .25, X[1] - 1.0), '↓ $i_2$', color=GRY, halign='left', fontsize=11)
L(d, (7.6, 1.2), '$i_1 = \\dfrac{R_S}{R_S + 1/g_m}\\, i_{ant}$', halign='left', fontsize=13)
L(d, (7.6, -.6), '$\\dfrac{v_{out}}{v_{ant}} = \\dfrac{(1/g_m) \\parallel R_S}{R_{ant} + (1/g_m) \\parallel R_S}\\cdot g_m R_D$', halign='left', fontsize=13)
L(d, (7.6, -2.2), T('istek: $R_S \\gg 1/g_m$', 'goal: $R_S \\gg 1/g_m$'), halign='left', fontsize=12, color=COB)
save_sd(d, str(OUT / f"e1-40-akim{SUF}.svg"))

# 8) Tasarım örneği: W/L taraması (sayısal)
import matplotlib.pyplot as plt
VDD, ID, kp, VT, Ra = 1.5, 1e-3, 100e-6, .5, 50
wl = np.linspace(30, 300, 300)
vov = np.sqrt(2 * ID / (kp * wl)); gm = 2 * ID / vov; RS = (VDD - VT - vov) / ID; RD = VT / ID
av = gm * RD; par = 1 / (gm + 1 / RS); tot = par / (Ra + par) * av; frac = RS / (RS + 1 / gm)
fig, axs = plt.subplots(1, 2, figsize=(8.6, 3.3))
axs[0].plot(wl, 1 / gm, color=COB, lw=2, label='$1/g_m$'); axs[0].plot(wl, RS, color=ACC, lw=2, label='$R_{S,max}$')
axs[0].set_ylabel('Ω'); axs[0].set_ylim(0, 900)
axs[1].plot(wl, av, color=COB, lw=2, label='$g_m R_D$'); axs[1].plot(wl, tot, color=ACC, lw=2, label=T('$v_{out}/v_{ant}$ ($R_{ant}$ = 50 Ω)', '$v_{out}/v_{ant}$ ($R_{ant}$ = 50 Ω)'))
axs[1].plot(wl, frac, color=GRY, lw=1.4, ls='--', label='$i_1/i_{ant}$')
for a in axs:
    a.set_xlabel('$W/L$'); a.grid(alpha=.25); clean(a); a.legend(fontsize=8.5, frameon=False)
    for w in (50, 100): a.axvline(w, color=GRY, lw=.8, ls=':')
axs[0].set_title(DEC(T('$V_{DD}$ = 1.5 V, $I_D$ = 1 mA, $V_G = V_{DD}$, $R_D$ = 500 Ω', '$V_{DD}$ = 1.5 V, $I_D$ = 1 mA, $V_G = V_{DD}$, $R_D$ = 500 Ω')), fontsize=9)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-40-tasarim{SUF}.svg"))
for w in (50, 100, 200):
    i = np.argmin(abs(wl - w)); print(w, 'vov', round(vov[i], 3), 'gm mS', round(gm[i] * 1e3, 2), '1/gm', round(1 / gm[i]), 'RS', round(RS[i]), 'av', round(av[i], 2), 'par', round(par[i], 1), 'tot', round(tot[i], 2), 'frac', round(frac[i], 2))
