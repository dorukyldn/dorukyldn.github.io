"""E1-33 şekilleri: g_m bağımlılıkları, paralel cihazlar, savak kutuplaması, kaynakta direnç, büyük ve küçük sinyal, ayrıştırma."""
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

# 1) g_m neyi sabit tuttuğuna bağlı
fig, axs = plt.subplots(1, 2, figsize=(8.2, 3.0))
vo = np.linspace(.05, 1.0, 200); ax = axs[0]
ax.plot(vo, k1 * vo * 1e3, color=COB, lw=2, label=T('$W/L$ sabit: $g_m \\propto V_{ov}$', '$W/L$ fixed: $g_m \\propto V_{ov}$'))
ax.plot(vo, 2 * 1e-3 * .2 / vo * 1e3 / 2, color=ACC, lw=2, label=T('$I_D$ sabit: $g_m \\propto 1/V_{ov}$', '$I_D$ fixed: $g_m \\propto 1/V_{ov}$'))
ax.set_ylim(0, 2.2); ax.set_xlabel('$V_{ov} = V_{GS} - V_{TH}$ (V)'); ax.set_ylabel('$g_m$ (mS)'); ax.legend(fontsize=8.5, frameon=False); ax.grid(alpha=.25); clean(ax)
ax.set_title(T('$I_D$ sabitken $V_{ov}$ artarsa $W/L$ küçülmeli', 'if $V_{ov}$ rises at fixed $I_D$, $W/L$ must shrink'), fontsize=9.5)
i = np.linspace(0, 2e-3, 200); ax = axs[1]
ax.plot(i * 1e3, 2 * i / .4 * 1e3, color=GRN, lw=2, label=T('$V_{ov}$ sabit: $g_m \\propto I_D$', '$V_{ov}$ fixed: $g_m \\propto I_D$'))
ax.plot(i * 1e3, np.sqrt(2 * k1 * i) * 1e3, color=COB, lw=2, label=T('$W/L$ sabit: $g_m \\propto \\sqrt{I_D}$', '$W/L$ fixed: $g_m \\propto \\sqrt{I_D}$'))
ax.set_xlabel('$I_D$ (mA)'); ax.set_ylabel('$g_m$ (mS)'); ax.legend(fontsize=8.5, frameon=False); ax.grid(alpha=.25); clean(ax)
ax.set_title(T('$V_{ov}$ sabitken $I_D$ artarsa $W/L$ büyümeli', 'if $I_D$ rises at fixed $V_{ov}$, $W/L$ must grow'), fontsize=9.5)
fig.suptitle(DEC(T('örnek: $\\mu_n C_{ox}(W/L)$ = 1 mA/V² (mavi), $I_D$ = 0.2 mA (turuncu), $V_{ov}$ = 0.4 V (yeşil)', 'example: $\\mu_n C_{ox}(W/L)$ = 1 mA/V² (blue), $I_D$ = 0.2 mA (orange), $V_{ov}$ = 0.4 V (green)')), fontsize=9)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-33-gm-bagimlilik{SUF}.svg"))

# 2) Paralel iki cihaz
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
M1 = Fet(d, (1.0, 0)); M2 = Fet(d, (3.6, 0)); yd = M1.drain[1] + .5; ysb = M1.source[1] - .4; yg = ysb - .7
d.add(elm.Line().at(M1.drain).toy(yd)); d.add(elm.Line().tox(M2.drain[0])); d.add(elm.Line().toy(M2.drain[1]))
d.add(elm.Line().at((M2.drain[0], yd)).right(.6)); d.add(elm.Dot(open=True)); L(d, (M2.drain[0] + .85, yd), 'D', halign='left')
d.add(elm.Line().at(M1.source).toy(ysb)); d.add(elm.Line().tox(M2.source[0])); d.add(elm.Line().toy(M2.source[1]))
d.add(elm.Line().at((M2.source[0], ysb)).right(.6)); d.add(elm.Dot(open=True)); L(d, (M2.source[0] + .85, ysb), 'S', halign='left')
d.add(elm.Line().at(M1.gate).left(.5)); d.add(elm.Line().toy(yg)); d.add(elm.Line().tox(M2.gate[0] - .5)); d.add(elm.Line().toy(M2.gate[1])); d.add(elm.Line().tox(M2.gate[0]))
d.add(elm.Line().at((M1.gate[0] - .5, yg)).left(.5)); d.add(elm.Dot(open=True)); L(d, (M1.gate[0] - 1.25, yg), 'G', halign='right')
L(d, (M1.gate[0] + .1, M1.drain[1] + .05), '$W/L$', fontsize=10, halign='right'); L(d, (M2.gate[0] + .1, M2.drain[1] + .05), '$W/L$', fontsize=10, halign='right')
L(d, (7.0, 0), '≡', fontsize=22)
M3 = Fet(d, (8.6, 0)); L(d, (M3.gate[0] + .1, M3.drain[1] + .05), '$2W/L$', fontsize=10, halign='right', color=ACC)
d.add(elm.Line().at(M3.gate).left(.5)); d.add(elm.Dot(open=True)); d.add(elm.Line().at(M3.drain).up(.5)); d.add(elm.Dot(open=True)); d.add(elm.Line().at(M3.source).down(.4)); d.add(elm.Dot(open=True))
L(d, (4.6, yg - 1.0), T('aynı $V_{GS}$: akım ve $g_m$ iki katına çıkar', 'same $V_{GS}$: current and $g_m$ double'), fontsize=10.5, color=GRY)
save_sd(d, str(OUT / f"e1-33-paralel{SUF}.svg"))

# 3) Savak kutuplaması
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
for i in range(2):
    x0 = i * 6.4
    M = Fet(d, (x0 + 2.4, 1.6)); ys = M.source[1] - .5
    d.add(elm.Line().at(M.gate).left(.9))
    d.add(elm.Battery().down(1.1).reverse().label('$V_0$', loc='top'))
    d.add(elm.SourceSin().down().toy(ys).label('mic', loc='top', color=ACC).color(ACC))
    d.add(elm.Line().right().tox(M.source[0])); d.add(elm.Line().up().toy(M.source[1]))
    d.add(elm.Line().at((M.source[0], ys)).right(2.0)); xr = M.source[0] + 2.0
    d.add(elm.Line().at(M.drain).up(.5)); d.add(elm.Line().right().tox(xr)); yt = M.drain[1] + .5
    if i == 0:
        d.add(elm.Resistor().at((xr, yt)).down().toy(ys).label('$R_L$', loc='bottom'))
        d.add(elm.Battery().at((M.drain[0] + 1.0, yt)).down().toy(ys).label(DEC('0.4 V'), loc='top', color=ACC).color(ACC))
        L(d, (x0 + 2.4, ys - 2.0), T('(a) $V_{DS}$ sabit: $R_L$ kısa devre, çıkış yok', '(a) fixed $V_{DS}$: $R_L$ shorted, no output'), fontsize=10, color=GRY)
    else:
        d.add(elm.Resistor().at((xr, yt)).down(1.6).label('$R_L$ = 1 kΩ', loc='bottom'))
        d.add(elm.Battery().down().toy(ys).reverse().label(DEC('$V_1$ = 1.4 V'), loc='bottom', color=COB).color(COB))
        L(d, (M.drain[0] - .3, yt + .35), '$V_{out}$', halign='right') if False else None
        d.add(elm.Line().at((xr, yt)).up(.5)); d.add(elm.Dot(open=True)); L(d, (xr + .25, yt + .7), '$V_{out}$', halign='left')
        L(d, (M.drain[0] + .25, M.drain[1] - .9), DEC('$V_{DS}$ = 0.4 V'), fontsize=10, halign='left', color=GRN)
        L(d, (x0 + 2.4, ys - 2.0), T('(b) $R_L$ bir kaynağa ($V_1$) bağlı', '(b) $R_L$ returned to a supply ($V_1$)'), fontsize=10, color=GRY)
save_sd(d, str(OUT / f"e1-33-kutuplama{SUF}.svg"))

# 4) Kaynakta direnç: grafik çözüm
V0, RS = 1.5, 1e3
fig, ax = plt.subplots(figsize=(5.8, 3.0)); vg = np.linspace(0, 1.5, 300)
ax.plot(vg, np.where(vg > vth, k1 * (vg - vth) ** 2 / 2, 0) * 1e3, color=COB, lw=2, label=T('kare yasası', 'square law'))
ax.plot(vg, (V0 - vg) / RS * 1e3, color=ACC, lw=2, label=T('$I_D = (V_0 - V_{GS})/R_S$', '$I_D = (V_0 - V_{GS})/R_S$'))
vov = -1 + np.sqrt(3); ii = k1 * vov ** 2 / 2
ax.plot(vov + vth, ii * 1e3, 'o', color='black'); ax.annotate(DEC(f'$V_{{GS}}$ ≈ {vov + vth:.2f} V\n$I_D$ ≈ {ii * 1e3:.3f} mA'), xy=(vov + vth, ii * 1e3), xytext=(.25, .75), fontsize=9.5, arrowprops=dict(arrowstyle='->', lw=.8))
ax.set_ylim(0, 1.6); ax.set_xlabel('$V_{GS}$ (V)'); ax.set_ylabel('$I_D$ (mA)'); ax.legend(fontsize=8.5, frameon=False, loc='upper right'); ax.grid(alpha=.25); clean(ax)
ax.set_title(DEC(T('$V_0$ = 1.5 V, $R_S$ = 1 kΩ, $\\mu_n C_{ox}(W/L)$ = 1 mA/V², $V_{TH}$ = 0.5 V', '$V_0$ = 1.5 V, $R_S$ = 1 kΩ, $\\mu_n C_{ox}(W/L)$ = 1 mA/V², $V_{TH}$ = 0.5 V')), fontsize=9)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-33-rs-cozum{SUF}.svg"))

d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
M = Fet(d, (2.4, 1.6)); ys = M.source[1] - 2.0
d.add(elm.Line().at(M.gate).left(.9)); d.add(elm.Battery().down().toy(ys).reverse().label('$V_0$', loc='top'))
d.add(elm.Resistor().at(M.source).down().toy(ys).label('$R_S$', loc='bottom', color=ACC).color(ACC))
d.add(elm.Line().at((M.gate[0] - .9, ys)).right(3.4)); xr = M.gate[0] + 2.5
d.add(elm.Line().at(M.drain).up(.5)); d.add(elm.Line().right().tox(xr)); d.add(elm.Battery().down().toy(ys).reverse().label('$V_1$', loc='bottom'))
L(d, (M.drain[0] - .3, M.drain[1] + .2), '$I_D$', halign='right', color=COB)
save_sd(d, str(OUT / f"e1-33-rs{SUF}.svg"))

# 5) Büyük ve küçük sinyal: tam çözüm ve doğrusal yaklaşım
V0 = .9; t = np.linspace(0, 2, 400); i0 = k1 * (V0 - vth) ** 2 / 2; gm = 2 * i0 / (V0 - vth)
fig, axs = plt.subplots(1, 2, figsize=(8.2, 2.9))
for ax, vm in zip(axs, (.04, .3)):
    v = vm * np.sin(2 * np.pi * t)
    ax.plot(t, k1 * (V0 - vth + v) ** 2 / 2 * 1e6, color=COB, lw=2, label=T('tam (kare yasası)', 'exact (square law)'))
    ax.plot(t, (i0 + gm * v) * 1e6, color=ACC, lw=1.6, ls='--', label='$I_{D0} + g_m v_{mic}$')
    ax.axhline(i0 * 1e6, color=GRY, lw=.8, ls=':'); ax.set_xticks([]); ax.set_xlabel(T('zaman', 'time')); ax.set_ylabel('$I_D$ (µA)'); clean(ax); ax.grid(alpha=.25)
    ax.set_title(DEC(f'$V_m$ = {vm * 1000:.0f} mV, $V_m/V_{{ov}}$ = {vm / .4:.2f}'), fontsize=10)
axs[0].legend(fontsize=8.5, frameon=False, loc='lower left')
fig.suptitle(DEC(T('$V_0$ = 0.9 V, $I_{D0}$ = 80 µA, $g_m$ = 0.4 mS', '$V_0$ = 0.9 V, $I_{D0}$ = 80 µA, $g_m$ = 0.4 mS')), fontsize=9.5)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-33-kucuk-buyuk{SUF}.svg"))

# 6) Ayrıştırma: kutuplama + küçük sinyal modeli
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
def amp(x0, mic=True, bat=True, ttl=''):
    M = Fet(d, (x0 + 1.6, 1.6)); ys = M.source[1] - .5
    d.add(elm.Line().at(M.gate).left(.9))
    if bat and mic:
        d.add(elm.Battery().down(1.1).reverse().label('$V_0$', loc='top')); d.add(elm.SourceSin().down().toy(ys).label('mic', loc='top', color=ACC).color(ACC))
    else:
        d.add(elm.Battery().down().toy(ys).reverse().label('$V_0$', loc='top'))
    d.add(elm.Line().right().tox(M.source[0])); d.add(elm.Line().up().toy(M.source[1]))
    d.add(elm.Line().at((M.source[0], ys)).right(1.4)); xr = M.source[0] + 1.4
    d.add(elm.Line().at(M.drain).up(.5)); d.add(elm.Line().right().tox(xr)); d.add(elm.Battery().down().toy(ys).reverse().label('$V_1$', loc='bottom'))
    L(d, (M.drain[0] - .2, M.drain[1] + .3), '$I_D$' if mic else '$I_{D0}$', halign='right', color=COB)
    L(d, (x0 + 1.4, ys - 1.9), ttl, fontsize=10, color=GRY)
amp(0, ttl=T('tüm devre', 'full circuit'))
L(d, (5.2, .6), '=', fontsize=22)
amp(6.2, mic=False, ttl=T('kutuplama (büyük sinyal)', 'bias (large signal)'))
L(d, (11.4, .6), '+', fontsize=22)
x0 = 12.6; top = 2.2; bot = -1.2
d.add(elm.SourceSin().at((x0, bot)).up().toy(top).label('$v_{mic}$', loc='bottom', color=ACC).color(ACC))
d.add(elm.Line().right(.8)); d.add(elm.Dot(open=True)); L(d, (x0 + .8, top + .4), 'G')
d.add(elm.Line().at((x0, bot)).right(3.2)); d.add(elm.Dot()); L(d, (x0 + 1.9, bot - .4), 'S')
d.add(elm.SourceControlledI().at((x0 + 3.2, bot)).up().toy(top).label('$g_m v_{gs}$', loc='bottom', color=COB).color(COB))
d.add(elm.Line().left(.8)); d.add(elm.Dot(open=True)); L(d, (x0 + 2.4, top + .4), 'D')
L(d, (x0 + 1.6, bot - 1.9), T('küçük sinyal modeli', 'small-signal model'), fontsize=10, color=GRY)
save_sd(d, str(OUT / f"e1-33-ayristirma{SUF}.svg"))
