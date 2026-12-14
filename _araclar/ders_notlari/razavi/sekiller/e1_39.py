"""E1-39 şekilleri: dejenere CS çıkış empedansı, dirençli bölücüyle kutuplama ve mikrofon yüklemesi, R_D üst sınırı, anten ve kuplaj kapasitörü, kademeli katlar, öz kutuplamalı CS, kutuplama duyarlılığı, ortak kapılı kat."""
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

# 1) Dejenere CS çıkış empedansı
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
M = Fet(d, (1.6, 0)); d.add(elm.Line().at(M.gate).left(.6)); d.add(elm.Ground())
yb = M.source[1] - 1.8
d.add(elm.Resistor().at(M.source).down().toy(yb).label('$R_S$', loc='bottom', color=ACC).color(ACC)); d.add(elm.Ground())
d.add(elm.Resistor().at(M.drain).up(1.6).label('$R_D$', loc='bottom')); rail(d, M.drain[0] - .5, M.drain[0] + .5, M.drain[1] + 1.6, T('$V_{DD}$ (AC 0)', '$V_{DD}$ (AC 0)'))
d.add(elm.Line().at(M.drain).right(1.8)); d.add(elm.SourceV().down().reverse().toy(yb).label('$v_X$', loc='bottom', color=COB).color(COB)); d.add(elm.Ground())
L(d, (M.drain[0] + .7, M.drain[1] + .3), '$i_X$ ←', color=COB, halign='left', fontsize=11)
L(d, (M.source[0] - .4, yb - .9), T('M + $R_S$: $(1+g_m r_o)R_S + r_o$', 'M + $R_S$: $(1+g_m r_o)R_S + r_o$'), color=GRY, fontsize=10)
x0 = 7.8; yt = 1.4; yb2 = -1.4
L(d, (6.6, 0), '≡', fontsize=18)
d.add(elm.Line().at((x0, yt)).tox(x0 + 5.8))
d.add(elm.Resistor().at((x0, yt)).down().toy(yb2).label('$R_D$', loc='bottom'))
d.add(elm.Resistor().at((x0 + 1.6, yt)).down().toy(yb2).label('$(1+g_m r_o)R_S + r_o$', loc='bottom', color=ACC).color(ACC))
d.add(elm.SourceV().at((x0 + 5.8, yt)).down().reverse().toy(yb2).label('$v_X$', loc='bottom', color=COB).color(COB))
d.add(elm.Line().at((x0, yb2)).tox(x0 + 5.8)); d.add(elm.Ground().at((x0 + 1.6, yb2)))
L(d, (6.0, yb - 1.9), '$R_{out} = R_D \\parallel [(1 + g_m r_o) R_S + r_o]$   ' + T('($\\lambda = 0$ ise $R_D$)', '($R_D$ if $\\lambda = 0$)'), fontsize=13)
save_sd(d, str(OUT / f"e1-39-rout{SUF}.svg"))

# 2) Dirençli bölücü ile kutuplama ve mikrofon modeli
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
X = (3.0, 0)
M = Fet(d, (4.0, 0)); d.add(elm.Line().at(X).tox(M.gate[0])); d.add(elm.Dot().at(X)); L(d, (X[0] - .1, X[1] + .35), '$X$', halign='right')
ytop = M.drain[1] + 1.8
d.add(elm.Resistor().at(M.drain).up().toy(ytop).label('$R_D$', loc='bottom'))
d.add(elm.Resistor().at(X).up().toy(ytop).label('$R_1$', loc='top'))
rail(d, X[0] - .4, M.drain[0] + .5, ytop)
d.add(elm.Resistor().at(X).down(2.0).label('$R_2$', loc='top')); d.add(elm.Ground())
d.add(elm.Ground().at(M.source)); outp(d, (M.drain[0], M.drain[1] + .6))
d.add(elm.Line().at((M.drain[0], M.drain[1] + .6)).toy(M.drain[1] + .6))
d.add(elm.Resistor().at(X).left(2.0).label('$R_{mic}$', loc='top', color=ACC).color(ACC))
d.add(elm.SourceSin().down(2.0).label('$v_{in}$', loc='top', color=ACC).color(ACC)); d.add(elm.Ground())
L(d, (0.0, -3.2), T('mikrofon modeli', 'microphone model'), color=ACC, fontsize=10)
L(d, (3.4, -4.3), '$\\dfrac{V_{out}}{v_{in}} = \\dfrac{R_1 \\parallel R_2}{R_1 \\parallel R_2 + R_{mic}} \\cdot (-g_m R_D)$', fontsize=13)
L(d, (3.4, -5.6), '$V_0 = V_{DD}\\,R_2/(R_1 + R_2)$', fontsize=12)
save_sd(d, str(OUT / f"e1-39-bolucu{SUF}.svg"))

# 3) R_D üst sınırı (sayısal)
VDD, ID, V0, VT = 1.8, .5e-3, .8, .4
gm = 2 * ID / (V0 - VT); rmax = (VDD - V0 + VT) / ID
rd = np.linspace(0, 4e3, 400)
fig, ax = plt.subplots(figsize=(6.4, 3.4))
ax.plot(rd / 1e3, VDD - ID * rd, color=COB, lw=2, label=T('$V_D = V_{DD} - I_D R_D$', '$V_D = V_{DD} - I_D R_D$'))
ax.axhline(V0 - VT, color=COB, ls=':', lw=1.2); ax.text(.1, V0 - VT + .04, DEC('$V_0 - V_{TH}$ = 0.4 V'), color=COB, fontsize=9)
ax.axvspan(rmax / 1e3, 4, color=ACC, alpha=.1); ax.text(3.4, 1.6, T('triyot', 'triode'), color=ACC, ha='center', fontsize=10)
ax.set_xlabel('$R_D$ (kΩ)'); ax.set_ylabel('$V_D$ (V)', color=COB); ax.set_ylim(0, 1.9); ax.set_xlim(0, 4)
ax2 = ax.twinx(); m = rd <= rmax
ax2.plot(rd[m] / 1e3, gm * rd[m], color=ACC, lw=2); ax2.plot(rd[~m] / 1e3, gm * rd[~m], color=ACC, lw=1.2, ls='--')
ax2.set_ylabel('$|A_v| = g_m R_D$', color=ACC); ax2.set_ylim(0, 10)
ax.text(rmax / 1e3 + .05, 1.25, DEC(f'$R_{{D,max}}$ = {rmax / 1e3:.1f} kΩ'), fontsize=9)
ax.set_title(DEC(T('$V_{DD}$ = 1.8 V, $I_D$ = 0.5 mA, $V_0$ = 0.8 V, $g_m$ = 2.5 mS: en çok $|A_v|$ = 7', '$V_{DD}$ = 1.8 V, $I_D$ = 0.5 mA, $V_0$ = 0.8 V, $g_m$ = 2.5 mS: at most $|A_v|$ = 7')), fontsize=9)
ax.legend(fontsize=8.5, frameon=False, loc='upper center'); ax.grid(alpha=.25)
for a in (ax, ax2): a.spines['top'].set_visible(False)
save_mpl(fig, str(OUT / f"e1-39-rd-sinir{SUF}.svg"))

# 4) Anten kutuplamayı bozar; kuplaj kapasitörü
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
for i, cap in enumerate((False, True)):
    ox = i * 8.0
    X = (ox + 3.0, 0); M = Fet(d, (ox + 3.8, 0)); d.add(elm.Line().at(X).tox(M.gate[0])); d.add(elm.Dot().at(X))
    ytop = M.drain[1] + 1.4
    d.add(elm.Resistor().at(M.drain).up().toy(ytop).label('$R_D$', loc='bottom'))
    d.add(elm.Resistor().at(X).up().toy(ytop).label('$R_1$', loc='top')); rail(d, X[0] - .4, M.drain[0] + .4, ytop)
    d.add(elm.Resistor().at(X).down(2.0).label('$R_2$', loc='bottom')); d.add(elm.Ground()); d.add(elm.Ground().at(M.source))
    if cap:
        d.add(elm.Capacitor().at(X).left(2.2).label('$C$', loc='top', color=COB).color(COB)); A = (X[0] - 2.2, 0)
    else:
        d.add(elm.Line().at(X).left(2.2)); A = (X[0] - 2.2, 0)
    d.add(elm.Inductor2(loops=3).at(A).down(2.0).label(T('halka\nanten', 'loop\nantenna'), loc='bottom', color=ACC).color(ACC)); d.add(elm.Ground())
    if not cap:
        L(d, (ox + 2.4, -3.4), T('DC\'de anten = tel: $V_G$ = 0, M kapalı', 'at DC the antenna is a wire: $V_G$ = 0, M is off'), color=ACC, fontsize=11)
    else:
        L(d, (ox + 2.6, -3.4), T('C, DC\'yi ayırır; sinyalde $1/(C\\omega)$ küçük', 'C blocks DC; at signal frequencies $1/(C\\omega)$ is small'), color=COB, fontsize=11)
save_sd(d, str(OUT / f"e1-39-anten{SUF}.svg"))

# 5) Kademeli iki kat, doğrudan bağlantı
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
M1 = Fet(d, (2.0, 0)); inp(d, M1)
d.add(elm.Resistor().at(M1.source).down(1.6).label('$R_S$', loc='bottom', color=ACC).color(ACC)); d.add(elm.Ground())
ytop = M1.drain[1] + 2.0
d.add(elm.Resistor().at(M1.drain).up().toy(ytop).label('$R_{D1}$', loc='bottom'))
Xn = (M1.drain[0], M1.drain[1] + .4); d.add(elm.Dot().at(Xn)); L(d, (Xn[0] + .6, Xn[1] - .35), '$X$', halign='left')
M2 = Fet(d, (Xn[0] + 3.0, Xn[1] - 1.2)); d.add(elm.Line().at(Xn).right(1.6)); d.add(elm.Line().toy(M2.gate[1])); d.add(elm.Line().tox(M2.gate[0]))
d.add(elm.Ground().at(M2.source))
d.add(elm.Resistor().at(M2.drain).up().toy(ytop).label('$R_{D2}$', loc='bottom')); rail(d, M1.drain[0] - .5, M2.drain[0] + .5, ytop)
outp(d, (M2.drain[0], M2.drain[1] + .4)); L(d, (M1.source[0] + .35, M1.source[1] + .5), '$M_1$', halign='left'); L(d, (M2.source[0] + .35, M2.source[1] + .5), '$M_2$', halign='left')
L(d, (Xn[0] + 1.2, M1.source[1] - 1.2), T('$V_{D1}$ = $V_{G2}$: kapasitör yok', '$V_{D1}$ = $V_{G2}$: no capacitor'), color=COB, fontsize=10, halign='left')
L(d, (4.0, -4.4), '$v_{out}/v_{in} = (v_X/v_{in})\\cdot(v_{out}/v_X) = [-R_{D1}/(1/g_{m1} + R_S)]\\cdot(-g_{m2} R_{D2})$', fontsize=13)
save_sd(d, str(OUT / f"e1-39-kademeli{SUF}.svg"))

# 6) Öz kutuplamalı CS
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
M = Fet(d, (2.0, 0)); d.add(elm.Ground().at(M.source))
N = (M.drain[0], M.drain[1] + .8); d.add(elm.Line().at(M.drain).toy(N[1])); d.add(elm.Dot().at(N))
d.add(elm.Resistor().at(N).up(1.6).label('$R_D$', loc='bottom')); rail(d, N[0] - .5, N[0] + .5, N[1] + 1.6)
d.add(elm.Resistor().at(N).left(2.2).label('$R_F$', loc='top', color=ACC).color(ACC)); d.add(elm.Line().toy(M.gate[1])); d.add(elm.Line().tox(M.gate[0]))
outp(d, N)
L(d, (M.gate[0] - 1.3, M.gate[1] - .6), T('$I_{R_F}$ = 0 ⇒ $V_G = V_D$', '$I_{R_F}$ = 0 ⇒ $V_G = V_D$'), color=GRY, fontsize=10)
xs = 6.4
for k, (t, c) in enumerate([(T('$V_{TH}$ ↓ (başka pul)', '$V_{TH}$ ↓ (another wafer)'), GRY), ('$I_D$ ↑', ACC), ('$V_D = V_{DD} - I_D R_D$ ↓', COB), ('$V_G = V_D$ ↓', COB), (T('$V_{GS}$ ↓ ⇒ $I_D$ artışı frenlenir', '$V_{GS}$ ↓ ⇒ the rise in $I_D$ is held back'), ACC)]):
    L(d, (xs, 1.8 - .75 * k), ('→ ' if k else '') + t, halign='left', color=c, fontsize=11)
L(d, (xs, -2.4), T('$V_D = V_G$ ⇒ her zaman doymada', '$V_D = V_G$ ⇒ always saturated'), halign='left', fontsize=12)
save_sd(d, str(OUT / f"e1-39-oz{SUF}.svg"))

# 7) Kutuplama duyarlılığı: üç yöntem (sayısal)
k = 2.5e-3; ID0 = .5e-3; VT0 = .4; VD0 = 1.8; vov0 = np.sqrt(ID0 / k); RS = 1e3
RDs = (VD0 - VT0 - vov0) / ID0; VGd = VT0 + vov0 + ID0 * RS
def ido(a, V, vt):
    if a == 0: return k * np.clip(V - vt, 0, None) ** 2
    vov = (-1 + np.sqrt(1 + 4 * a * k * (V - vt))) / (2 * a * k); return k * vov ** 2
fig, axs = plt.subplots(1, 2, figsize=(8.4, 3.3))
vt = np.linspace(.3, .5, 100); vd = np.linspace(1.6, 2.0, 100)
cases = [(T('bölücü', 'divider'), GRY, lambda V, t: ido(0, V * (VT0 + vov0) / VD0, t)),
         (T('bölücü + $R_S$ = 1 kΩ', 'divider + $R_S$ = 1 kΩ'), COB, lambda V, t: ido(RS, V * VGd / VD0, t)),
         (T('öz kutuplama', 'self-biased'), ACC, lambda V, t: ido(RDs, V, t))]
for lbl, c, f in cases:
    axs[0].plot(vt, f(VD0, vt) * 1e3, color=c, lw=2, label=lbl); axs[1].plot(vd, f(vd, VT0) * 1e3, color=c, lw=2, label=lbl)
axs[0].set_xlabel('$V_{TH}$ (V)'); axs[1].set_xlabel('$V_{DD}$ (V)')
for a in axs: a.set_ylabel('$I_D$ (mA)'); a.grid(alpha=.25); clean(a); a.axhline(.5, color=GRY, lw=.8, ls=':')
axs[0].legend(fontsize=8.5, frameon=False); axs[0].set_title(DEC(T('nominal: 0.5 mA, $V_{TH}$ = 0.4 V, $V_{DD}$ = 1.8 V', 'nominal: 0.5 mA, $V_{TH}$ = 0.4 V, $V_{DD}$ = 1.8 V')), fontsize=9)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-39-duyarlilik{SUF}.svg"))
for lbl, c, f in cases: print(lbl, [round(float(f(VD0, t)) * 1e3, 3) for t in (.35, .45)], [round(float(f(v, VT0)) * 1e3, 3) for v in (1.62, 1.98)])
print('RDs', RDs, 'VGd', VGd, 'vov', vov0)

# 8) Ortak kapılı kat
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
M = Fet(d, (2.0, 0)); inp(d, M, sin=False)
d.add(elm.SourceSin().at(M.source).down(1.6).label('$v_{in}$', loc='bottom', color=ACC).color(ACC)); d.add(elm.Ground())
d.add(elm.Resistor().at(M.drain).up(1.6).label('$R_D$', loc='bottom')); rail(d, M.drain[0] - .5, M.drain[0] + .5, M.drain[1] + 1.6); outp(d, (M.drain[0], M.drain[1] + .3))
xs = 5.6
for kk, (t, c) in enumerate([(T('giriş kaynakta ↑ $\\Delta V$', 'input at the source ↑ $\\Delta V$'), ACC), (T('kapı sabit ⇒ $V_{GS}$ ↓', 'gate fixed ⇒ $V_{GS}$ ↓'), GRY), ('$I_D$ ↓', GRY), ('$V_{out} = V_{DD} - I_D R_D$ ↑', COB)]):
    L(d, (xs, 1.2 - .75 * kk), ('→ ' if kk else '') + t, halign='left', color=c, fontsize=11)
L(d, (xs, -2.2), T('kazanç pozitif: kat eviren değil', 'positive gain: the stage does not invert'), halign='left', fontsize=12)
save_sd(d, str(OUT / f"e1-39-ortak-kapi{SUF}.svg"))
