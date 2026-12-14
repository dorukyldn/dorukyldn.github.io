"""E1-17 şekilleri: süperpozisyon (DC + sinyal), küçük sinyal modeli, direnç ve BJT eğimleri, DC kaynakların küçük sinyalde karşılığı, örnek eşdeğer devreler, Early etkisi (fizik ve I-V)."""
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
GRN = '#1f9e5a'; GRY = '#9a9a9a'; IS = 5e-16; VT = .026
ic = lambda v: IS * np.exp(v / VT)
def clean(ax):
    for s in ('top', 'right'): ax.spines[s].set_visible(False)

def bjt_devre(d, x0, mic=True, bat=True, Re=False, Rc=False, lbl_ic=None):
    Q = d.add(elm.BjtNpn(circle=False).theta(0).at((x0 + 2.4, 2.6)).anchor('base'))
    d.add(elm.Line().at(Q.base).left(1.2))
    if mic and bat:
        d.add(elm.SourceSin().down(1.2).label('$v_{in}$', loc='top'))
        d.add(elm.Battery().down().reverse().toy(0).label('$V_0$', loc='top'))
    elif mic:
        d.add(elm.SourceSin().down().toy(0).label('$v_{in}$', loc='top'))
    else:
        d.add(elm.Battery().down().reverse().toy(0).label('$V_0$', loc='top'))
    if Re: d.add(elm.Resistor().at(Q.emitter).down().toy(0).label('$R_1$', loc='bottom'))
    else: d.add(elm.Line().at(Q.emitter).toy(0))
    d.add(elm.Line().at((x0 + 1.2, 0)).right(Q.emitter[0] - x0 - 1.2 + 2.0))
    lc = d.add(elm.Line().at(Q.collector).up(.9))
    if Rc:
        d.add(elm.Line().right(2.0 - (Q.collector[0] - Q.emitter[0])))
        d.add(elm.Resistor().down(1.6).label('$R_1$', loc='bottom'))
        d.add(elm.Battery().down().reverse().toy(0).label('$V_1$', loc='bottom'))
    else:
        d.add(elm.Line().right(2.0 - (Q.collector[0] - Q.emitter[0])))
        d.add(elm.Battery().down().reverse().toy(0).label('$V_{CE}$', loc='bottom'))
    if lbl_ic: d.add(elm.CurrentLabel(top=False, reverse=True, ofst=.25, length=.6).at(lc).label(lbl_ic))
    return Q

def ks_model(d, x0, y0=0, vin=True, Re=False, Rc=False, h=3.4):
    """Küçük sinyal eşdeğeri: B düğümü (x0+1.6, h), r_pi aşağı E'ye, g_m v_pi kaynağı C'den E'ye."""
    xb, xe = x0 + 1.6, x0 + 3.4
    yE = 1.4 if Re else 0
    if vin:
        d.add(elm.SourceSin().at((x0, 0)).up(h).label('$v_{in}$', loc='top'))
        d.add(elm.Line().right(xb - x0))
    d.add(elm.Dot().at((xb, h))); d.add(elm.Label().at((xb, h + .35)).label('B'))
    d.add(elm.Resistor().at((xb, h)).down(h - yE).label('$r_\\pi$', loc='top'))
    d.add(elm.Label().at((xb + .4, h - .45)).label('+')); d.add(elm.Label().at((xb + .35, (h + yE) / 2)).label('$v_\\pi$', halign='left'))
    d.add(elm.Label().at((xb + .4, yE + .45)).label('−'))
    d.add(elm.Line().at((xb, yE)).right(xe - xb)); d.add(elm.Dot().at((xe, yE)))
    d.add(elm.Label().at((xe + .3, yE + .25)).label('E'))
    d.add(elm.SourceControlledI().at((xe, h + .6)).down(h + .6 - yE).label('$g_m v_\\pi$', loc='bottom', ofst=.15))
    d.add(elm.Dot().at((xe, h + .6))); d.add(elm.Label().at((xe - .35, h + .8)).label('C'))
    if Re: d.add(elm.Resistor().at((xe, yE)).down(yE).label('$R_1$', loc='bottom'))
    d.add(elm.Line().at((x0, 0)).right(xe + 1.8 - x0))
    d.add(elm.Line().at((xe, h + .6)).up(.5)); d.add(elm.Line().right(1.8))
    if Rc: d.add(elm.Resistor().down().toy(0).label('$R_1$', loc='bottom'))
    else: d.add(elm.Line().down().toy(0).label(T('$V_{CE}$\n→ kısa', '$V_{CE}$\n→ short'), loc='bottom', fontsize=10))

# 1) Süperpozisyon
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
bjt_devre(d, 0, lbl_ic='$I_{C0} + g_m v_{in}$')
d += elm.Label().at((5.3, 2.0)).label('=', fontsize=22)
bjt_devre(d, 5.7, mic=False, lbl_ic='$I_{C0}$')
d += elm.Label().at((11.0, 2.0)).label('+', fontsize=22)
bjt_devre(d, 11.4, bat=False, lbl_ic='$g_m v_{in}$')
d += elm.Label().at((2.4, -1.0)).label(T('gerçek devre', 'actual circuit'), fontsize=11)
d += elm.Label().at((8.1, -1.0)).label(T('yalnız DC (kutuplama)', 'DC only (bias)'), fontsize=11, color=COB)
d += elm.Label().at((13.8, -1.0)).label(T('yalnız sinyal', 'signal only'), fontsize=11, color=ACC)
save_sd(d, str(OUT / f"e1-17-ust-uste{SUF}.svg"))

# 2) Küçük sinyal modeli
d = schemdraw.Drawing(show=False); d.config(fontsize=13, unit=2.5)
d += elm.Dot(open=True).at((0, 2.4)); d += elm.Label().at((-.4, 2.4)).label('B')
d += elm.Line().at((0, 2.4)).right(1.2)
d += elm.Resistor().down(2.4).label('$r_\\pi = \\beta/g_m$', loc='top')
d += elm.Line().right(2.0)
d += elm.Label().at((1.6, 1.95)).label('+'); d += elm.Label().at((1.55, 1.2)).label('$v_\\pi$', halign='left'); d += elm.Label().at((1.6, .45)).label('−')
d += elm.SourceControlledI().at((3.2, 3.2)).down(3.2).label('$g_m v_\\pi$', loc='bottom', ofst=.15)
d += elm.Line().at((3.2, 3.2)).up(.4); d += elm.Dot(open=True); d += elm.Label().at((3.55, 3.6)).label('C')
d += elm.Line().at((3.2, 0)).down(.4); d += elm.Dot(open=True); d += elm.Label().at((3.55, -.4)).label('E')
save_sd(d, str(OUT / f"e1-17-model{SUF}.svg"))

# 3) Direnç ve BJT: eğim
fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.2, 2.9))
v = np.linspace(0, 2, 50); a1.plot(v, v, color='black', lw=2)
for v0, c in ((.6, COB), (1.4, ACC)):
    a1.plot([v0 - .15, v0 + .15], [v0 - .15, v0 + .15], color=c, lw=5, alpha=.6)
    a1.text(v0 + .2, v0 - .25, T('eğim = $1/R_1$', 'slope = $1/R_1$'), color=c, fontsize=9.5)
a1.set_xlabel('$V_X$'); a1.set_ylabel('$I_X$'); a1.set_xticks([]); a1.set_yticks([]); a1.set_title(T('doğrusal direnç', 'linear resistor'), fontsize=11); clean(a1)
v = np.linspace(.70, .79, 300); a2.plot(v * 1e3, ic(v) * 1e3, color='black', lw=2)
for v0, c in ((.74, COB), (.775, ACC)):
    g = ic(v0) / VT; vv = np.linspace(v0 - .008, v0 + .008, 5); a2.plot(vv * 1e3, (ic(v0) + g * (vv - v0)) * 1e3, color=c, lw=5, alpha=.6)
    a2.text(v0 * 1e3 - 3, ic(v0) * 1e3 + (.4 if v0 < .76 else -.3), f'$g_m$ = {g * 1e3:.0f} mS', color=c, fontsize=9.5, ha='right')
a2.set_xlabel('$V_{BE}$ (mV)'); a2.set_ylabel('$I_C$ (mA)'); a2.set_ylim(0, 5); a2.set_title(T('bipolar transistör', 'bipolar transistor'), fontsize=11); clean(a2)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-17-egim{SUF}.svg"))

# 4) DC kaynaklar
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
d += elm.Battery().at((0, 0)).up().label('$V_{DC}$', loc='bottom')
d += elm.Arrow().at((1.6, 1.0)).right(1.0)
d += elm.Line().at((3.2, 0)).up(2).label(T('kısa devre', 'short circuit'), loc='bottom')
d += elm.SourceI().at((6.5, 0)).up().label('$I_{DC}$', loc='bottom')
d += elm.Arrow().at((8.0, 1.0)).right(1.0)
d += elm.Dot(open=True).at((9.8, 0)); d += elm.Dot(open=True).at((9.8, 2)); d += elm.Label().at((10.2, 1.0)).label(T('açık devre', 'open circuit'), halign='left')
save_sd(d, str(OUT / f"e1-17-kaynaklar{SUF}.svg"))

# 5) Örnek 1 ve 6) sınama sorusu
for ad, Re, Rc in (('ornek1', True, False), ('ornek2', False, True)):
    d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
    bjt_devre(d, 0, Re=Re, Rc=Rc)
    d += elm.Arrow().at((6.3, 2.0)).right(1.0)
    ks_model(d, 8.0, Re=Re, Rc=Rc)
    save_sd(d, str(OUT / f"e1-17-{ad}{SUF}.svg"))

# 7) Early etkisi: baz içindeki elektron profili
fig, ax = plt.subplots(figsize=(6.6, 3.0))
ax.axvspan(-.25, 0, color=GRY, alpha=.25); ax.text(-.125, 1.08, 'E–B', ha='center', fontsize=9.5, color=GRY)
for w, c, lb in ((1.0, COB, T('küçük $V_{CE}$', 'small $V_{CE}$')), (.78, ACC, T('büyük $V_{CE}$', 'large $V_{CE}$'))):
    ax.plot([0, w], [1, 0], color=c, lw=2.4, label=lb)
    ax.axvspan(w, w + (1.4 - w), ymin=0, ymax=.08, color=c, alpha=.0)
    ax.axvline(w, color=c, ls='--', lw=1)
ax.axvspan(.78, 1.0, color=ACC, alpha=.10); ax.text(.89, .55, T('genişleyen\ntüketim\nbölgesi', 'widening\ndepletion\nregion'), ha='center', fontsize=9, color=ACC)
ax.axvspan(1.0, 1.25, color=GRY, alpha=.25); ax.text(1.125, 1.08, 'B–C', ha='center', fontsize=9.5, color=GRY)
ax.annotate('', (.78, -.08), (1.0, -.08), arrowprops=dict(arrowstyle='->', color=ACC, lw=1.4)); ax.text(.89, -.17, T('$W_B$ azalır', '$W_B$ shrinks'), ha='center', fontsize=9.5, color=ACC)
ax.set_xlim(-.3, 1.35); ax.set_ylim(-.25, 1.2); ax.set_xticks([]); ax.set_yticks([])
ax.set_xlabel(T('konum (baz bölgesi)', 'position (base region)')); ax.set_ylabel(T('elektron yoğunluğu', 'electron density'))
ax.legend(fontsize=9.5, frameon=False, loc='lower left'); clean(ax)
ax.text(.12, 1.05, T('eğim dikleşir → difüzyon akımı artar', 'steeper slope → more diffusion current'), fontsize=9.5)
save_mpl(fig, str(OUT / f"e1-17-early-fizik{SUF}.svg"))

# 8) Early I-V
fig, ax = plt.subplots(figsize=(6.4, 3.0)); VA = 20
v = np.linspace(0, 10, 50)
for i0, c in ((1, COB), (2, ACC)):
    ax.plot(v, i0 * (1 + v / VA), color=c, lw=2.2); ax.plot(v, i0 + 0 * v, color=c, lw=1, ls=':')
    ax.plot([-VA, 0], [0, i0], color=c, lw=1, ls='--')
ax.plot(-VA, 0, 'o', color='black', ms=4); ax.text(-VA + 1.2, .3, '$-V_A$', ha='center', fontsize=11)
ax.axvline(0, color='black', lw=.8); ax.axhline(0, color='black', lw=.8)
ax.text(10.2, 1.5, T('$V_{BE1}$', '$V_{BE1}$'), color=COB, va='center'); ax.text(10.2, 3.0, '$V_{BE2}$', color=ACC, va='center')
ax.text(-19, 2.6, T('noktalı: ideal (düz)\nkesikli: geriye uzatma', 'dotted: ideal (flat)\ndashed: extrapolation'), fontsize=9.5, color=GRY)
ax.set_xlabel('$V_{CE}$ (V)'); ax.set_ylabel('$I_C$ (mA)'); ax.set_xlim(-22, 12); ax.set_ylim(-.1, 3.4); clean(ax)
save_mpl(fig, str(OUT / f"e1-17-early-iv{SUF}.svg"))
