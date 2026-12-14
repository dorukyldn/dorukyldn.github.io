"""E1-26 şekilleri: ortak bazlı (CB) kat, küçük sinyal eşdeğeri, anten–LNA uyumu, terslememe, CE→CB kaskat, CB kutuplaması ve akım bölünmesi, tasarım örneği, R_E seçiminin ödünleşimi."""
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
VT = .026
def cb(d, x, y, flip_lbl=False):
    """Bazı sağda, emetörü aşağıda CB transistörü (theta 0, ama giriş emetörden)."""
    return d.add(elm.BjtNpn(circle=False).theta(0).at((x, y)).anchor('base'))

# 1) CB katı
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
Q = cb(d, 2.0, 2.4)
d.add(elm.Line().at(Q.base).left(.6)); d.add(elm.Battery().down().reverse().toy(0).label('$V_0$', loc='top')); d.add(elm.Ground())
d.add(elm.Line().at(Q.emitter).down(.6)); d.add(elm.Line().right(1.4)); d.add(elm.Dot(open=True)); L(d, (Q.emitter[0] + 1.7, Q.emitter[1] - .6), '$v_{in}$', halign='left', color=COB)
d.add(elm.Resistor().at(Q.collector).up(1.8).label('$R_C$', loc='top'))
d.add(elm.Line().left(.6)); d.add(elm.Line().right(1.2)); L(d, (Q.collector[0] + .9, Q.collector[1] + 2.15), '$V_{CC}$')
d.add(elm.Line().at(Q.collector).right(1.4)); d.add(elm.Dot(open=True)); L(d, (Q.collector[0] + 1.7, Q.collector[1]), '$v_{out}$', halign='left', color=ACC)
save_sd(d, str(OUT / f"e1-26-cb{SUF}.svg"))

# 2) Küçük sinyal
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
d.add(elm.SourceSin().at((0, 0)).up(3).label('$v_{in}$', loc='top'))
lx = d.add(elm.Line().right(2.0)); d.add(elm.CurrentLabel(top=True, ofst=.25, length=.6).at(lx).label('$i_{in}$'))
d.add(elm.Dot()); L(d, (2.0, 3.35), 'E')
d.add(elm.Resistor().at((2.0, 3)).down(3).label('$r_\\pi$', loc='top')); L(d, (2.35, 2.55), '−'); L(d, (2.4, 1.5), '$v_\\pi$', halign='left'); L(d, (2.35, .45), '+')
L(d, (2.0, -.45), T('B (AC toprak)', 'B (AC ground)'), fontsize=10, color=GRY)
d.add(elm.SourceControlledI().at((4.2, 3)).up(3).label('$g_m v_\\pi$', loc='bottom', ofst=.15).reverse()) if False else None
d.add(elm.Line().at((2.0, 3)).right(2.2)); s = d.add(elm.SourceControlledI().at((4.2, 6.0)).down(3).label('$g_m v_\\pi$', loc='bottom', ofst=.15))
d.add(elm.Dot().at((4.2, 6.0))); L(d, (4.2, 6.35), 'C')
d.add(elm.Line().at((4.2, 6.0)).right(1.8)); d.add(elm.Resistor().down(6.0).label('$R_C$', loc='bottom'))
d.add(elm.Line().at((4.2, 6.0)).up(.6)); d.add(elm.Dot(open=True)); L(d, (4.55, 6.65), '$v_{out}$', halign='left')
d.add(elm.Line().at((0, 0)).right(6.0))
save_sd(d, str(OUT / f"e1-26-ks{SUF}.svg"))

# 3) Anten–LNA uyumu
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
d.add(elm.Antenna().at((0, 3.0)))
d.add(elm.Line().at((0, 3.0)).down(.2)) if False else None
d.add(elm.Arrow().at((.9, 2.2)).right(1.0))
d.add(elm.SourceSin().at((2.6, 0)).up(2.4).label('$v_{ant}$', loc='top'))
d.add(elm.Resistor().right(2.2).label('$R_{ant}$ ≈ 50 Ω', loc='top')); d.add(elm.Dot(open=True))
d.add(elm.Resistor().down(2.4).label('$R_{in} = 1/g_m$', loc='bottom', color=ACC).color(ACC))
d.add(elm.Line().left(2.2))
L(d, (5.7, 2.9), 'LNA (CB)', color=ACC, halign='left', fontsize=11)
L(d, (5.2, -.6), T('uyum: $1/g_m = R_{ant}$ ⇒ $I_C$ ≈ 0,52 mA', 'match: $1/g_m = R_{ant}$ ⇒ $I_C$ ≈ 0.52 mA'), fontsize=10.5, color=GRY)
save_sd(d, str(OUT / f"e1-26-anten{SUF}.svg"))

# 4) Terslememe: dalga biçimleri
t = np.linspace(0, 2, 400); s = np.sin(2 * np.pi * t)
fig, axs = plt.subplots(1, 3, figsize=(7.8, 2.5))
for ax, y, ttl, c in ((axs[0], s, T('$v_E$ (giriş)', '$v_E$ (input)'), COB), (axs[1], -s, '$i_C$', GRY), (axs[2], s, T('$v_C$ (çıkış)', '$v_C$ (output)'), ACC)):
    ax.plot(t, y, color=c, lw=2); ax.axhline(0, color=GRY, ls='--', lw=.8); ax.set_title(ttl, fontsize=10.5); ax.set_xticks([]); ax.set_yticks([]); clean(ax)
axs[0].text(.25, 1.15, T('E ↑', 'E ↑'), ha='center', fontsize=9, color=COB)
axs[1].text(.25, -1.35, T('$V_{BE}$ ↓ ⇒ $I_C$ ↓', '$V_{BE}$ ↓ ⇒ $I_C$ ↓'), ha='center', fontsize=9)
axs[2].text(.25, 1.15, '$V_{CC} - R_C I_C$ ↑', ha='center', fontsize=9, color=ACC)
for ax in axs: ax.set_ylim(-1.6, 1.5)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-26-ters{SUF}.svg"))

# 5) CE → CB kaskat
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
Q1 = d.add(elm.BjtNpn(circle=False).theta(0).at((1.5, 0.8)).anchor('base')); L(d, (Q1.base[0] + 1.25, Q1.base[1] - .1), '$Q_1$', halign='left')
d.add(elm.Ground().at(Q1.emitter)); d.add(elm.Line().at(Q1.base).left(.8)); d.add(elm.Dot(open=True)); L(d, (Q1.base[0] - 1.05, Q1.base[1]), '$v_{in}$', halign='right')
d.add(elm.Line().at(Q1.collector).up(.4)); d.add(elm.Dot()); xx, yx = Q1.collector[0], Q1.collector[1] + .4; L(d, (xx - .35, yx + .1), 'X', halign='right')
d.add(elm.Resistor().at((xx, yx)).up(2.6).label('$R_{C1}$', loc='top')); yt = yx + 2.6
d.add(elm.Line().at((xx, yx)).right(2.8))
Q2 = d.add(elm.BjtNpn(circle=False).theta(0).anchor('emitter').at((xx + 2.8, yx))); L(d, (Q2.base[0] + 1.3, Q2.base[1] - .3), '$Q_2$', halign='left')
d.add(elm.Line().at(Q2.base).left(.0)) if False else None
d.add(elm.Line().at(Q2.base).down(.0)) if False else None
d.add(elm.Line().at(Q2.base).left(.7)); d.add(elm.Dot(open=True)); L(d, (Q2.base[0] - .7, Q2.base[1] + .45), T('$V_b$ (sabit)', '$V_b$ (fixed)'), fontsize=10)
d.add(elm.Resistor().at(Q2.collector).up(yt - Q2.collector[1]).label('$R_{C2}$', loc='bottom'))
d.add(elm.Line().at((xx - .5, yt)).to((Q2.collector[0] + .5, yt))); L(d, ((xx + Q2.collector[0]) / 2, yt + .35), '$V_{CC}$')
d.add(elm.Line().at(Q2.collector).right(.9)); d.add(elm.Dot(open=True)); L(d, (Q2.collector[0] + 1.2, Q2.collector[1]), '$v_{out}$', halign='left')
d.add(elm.Arrow().at((xx + 2.0, yx - 1.0)).to((xx + 2.6, yx - .1)).color(ACC)); L(d, (xx + 2.0, yx - 1.35), '$1/g_{m2}$', color=ACC)
save_sd(d, str(OUT / f"e1-26-ce-cb{SUF}.svg"))

# 6) CB kutuplaması + anten, akım bölünmesi
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
Q = d.add(elm.BjtNpn(circle=False).theta(0).at((3.0, 2.6)).anchor('base'))
d.add(elm.Line().at(Q.base).left(.8)); d.add(elm.Dot()); xb, yb = Q.base[0] - .8, Q.base[1]
d.add(elm.Resistor().at((xb, yb)).up(2.0).label('$R_1$', loc='top')); yt = yb + 2.0
d.add(elm.Resistor().at((xb, yb)).down(1.6).label('$R_2$', loc='top')); d.add(elm.Ground())
d.add(elm.Resistor().at(Q.collector).up(yt - Q.collector[1]).label('$R_C$', loc='bottom'))
d.add(elm.Line().at((xb, yt)).to((Q.collector[0] + .6, yt))); L(d, ((xb + Q.collector[0]) / 2, yt + .35), '$V_{CC}$')
d.add(elm.Line().at(Q.emitter).down(.5)); d.add(elm.Dot()); xe, ye = Q.emitter[0], Q.emitter[1] - .5
re = d.add(elm.Resistor().at((xe, ye)).down(1.8).label('$R_E$', loc='top', color=ACC).color(ACC)); d.add(elm.Ground())
li = d.add(elm.Line().at((xe, ye)).right(2.0)); d.add(elm.CurrentLabel(top=True, reverse=True, ofst=.25, length=.6).at(li).label('$I_{ant}$', color=COB))
d.add(elm.Resistor().down(.9).label('$R_{ant}$', loc='bottom', color=COB).color(COB)); d.add(elm.SourceSin().down(.9).label('$v_{ant}$', loc='bottom', color=COB).color(COB)); d.add(elm.Ground())
L(d, (xe - .2, ye - 3.0), T('transistöre giden: $I_1 = I_{ant}\\,R_E/(R_E + 1/g_m)$', 'into transistor: $I_1 = I_{ant}\\,R_E/(R_E + 1/g_m)$'), color=GRN, fontsize=11)
save_sd(d, str(OUT / f"e1-26-bias{SUF}.svg"))

# 7) Tasarım örneği
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=2)
Q = d.add(elm.BjtNpn(circle=False).theta(0).at((3.0, 2.6)).anchor('base'))
d.add(elm.Line().at(Q.base).left(.8)); d.add(elm.Dot()); xb, yb = Q.base[0] - .8, Q.base[1]
d.add(elm.Resistor().at((xb, yb)).up(2.2).label(DEC('$R_1$ = 4.4 kΩ'), loc='top')); yt = yb + 2.2
d.add(elm.Resistor().at((xb, yb)).down(2.2).label(DEC('$R_2$ = 10.6 kΩ'), loc='top')); d.add(elm.Ground())
d.add(elm.Resistor().at(Q.collector).up(yt - Q.collector[1]).label('$R_C$ = 440 Ω', loc='bottom'))
d.add(elm.Line().at((xb, yt)).to((Q.collector[0] + .6, yt))); L(d, ((xb + Q.collector[0]) / 2, yt + .35), DEC('$V_{CC}$ = 1.5 V'))
d.add(elm.Resistor().at(Q.emitter).down(1.4).label('$R_E$ = 260 Ω', loc='bottom', color=ACC).color(ACC)); d.add(elm.Ground())
L(d, (xb - .25, yb + .35), DEC('1.06 V'), color=GRN, halign='right', fontsize=10)
L(d, (Q.emitter[0] - .3, Q.emitter[1] - .3), DEC('0.26 V'), color=GRN, halign='right', fontsize=10)
L(d, (Q.collector[0] + .3, Q.collector[1] + .1), DEC('1.06 V'), color=GRN, halign='left', fontsize=10)
save_sd(d, str(OUT / f"e1-26-tasarim{SUF}.svg"))

# 8) R_E seçiminin ödünleşimi
k = np.linspace(1, 26, 300)
RC = (1.5 - .8 - k * VT) / 1e-3; trans = RC * k / (k + 1)
fig, ax = plt.subplots(figsize=(6.4, 3.0))
ax.plot(k, RC / 26, color='black', lw=2, label=T('$g_m R_C$ (emetörden kazanç)', '$g_m R_C$ (gain from emitter)'))
ax.plot(k, trans / 26, color=ACC, lw=2, label=T('$g_m R_C \\cdot R_E/(R_E + 1/g_m)$ (bölünme dahil)', '$g_m R_C \\cdot R_E/(R_E + 1/g_m)$ (incl. split)'))
for kk, c in ((10, COB), (20, GRY)):
    rc = (1.5 - .8 - kk * VT) / 1e-3; ax.plot(kk, rc / 26, 'o', color=c); ax.text(kk + .4, rc / 26 + .8, f'$R_E$ = {kk * 26} Ω, $R_C$ = {rc:.0f} Ω', fontsize=9, color=c)
ax.set_xlabel('$g_m R_E$'); ax.set_ylabel(T('kazanç', 'gain')); ax.set_ylim(0, 27); ax.grid(alpha=.25); ax.legend(fontsize=9, frameon=False, loc='upper right'); clean(ax)
save_mpl(fig, str(OUT / f"e1-26-re{SUF}.svg"))
