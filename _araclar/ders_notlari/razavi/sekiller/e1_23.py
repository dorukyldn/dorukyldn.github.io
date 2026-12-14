"""E1-23 şekilleri: dejenerasyonlu CE: R_E I_C ≫ V_T sınırı, giriş ve çıkış empedansı testleri, özet, ön kuvvetlendirici yüklenmesi, dejenerasyonlu akım kaynağı (devre, I–V, küçük sinyal, R_out/r_o)."""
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

def dejen(d, x, y, rc=True, out=True, re_lbl='$R_E$', rc_lbl='$R_C$', vin=True):
    Q = d.add(elm.BjtNpn(circle=False).theta(0).at((x, y)).anchor('base'))
    if vin:
        d.add(elm.Line().at(Q.base).left(.8)); d.add(elm.Dot(open=True)); L(d, (Q.base[0] - 1.05, Q.base[1]), '$v_{in}$', halign='right')
    d.add(elm.Resistor().at(Q.emitter).down(1.5).label(re_lbl, loc='bottom', color=ACC).color(ACC)); d.add(elm.Ground())
    if rc:
        d.add(elm.Resistor().at(Q.collector).up(1.8).label(rc_lbl, loc='top'))
        d.add(elm.Line().left(.6)); d.add(elm.Line().right(1.2)); L(d, (Q.collector[0] + .9, Q.collector[1] + 2.15), '$V_{CC}$')
    if out:
        d.add(elm.Line().at(Q.collector).right(.9)); d.add(elm.Dot(open=True)); L(d, (Q.collector[0] + 1.2, Q.collector[1]), '$v_{out}$', halign='left')
    return Q

# 1) |A_v| R_E / R_C = 1 / (1 + V_T/(I_C R_E))
fig, ax = plt.subplots(figsize=(6.4, 2.9))
x = np.linspace(0, 600, 400); y = 1 / (1 + 26 / np.maximum(x, 1e-9))
ax.plot(x, y, color='black', lw=2)
for xx, c in ((26, ACC), (260, COB)):
    yy = 1 / (1 + 26 / xx); ax.plot(xx, yy, 'o', color=c); ax.text(xx + 12, yy - .09, DEC(f'{xx} mV → {yy:.2f}'), fontsize=9.5, color=c)
ax.axhline(1, color=GRY, ls='--', lw=.8); ax.text(590, 1.02, '$|A_v| = R_C/R_E$', ha='right', fontsize=9.5, color=GRY)
ax.set_xlabel(T('$R_E$ üzerindeki DC düşüm $I_C R_E$ (mV)', 'DC drop across $R_E$, $I_C R_E$ (mV)')); ax.set_ylabel('$|A_v| \\,/\\, (R_C/R_E)$')
ax.set_ylim(0, 1.12); ax.set_xlim(0, 600); ax.grid(alpha=.25); clean(ax)
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, p: DEC(f'{v:g}')))
save_mpl(fig, str(OUT / f"e1-23-sinir{SUF}.svg"))

# 2) Giriş empedansı testi
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
d.add(elm.SourceV().at((0, 0)).up(4.5).label('$v_x$', loc='top'))
lx = d.add(elm.Line().right(2.0)); d.add(elm.CurrentLabel(top=True, ofst=.25, length=.6).at(lx).label('$i_x$'))
d.add(elm.Dot()); r = d.add(elm.Resistor().down(2.5).label('$r_\\pi$', loc='top')); L(d, (2.35, 4.1), '+'); L(d, (2.4, 3.25), '$v_\\pi$', halign='left'); L(d, (2.35, 2.35), '−')
d.add(elm.Line().right(2.2)); d.add(elm.Dot())
d.add(elm.SourceControlledI().at((4.2, 4.5)).down(2.5).label('$g_m v_\\pi = \\beta i_x$', loc='bottom', ofst=.15))
re = d.add(elm.Resistor().at((3.1, 2.0)).down(2.0).label('$R_E$', loc='bottom', color=ACC).color(ACC))
d.add(elm.CurrentLabel(top=False, ofst=.35, length=.6).at(re).label('$(\\beta+1)\\,i_x$', color=ACC))
d.add(elm.Line().at((4.2, 4.5)).right(2.6)); d.add(elm.Resistor().down(4.5).label('$R_C$', loc='bottom'))
d.add(elm.Line().at((0, 0)).right(6.8))
L(d, (3.4, -.6), '$R_{in} = r_\\pi + (\\beta+1) R_E$', color=ACC)
save_sd(d, str(OUT / f"e1-23-rin{SUF}.svg"))

# 3) Çıkış empedansı testi (giriş kısa)
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
d.add(elm.Line().at((0, 0)).up(4.5)); L(d, (-.2, 2.2), T('giriş\nkısa', 'input\nshorted'), halign='right', fontsize=10, color=GRY)
d.add(elm.Line().right(2.0)); d.add(elm.Resistor().down(2.5).label('$r_\\pi$', loc='top')); L(d, (2.35, 3.25), '$v_\\pi$', halign='left')
d.add(elm.Line().right(2.2))
d.add(elm.SourceControlledI().at((4.2, 4.5)).down(2.5).label('$g_m v_\\pi$', loc='bottom', ofst=.15).color(GRY))
d.add(elm.Resistor().at((3.1, 2.0)).down(2.0).label('$R_E$', loc='bottom', color=ACC).color(ACC))
d.add(elm.Line().at((4.2, 4.5)).right(1.8)); d.add(elm.Resistor().down(4.5).label('$R_C$', loc='top'))
lx = d.add(elm.Line().at((6.0, 4.5)).right(1.8)); d.add(elm.CurrentLabel(top=True, reverse=True, ofst=.25, length=.6).at(lx).label('$i_x$'))
d.add(elm.SourceV().down(4.5).reverse().label('$v_x$', loc='bottom'))
d.add(elm.Line().left(7.8))
L(d, (3.9, -.6), T('$r_\\pi \\parallel R_E$ ve $g_m v_\\pi$ aynı düğümde ⇒ $v_\\pi = 0$, $R_{out} = R_C$', '$r_\\pi \\parallel R_E$ and $g_m v_\\pi$ at one node ⇒ $v_\\pi = 0$, $R_{out} = R_C$'), color=ACC, fontsize=11)
save_sd(d, str(OUT / f"e1-23-rout{SUF}.svg"))

# 4) Özet
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
Q = dejen(d, 2.0, 2.0, out=False)
d.add(elm.Line().at(Q.collector).right(1.6)); d.add(elm.Dot(open=True)); L(d, (Q.collector[0] + 1.9, Q.collector[1]), '$v_{out}$', halign='left')
d.add(elm.Arrow().at((Q.base[0] - .6, Q.base[1] + 1.1)).to((Q.base[0] - .05, Q.base[1] + .05)).color(COB)); L(d, (Q.base[0] - .65, Q.base[1] + 1.4), '$R_{in} = r_\\pi + (\\beta+1)R_E$', color=COB, halign='right')
d.add(elm.Arrow().at((Q.collector[0] + 1.6, Q.collector[1] - 1.0)).to((Q.collector[0] + .9, Q.collector[1] - .05)).color(ACC)); L(d, (Q.collector[0] + 1.7, Q.collector[1] - 1.2), '$R_{out} = R_C$', color=ACC, halign='left')
L(d, (Q.collector[0] + 1.7, Q.collector[1] - 2.1), '$A_v = -\\dfrac{R_C}{1/g_m + R_E}$', halign='left')
L(d, (Q.collector[0] + 1.7, Q.collector[1] - 3.0), '($V_A = \\infty$)', halign='left', color=GRY, fontsize=10)
save_sd(d, str(OUT / f"e1-23-ozet{SUF}.svg"))

# 5) Ön kuvvetlendirici + ana kuvvetlendirici girişi
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
Q1 = dejen(d, 1.5, 2.0, out=False, re_lbl='$R_{E1}$', rc_lbl='$R_{C1}$'); L(d, (Q1.base[0] + 1.25, Q1.base[1] - .1), '$Q_1$', halign='left')
x1, y1 = Q1.collector
d.add(elm.Line().at((x1, y1)).right(2.0)); d.add(elm.Dot())
Q2 = d.add(elm.BjtNpn(circle=False).theta(0).at((x1 + 2.0, y1)).anchor('base')); L(d, (x1 + 3.25, y1 - .1), '$Q_2$', halign='left')
d.add(elm.Resistor().at(Q2.emitter).down(1.5).label('$R_{E2}$', loc='bottom', color=ACC).color(ACC)); d.add(elm.Ground())
d.add(elm.Line().at(Q2.collector).up(.6)); L(d, (Q2.collector[0], Q2.collector[1] + .9), '⋯')
d.add(elm.Arrow().at((x1 + 1.9, y1 + 1.3)).to((x1 + 1.95, y1 + .1)).color(COB)); L(d, (x1 + 1.9, y1 + 1.6), '$R_{in2}$', color=COB)
d.add(elm.Line().at((x1 + 1.3, y1 - 2.6)).to((x1 + 1.3, y1 + 1.9)).color(GRY).linestyle(':'))
L(d, (x1 - .6, y1 + 3.0), T('ön kuvvetlendirici', 'preamplifier'), color=GRY, fontsize=10); L(d, (x1 + 3.4, y1 + 3.0), T('ana kuvvetlendirici', 'main amplifier'), color=GRY, fontsize=10)
save_sd(d, str(OUT / f"e1-23-onkuvvet{SUF}.svg"))

# 6) Akım kaynağı: dejenerasyonsuz ve dejenerasyonlu
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
for x0, deg in ((0, False), (5.0, True)):
    Q = d.add(elm.BjtNpn(circle=False).theta(0).at((x0 + 2.0, 2.0)).anchor('base'))
    d.add(elm.Line().at(Q.base).left(.8)); d.add(elm.Battery().down().reverse().toy(0).label('$V_0$', loc='top' if not deg else 'top')); d.add(elm.Ground())
    if deg: d.add(elm.Resistor().at(Q.emitter).down(1.2).label('$R_E$', loc='bottom', color=ACC).color(ACC)); d.add(elm.Ground())
    else: d.add(elm.Line().at(Q.emitter).toy(0)); d.add(elm.Ground())
    lc = d.add(elm.Line().at(Q.collector).up(1.0)); d.add(elm.CurrentLabel(top=False, reverse=True, ofst=.3, length=.6).at(lc).label('$I_1$'))
    d.add(elm.Line().right(1.6)); d.add(elm.SourceV().down().reverse().toy(0).label('$V_1$', loc='bottom')); d.add(elm.Ground())
L(d, (2.6, -1.1), T('(a) basit', '(a) plain'), color=GRY); L(d, (7.6, -1.1), T('(b) dejenerasyonlu', '(b) degenerated'), color=GRY)
save_sd(d, str(OUT / f"e1-23-akim-kaynagi{SUF}.svg"))

# 7) I1 - V1
ro, beta = 20e3, 100; gm = 1e-3 / VT; rpi = beta / gm
def Rout(RE): p = rpi * RE / (rpi + RE); return (1 + gm * ro) * p + ro
fig, ax = plt.subplots(figsize=(6.4, 2.9))
v = np.linspace(1, 3, 50)
ax.plot(v, np.ones_like(v), color=GRY, ls='--', lw=1.4, label='$V_A = \\infty$')
ax.plot(v, 1 + (v - 1) / ro * 1e3, color='black', lw=2, label=T('(a) basit: eğim $1/r_o$', '(a) plain: slope $1/r_o$'))
ax.plot(v, 1 + (v - 1) / Rout(200) * 1e3, color=ACC, lw=2, label=T('(b) $R_E$ = 200 Ω: eğim $1/R_{out}$', '(b) $R_E$ = 200 Ω: slope $1/R_{out}$'))
ax.set_xlabel('$V_1$ (V)'); ax.set_ylabel('$I_1$ (mA)'); ax.set_ylim(.98, 1.12); ax.grid(alpha=.25); ax.legend(fontsize=9, frameon=False, loc='upper left'); clean(ax)
ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda v, p: DEC(f'{v:g}'))); ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, p: DEC(f'{v:g}')))
save_mpl(fig, str(OUT / f"e1-23-akim-iv{SUF}.svg"))

# 8) Dejenerasyonlu akım kaynağının küçük sinyal eşdeğeri
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
d.add(elm.Line().at((0, 4.5)).right(1.0)); d.add(elm.Ground().at((0, 4.5)).theta(0)) if False else None
d.add(elm.Ground().at((1.0, 4.5)).flip()) if False else None
L(d, (1.0, 4.95), T('B (AC toprak)', 'B (AC ground)'), fontsize=10, color=GRY)
d.add(elm.Resistor().at((1.0, 4.5)).down(2.5).label('$r_\\pi$', loc='top')); L(d, (1.35, 3.25), '$v_\\pi$', halign='left')
d.add(elm.Line().right(2.4)); d.add(elm.Dot()); L(d, (3.55, 1.65), 'E', halign='left')
d.add(elm.Line().at((0, 4.5)).to((0, 0)))
d.add(elm.Line().at((0, 4.5)).to((1.0, 4.5)))
d.add(elm.SourceControlledI().at((3.4, 4.5)).down(2.5).label('$g_m v_\\pi$', loc='bottom', ofst=.15))
rr = d.add(elm.Resistor().at((5.8, 4.5)).down(2.5).label('$r_o$', loc='bottom'))
d.add(elm.Line().at((3.4, 4.5)).to((5.8, 4.5))); d.add(elm.Line().at((3.4, 2.0)).to((5.8, 2.0)))
d.add(elm.Resistor().at((2.2, 2.0)).down(2.0).label('$R_E$', loc='bottom', color=ACC).color(ACC))
lx = d.add(elm.Line().at((5.8, 4.5)).right(1.8)); d.add(elm.CurrentLabel(top=True, reverse=True, ofst=.25, length=.6).at(lx).label('$i_1$'))
d.add(elm.SourceV().down(4.5).reverse().label('$v_1$', loc='bottom'))
d.add(elm.Line().left(7.6))
L(d, (3.4, -.6), '$R_{out} = (1 + g_m r_o)(r_\\pi \\parallel R_E) + r_o$', color=ACC)
save_sd(d, str(OUT / f"e1-23-akim-ks{SUF}.svg"))

# 9) R_out / r_o, R_E'ye göre
fig, ax = plt.subplots(figsize=(6.4, 2.9))
RE = np.logspace(0, 6, 300)
ax.loglog(RE, Rout(RE) / ro, color=ACC, lw=2)
lim = Rout(1e12) / ro; ax.axhline(lim, color=GRY, ls='--', lw=.8); ax.text(1.5, lim * 1.15, T(f'sınır ≈ β + 1 ≈ {lim:.0f}  ($R_E \\gg r_\\pi$)', f'limit ≈ β + 1 ≈ {lim:.0f}  ($R_E \\gg r_\\pi$)'), fontsize=9, color=GRY)
ax.plot(200, Rout(200) / ro, 'o', color=COB); ax.text(260, Rout(200) / ro * .6, DEC(f'200 Ω → {Rout(200) / ro:.1f}·$r_o$'), fontsize=9, color=COB)
ax.axvline(rpi, color=GRY, ls=':', lw=.8); ax.text(rpi * 1.15, 1.3, '$r_\\pi$', fontsize=9.5, color=GRY)
ax.set_xlabel('$R_E$ (Ω)'); ax.set_ylabel('$R_{out}/r_o$'); ax.set_ylim(.8, 400); ax.grid(alpha=.25, which='both'); clean(ax)
save_mpl(fig, str(OUT / f"e1-23-rout-re{SUF}.svg"))
print(Rout(200), Rout(200)/ro, lim)
