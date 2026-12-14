"""E1-41 şekilleri: kaynak izleyici ve küçük sinyal modeli, Thevenin eşdeğeri, çıkış empedansı, tampon olarak kullanım, SF + CG kademesi, kapı kutuplaması, kuvars saat blok diyagramı, üç temel kat, yük taraması."""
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
def sf(d, xy, rs='$R_S$', top=1.0, h=1.6, sin=True, lbl='$V_0$'):
    M = Fet(d, xy); inp(d, M, sin=sin, lbl=lbl) if lbl else None
    d.add(elm.Line().at(M.drain).up(top)); rail(d, M.drain[0] - .5, M.drain[0] + .5, M.drain[1] + top)
    if rs: d.add(elm.Resistor().at(M.source).down(h).label(rs, loc='bottom', color=COB).color(COB)); d.add(elm.Ground())
    return M

# 1) SF ve küçük sinyal modeli
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
M = sf(d, (2.0, 0)); outp(d, (M.source[0], M.source[1] - .3))
L(d, (6.2, 0), '⇒', fontsize=16)
x0 = 7.4; yt = 1.4; ym = -.6; yb = -2.6
d.add(elm.SourceSin().at((x0, yb)).up().toy(yt).label('$v_{in}$', loc='top', color=ACC).color(ACC)); d.add(elm.Line().right(1.0))
d.add(elm.Gap().down().toy(ym).label(['+', '$v_1$', '−'], loc='bottom')); d.add(elm.Line().right(1.4)); d.add(elm.Dot())
d.add(elm.SourceControlledI().at((x0 + 2.4, yt)).down().toy(ym).label('$g_m v_1$', loc='bottom', color=COB).color(COB))
d.add(elm.Line().at((x0 + 2.4, yt)).up(.4)); d.add(elm.Ground().at((x0 + 2.4, yt + .4)).flip()) if False else None
L(d, (x0 + 2.4, yt + .35), T('D (AC 0)', 'D (AC 0)'))
d.add(elm.Resistor().at((x0 + 2.4, ym)).down().toy(yb).label('$R_S$', loc='bottom', color=COB).color(COB))
d.add(elm.Line().at((x0, yb)).tox(x0 + 2.4)); d.add(elm.Ground().at((x0 + 1.2, yb)))
d.add(elm.Line().at((x0 + 2.4, ym)).right(1.0)); d.add(elm.Dot(open=True)); L(d, (x0 + 3.6, ym), '$v_{out}$', halign='left')
L(d, (6.0, yb - 1.3), '$v_{in} = v_1 + v_{out}$,  $g_m v_1 = v_{out}/R_S$  ⇒  $A_v = R_S/(R_S + 1/g_m) < 1$', fontsize=13)
save_sd(d, str(OUT / f"e1-41-sf{SUF}.svg"))

# 2) Thevenin eşdeğeri
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
d.add(elm.SourceSin().at((0, -1.4)).up(2.8).label('$v_{in}$', loc='top', color=ACC).color(ACC))
d.add(elm.Line().right(.6)); d.add(elm.Resistor().right(1.8).label('$R_{Th} = 1/g_m$', loc='bottom', color=COB).color(COB)); d.add(elm.Line().right(.8)); d.add(elm.Dot())
d.add(elm.Resistor().down(2.8).label('$R_S$', loc='bottom', color=COB).color(COB)); d.add(elm.Line().left(3.2)); d.add(elm.Ground().at((1.6, -1.4)))
d.add(elm.Line().at((3.2, 1.4)).right(1.0)); d.add(elm.Dot(open=True)); L(d, (4.4, 1.4), '$v_{out}$', halign='left')
d.add(elm.EncircleBox([], padx=0).at((0, 0))) if False else None
for (a, b) in [((-1.0, 2.0), (2.7, 2.0)), ((2.7, 2.0), (2.7, -2.0)), ((2.7, -2.0), (-1.0, -2.0)), ((-1.0, -2.0), (-1.0, 2.0))]:
    d.add(elm.Line().at(a).to(b).linestyle('--').color(GRY))
L(d, (.85, -2.5), T('transistör + $v_{in}$ (Thevenin)', 'transistor + $v_{in}$ (Thevenin)'), color=GRY, fontsize=10)
L(d, (6.0, 1.0), T('$V_{Th}$: açık devrede $g_m v_1$ = 0 ⇒ $v_1$ = 0 ⇒ $V_{Th} = v_{in}$', '$V_{Th}$: open circuit, $g_m v_1$ = 0 ⇒ $v_1$ = 0 ⇒ $V_{Th} = v_{in}$'), halign='left', fontsize=11)
L(d, (6.0, 0), T('$R_{Th}$: kapı ve savak AC 0 ⇒ diyot bağlı ⇒ $1/g_m$', '$R_{Th}$: gate and drain at AC 0 ⇒ diode-connected ⇒ $1/g_m$'), halign='left', fontsize=11)
L(d, (6.0, -1.0), '$v_{out}/v_{in} = R_S/(R_S + 1/g_m)$', halign='left', fontsize=13)
save_sd(d, str(OUT / f"e1-41-thevenin{SUF}.svg"))

# 3) Çıkış empedansı
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
yt = 1.2; yb = -1.2
for i, (t, c) in enumerate([('$1/g_m$', COB), ('$r_o$', None), ('$R_S$', COB)]):
    r = elm.Resistor().at((i * 1.8, yt)).down().toy(yb).label(t, loc='bottom')
    d.add(r.color(c) if c else r)
d.add(elm.Line().at((0, yt)).tox(5.4)); d.add(elm.Line().at((0, yb)).tox(5.4)); d.add(elm.Ground().at((1.8, yb)))
d.add(elm.SourceV().at((5.4, yt)).down().reverse().toy(yb).label('$v_X$', loc='bottom', color=ACC).color(ACC))
L(d, (0, yt + .4), T('kaynaktan yukarı (kapı AC 0)', 'into the source (gate at AC 0)'), color=GRY, fontsize=10, halign='left')
L(d, (2.6, yb - 1.1), '$R_{out} = (1/g_m) \\parallel r_o \\parallel R_S$,   $R_{in} = \\infty$', fontsize=13)
save_sd(d, str(OUT / f"e1-41-rout{SUF}.svg"))

# 4) Tampon: CS doğrudan antende ve SF ile
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
M = Fet(d, (2.0, 0)); inp(d, M); d.add(elm.Ground().at(M.source))
d.add(elm.Resistor().at(M.drain).up(1.6).label('500 Ω', loc='bottom')); rail(d, M.drain[0] - .5, M.drain[0] + .5, M.drain[1] + 1.6)
N = (M.drain[0], M.drain[1] + .4); d.add(elm.Line().at(N).right(1.4)); d.add(elm.Resistor().down(2.0).label(T('anten\n50 Ω', 'antenna\n50 Ω'), loc='bottom', color=ACC).color(ACC)); d.add(elm.Ground())
L(d, (2.6, -3.4), T('$A_v = -(500 \\parallel 50)/40$ ≈ −1,14', '$A_v = -(500 \\parallel 50)/40$ ≈ −1.14'), fontsize=12, color=ACC)
M1 = Fet(d, (8.6, 0)); inp(d, M1); d.add(elm.Ground().at(M1.source))
ytop = M1.drain[1] + 2.4
d.add(elm.Resistor().at(M1.drain).up().toy(ytop).label('500 Ω', loc='bottom'))
X = (M1.drain[0], M1.drain[1] + .4); d.add(elm.Dot().at(X)); L(d, (X[0] - .15, X[1] + .3), '$X$', halign='right')
M2 = Fet(d, (X[0] + 1.4, X[1])); d.add(elm.Line().at(X).tox(M2.gate[0])); d.add(elm.Line().at(M2.drain).toy(ytop)); rail(d, M1.drain[0] - .5, M2.drain[0] + .5, ytop)
d.add(elm.Resistor().at(M2.source).down(2.0).label(T('anten\n50 Ω', 'antenna\n50 Ω'), loc='bottom', color=ACC).color(ACC)); d.add(elm.Ground())
L(d, (M1.source[0] + .3, M1.source[1] + .5), '$M_1$', halign='left'); L(d, (M2.source[0] + .3, M2.source[1] + .5), '$M_2$', halign='left')
L(d, (9.6, -3.4), DEC('$A_v = -12.5 \\cdot 50/(50 + 40)$ ≈ −6.9'), fontsize=12, color=COB)
L(d, (6.0, -4.3), T('$g_{m1} = g_{m2}$ = 1/40 Ω, λ = 0; antensiz kazanç −12,5', '$g_{m1} = g_{m2}$ = 1/40 Ω, λ = 0; gain without the antenna −12.5'), fontsize=11, color=GRY)
save_sd(d, str(OUT / f"e1-41-tampon{SUF}.svg"))

# 5) SF + CG kademesi
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
M1 = sf(d, (2.0, 0), h=2.0); X = (M1.source[0], M1.source[1] - .5); d.add(elm.Dot().at(X)); L(d, (X[0] - .25, X[1] + .3), '$X$', halign='right')
M2 = Fet(d, (X[0] + 2.6, X[1] + 1.2)); d.add(elm.Line().at(X).tox(M2.source[0])); d.add(elm.Line().toy(M2.source[1]))
d.add(elm.Line().at(M2.gate).left(.5)); d.add(elm.Dot(open=True)); L(d, (M2.gate[0] - .65, M2.gate[1]), '$V_b$', halign='right')
d.add(elm.Resistor().at(M2.drain).up(1.6).label('$R_D$', loc='bottom')); rail(d, M2.drain[0] - .5, M2.drain[0] + .5, M2.drain[1] + 1.6); outp(d, (M2.drain[0], M2.drain[1] + .3))
L(d, (M1.drain[0] + .3, M1.drain[1] - .5), '$M_1$', halign='left'); L(d, (M2.source[0] + .3, M2.source[1] + .5), '$M_2$', halign='left')
L(d, (X[0] + .9, X[1] + .35), '→ $1/g_{m2}$', color=COB, halign='left', fontsize=11)
L(d, (4.2, -4.6), '$v_{out}/v_{in} = \\{(R_S \\parallel 1/g_{m2})/[(R_S \\parallel 1/g_{m2}) + 1/g_{m1}]\\}\\cdot g_{m2} R_D$', fontsize=13)
save_sd(d, str(OUT / f"e1-41-sf-cg{SUF}.svg"))

# 6) Kapı kutuplaması: V_DD'ye kısa devre ve R_G
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
for i, rg in enumerate((False, True)):
    ox = i * 7.0; M = sf(d, (ox + 3.2, 0), lbl=None, top=1.4); outp(d, (M.source[0], M.source[1] - .3), l=.7)
    yt = M.drain[1] + 1.4; G = (M.gate[0] - 1.0, M.gate[1]); d.add(elm.Line().at(M.gate).tox(G[0])); d.add(elm.Dot().at(G))
    if rg: d.add(elm.Resistor().at(G).up().toy(yt).label('$R_G$', loc='top', color=COB).color(COB))
    else: d.add(elm.Line().at(G).toy(yt).color(ACC))
    d.add(elm.Line().at((G[0], yt)).tox(M.drain[0]).linewidth(3))
    d.add(elm.Resistor().at(G).left(1.4).label('$R_{mic}$', loc='top', color=ACC).color(ACC)); d.add(elm.SourceSin().down(1.6).label('$v_{mic}$', loc='top', color=ACC).color(ACC)); d.add(elm.Ground())
    if rg: L(d, (ox + 2.4, -3.4), T('DC: $V_G = V_{DD}$; sinyal $R_G$ ile zayıflamaz', 'DC: $V_G = V_{DD}$; $R_G$ barely attenuates the signal'), color=COB, fontsize=11)
    else: L(d, (ox + 2.4, -3.4), T('kapı AC toprağa kısa devre: sinyal yok', 'gate shorted to AC ground: no signal'), color=ACC, fontsize=11)
save_sd(d, str(OUT / f"e1-41-kutuplama{SUF}.svg"))

# 7) Kuvars saat
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=2)
o = d.add(dsp.Oscillator().at((0, 0)).anchor('W').label(T('kristal\nosilatör', 'crystal\noscillator'), loc='bottom'))
L(d, (o.W[0] + .6, 1.1), '$2^{15}$ Hz ≈ 32,8 kHz' if LANG == 'tr' else '$2^{15}$ Hz ≈ 32.8 kHz', fontsize=10, color=ACC)
d.add(elm.Line().at(o.E).right(.5)); b1 = d.add(dsp.Box(w=1.6, h=1.0).anchor('W').label('÷ $2^{15}$'))
d.add(elm.Line().at(b1.E).right(1.2)); L(d, (b1.E[0] + .6, .4), '1 Hz', fontsize=10)
b2 = d.add(dsp.Box(w=1.4, h=1.0).anchor('W').label('÷ 60'))
d.add(elm.Line().at(b2.E).right(1.2)); L(d, (b2.E[0] + .6, .4), T('1/dk', '1/min'), fontsize=10)
b3 = d.add(dsp.Box(w=1.4, h=1.0).anchor('W').label('÷ 60')); d.add(elm.Line().at(b3.E).right(.5)); L(d, (b3.E[0] + .7, 0), T('saat', 'hour'), halign='left', fontsize=11)
d.add(elm.Line().at((b1.E[0] + .6, 0)).down(1.2)); c = d.add(dsp.Box(w=2.4, h=.9).anchor('N').label(T('bobin → saniye\nibresi dişlisi', 'coil → second-hand\ngear')))
L(d, (4.6, -3.0), T('doğruluk: yılda 1 dk ⇒ ≈ 2 ppm; CMOS sayaçlar → pil yıllarca dayanır', 'accuracy: 1 min per year ⇒ ≈ 2 ppm; CMOS counters → the battery lasts years'), fontsize=10, color=GRY)
save_sd(d, str(OUT / f"e1-41-saat{SUF}.svg"))

# 8) Üç temel kat
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
for i, (name, kind) in enumerate([('CS', 'cs'), ('CG', 'cg'), ('SF', 'sf')]):
    ox = i * 4.4; M = Fet(d, (ox + 1.6, 0)); top = M.drain[1] + 1.4
    if kind == 'sf':
        d.add(elm.Line().at(M.drain).toy(top)); d.add(elm.Resistor().at(M.source).down(1.4).label('$R_S$', loc='bottom')); d.add(elm.Ground())
        d.add(elm.Line().at(M.gate).left(.6)); d.add(elm.Dot(open=True)); L(d, (M.gate[0] - .75, M.gate[1]), T('giriş', 'in'), halign='right', color=ACC)
        outp(d, (M.source[0], M.source[1] - .4), T('çıkış', 'out'), l=.6)
    else:
        d.add(elm.Resistor().at(M.drain).up().toy(top).label('$R_D$', loc='bottom')); outp(d, (M.drain[0], M.drain[1] + .3), T('çıkış', 'out'), l=.6)
        d.add(elm.Line().at(M.gate).left(.6)); d.add(elm.Dot(open=True))
        if kind == 'cs':
            L(d, (M.gate[0] - .75, M.gate[1]), T('giriş', 'in'), halign='right', color=ACC); d.add(elm.Ground().at(M.source))
        else:
            L(d, (M.gate[0] - .75, M.gate[1]), '$V_b$', halign='right'); d.add(elm.Line().at(M.source).down(.4)); d.add(elm.Dot(open=True)); L(d, (M.source[0] - .2, M.source[1] - .4), T('giriş', 'in'), halign='right', color=ACC)
    rail(d, M.drain[0] - .5, M.drain[0] + .5, top, '')
    L(d, (ox + 1.6, -2.8), name, fontsize=14)
save_sd(d, str(OUT / f"e1-41-uc-kat{SUF}.svg"))

# 9) Yük taraması: CS doğrudan ve SF ile
RL = np.logspace(1, 4, 300); gm = 1 / 40; RD = 500
direct = gm * (RD * RL / (RD + RL)); buf = gm * RD * RL / (RL + 1 / gm)
fig, ax = plt.subplots(figsize=(6.2, 3.2))
ax.semilogx(RL, direct, color=ACC, lw=2, label=T('CS doğrudan yükte', 'CS driving the load directly'))
ax.semilogx(RL, buf, color=COB, lw=2, label=T('CS + kaynak izleyici', 'CS + source follower'))
ax.axhline(12.5, color=GRY, lw=.8, ls=':'); ax.text(12, 12.9, T('yüksüz: 12,5', 'unloaded: 12.5'), color=GRY, fontsize=9)
ax.axvline(50, color=GRY, lw=.8, ls=':'); ax.text(52, 1, '50 Ω', color=GRY, fontsize=9)
ax.set_xlabel(T('yük direnci $R_L$ (Ω)', 'load resistance $R_L$ (Ω)')); ax.set_ylabel('$|A_v|$'); ax.set_ylim(0, 14); ax.grid(alpha=.25, which='both'); clean(ax); ax.legend(fontsize=8.5, frameon=False, loc='center right')
ax.set_title(T('$R_D$ = 500 Ω, $g_{m1} = g_{m2}$ = 1/40 Ω', '$R_D$ = 500 Ω, $g_{m1} = g_{m2}$ = 1/40 Ω'), fontsize=9)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-41-yuk{SUF}.svg"))
for r in (10, 50, 200, 1000): i = np.argmin(abs(RL - r)); print(r, round(direct[i], 2), round(buf[i], 2))
