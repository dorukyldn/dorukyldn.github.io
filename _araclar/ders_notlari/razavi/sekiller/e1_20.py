"""E1-20 şekilleri: ortak emetörlü (CE) kat, çıkışın alındığı yer, dalga biçimleri, sadeleştirilmiş gösterim, küçük sinyal eşdeğeri, gerilim tavanı (I_C R_C sınırı), ideal akım kaynağı yüklü CE."""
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

# 1) CE devresi, iki çıkış seçeneği
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
Q = d.add(elm.BjtNpn(circle=False).theta(0).at((2.2, 2.4)).anchor('base'))
d.add(elm.Line().at(Q.base).left(1.2)); d.add(elm.SourceSin().down(1.2).label('$v_{in}$', loc='top')); d.add(elm.Battery().down().reverse().toy(0).label('$V_0$ = 0,8 V' if LANG == 'tr' else '$V_0$ = 0.8 V', loc='top'))
d.add(elm.Line().at(Q.emitter).toy(0))
d.add(elm.Line().at(Q.collector).up(.4)); d.add(elm.Dot())
rc = d.add(elm.Resistor().up(2.0).label('$R_C$ = 1 kΩ', loc='bottom'))
d.add(elm.Line().right(2.4)); d.add(elm.Battery().down().reverse().toy(0).label('$V_1$ = 2,5 V' if LANG == 'tr' else '$V_1$ = 2.5 V', loc='bottom'))
d.add(elm.Line().left(2.4 + Q.collector[0] - 1.0))
xc, yc = Q.collector[0], Q.collector[1] + .4
d.add(elm.Line().at((xc, yc)).right(1.0)); d.add(elm.Dot(open=True)); L(d, (xc + 1.3, yc), '$V_{out}$', halign='left', color=ACC)
L(d, (xc - .35, yc + 1.75), '+', color=COB); L(d, (xc - .35, yc + .3), '−', color=COB); L(d, (xc - .45, yc + 1.0), '$V_{out1}$', color=COB, halign='right')
save_sd(d, str(OUT / f"e1-20-ce-devre{SUF}.svg"))

# 2) Dalga biçimleri
t = np.linspace(0, 2, 400); s = np.sin(2 * np.pi * t)
fig, axs = plt.subplots(1, 3, figsize=(7.6, 2.5))
for ax, y, ttl, c, dc in ((axs[0], .8 + .001 * s, '$V_{in}$', COB, .8), (axs[1], 1.0 + .038 * s, T('$V_{out1}$ ($R_C$ üzerinde)', '$V_{out1}$ (across $R_C$)'), GRY, 1.0), (axs[2], 1.5 - .038 * s, '$V_{out}$ (C)', ACC, 1.5)):
    ax.plot(t, y, color=c, lw=2); ax.axhline(dc, color=GRY, ls='--', lw=.8); ax.set_title(ttl, fontsize=10.5); ax.set_xticks([]); clean(ax)
    ax.set_xlabel(T('zaman', 'time'), fontsize=9.5)
axs[0].set_ylabel('V'); axs[0].set_ylim(.7975, .8025); axs[0].text(2.0, .80115, DEC('±1 mV'), ha='right', fontsize=9, color=COB)
axs[1].set_ylim(.9, 1.1); axs[1].text(2.0, 1.05, DEC('±38 mV'), ha='right', fontsize=9)
axs[2].set_ylim(1.4, 1.6); axs[2].text(2.0, 1.55, T('±38 mV, ters', '±38 mV, inverted'), ha='right', fontsize=9, color=ACC)
for ax in axs: ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, p: DEC(f'{v:.3g}')))
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-20-dalga{SUF}.svg"))

# 3) Sadeleştirilmiş gösterim
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
Q = d.add(elm.BjtNpn(circle=False).theta(0).at((2.0, 2.0)).anchor('base')); L(d, (Q.base[0] + 1.3, Q.base[1]), '$Q_1$')
d.add(elm.Ground().at(Q.emitter))
d.add(elm.Line().at(Q.base).left(1.0)); d.add(elm.SourceSin().down(1.0).label('$v_{in}$', loc='top')); d.add(elm.Battery().down(1.2).reverse().label('$V_0$', loc='top')); d.add(elm.Ground())
d.add(elm.Resistor().at(Q.collector).up(1.8).label('$R_C$', loc='top'))
d.add(elm.Line().left(.6)); d.add(elm.Line().right(1.2)); L(d, (Q.collector[0] + .9, Q.collector[1] + 2.15), '$V_{CC}$')
d.add(elm.Line().at(Q.collector).right(.9)); d.add(elm.Dot(open=True)); L(d, (Q.collector[0] + 1.2, Q.collector[1]), '$V_{out}$', halign='left')
save_sd(d, str(OUT / f"e1-20-basit{SUF}.svg"))

# 4) Küçük sinyal eşdeğeri (r_o dahil, kesikli)
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
d.add(elm.SourceSin().at((0, 0)).up(3).label('$v_{in}$', loc='top'))
d.add(elm.Line().right(1.6)); d.add(elm.Dot()); L(d, (1.6, 3.35), 'B')
d.add(elm.Resistor().down(3).label('$r_\\pi$', loc='top')); L(d, (1.95, 2.55), '+'); L(d, (2.0, 1.5), '$v_\\pi$', halign='left'); L(d, (1.95, .45), '−')
d.add(elm.SourceControlledI().at((3.6, 3)).down(3).label('$g_m v_\\pi$', loc='bottom', ofst=.15))
d.add(elm.Line().at((3.6, 3)).right(2.4)); d.add(elm.Dot()); L(d, (6.0, 3.35), 'C')
d.add(elm.Resistor().at((6.0, 3)).down(3).color(ACC).label('$r_o$', loc='top', color=ACC).linestyle('--'))
d.add(elm.Line().at((6.0, 3)).right(1.8)); d.add(elm.Resistor().down(3).label('$R_C$', loc='bottom'))
d.add(elm.Line().at((6.0, 3)).up(.8)); d.add(elm.Dot(open=True)); L(d, (6.35, 3.85), '$v_{out}$', halign='left')
d.add(elm.Line().at((0, 0)).right(7.8))
L(d, (4.0, -.5), T('($V_{CC}$ → AC toprak)', '($V_{CC}$ → AC ground)'), fontsize=10, color=GRY)
save_sd(d, str(OUT / f"e1-20-ks{SUF}.svg"))

# 5) Gerilim tavanı: |A_v| = I_C R_C / V_T
VCC, VBE, VT = 2.5, .8, .026
fig, ax = plt.subplots(figsize=(6.4, 3.0))
x = np.linspace(0, 2.5, 200); ax.plot(x, x / VT, color='black', lw=2)
ax.axvspan(VCC - VBE, 2.5, color=ACC, alpha=.12); ax.text((VCC - VBE + 2.5) / 2, 25, T('doyma\n($V_{CE} < V_{BE}$)', 'saturation\n($V_{CE} < V_{BE}$)'), ha='center', fontsize=9.5, color=ACC)
for xx, lb, c in ((1.0, T('1 kΩ, 1 mA', '1 kΩ, 1 mA'), COB), (2.0, T('2 kΩ, 1 mA\nya da 1 kΩ, 2 mA', '2 kΩ, 1 mA\nor 1 kΩ, 2 mA'), ACC)):
    ax.plot(xx, xx / VT, 'o', color=c, ms=6); ax.text(xx + (.06 if xx > 1.5 else -.06), xx / VT + (-22 if xx > 1.5 else 4), f'{lb}\n|$A_v$| ≈ {xx / VT:.0f}', ha='left' if xx > 1.5 else 'right', fontsize=9, color=c)
ax.axvline(VCC - VBE, color=GRY, ls='--', lw=1); ax.text(VCC - VBE - .03, 10, T('tavan: ' + DEC('1,7 V') + '\n→ |$A_v$| ≤ 65', 'headroom: 1.7 V\n→ |$A_v$| ≤ 65'), ha='right', fontsize=9, color=GRY)
ax.set_xlabel(T('$R_C$ üzerindeki DC düşüm $I_C R_C$ (V)', 'DC drop across $R_C$, $I_C R_C$ (V)')); ax.set_ylabel('|$A_v$| = $I_C R_C / V_T$')
ax.set_xlim(0, 2.5); ax.set_ylim(0, 100); ax.grid(alpha=.25); clean(ax)
save_mpl(fig, str(OUT / f"e1-20-tavan{SUF}.svg"))

# 6) İdeal akım kaynağı yüklü CE ve eşdeğeri
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
Q = d.add(elm.BjtNpn(circle=False).theta(0).at((2.0, 2.0)).anchor('base'))
d.add(elm.Ground().at(Q.emitter))
d.add(elm.Line().at(Q.base).left(1.0)); d.add(elm.SourceSin().down(1.0).label('$v_{in}$', loc='top')); d.add(elm.Battery().down(1.2).reverse().label('$V_0$', loc='top')); d.add(elm.Ground())
d.add(elm.SourceI().at(Q.collector).up(1.8).reverse().label('$I_1$', loc='top'))
d.add(elm.Line().left(.6)); d.add(elm.Line().right(1.2)); L(d, (Q.collector[0] + .9, Q.collector[1] + 2.15), '$V_{CC}$')
d.add(elm.Line().at(Q.collector).right(.9)); d.add(elm.Dot(open=True)); L(d, (Q.collector[0] + 1.2, Q.collector[1]), '$v_{out}$', halign='left')
d.add(elm.Arrow().at((4.6, 1.8)).right(1.0))
x0 = 6.4
d.add(elm.SourceSin().at((x0, 0)).up(3).label('$v_{in}$', loc='top')); d.add(elm.Line().right(1.4))
d.add(elm.Resistor().down(3).label('$r_\\pi$', loc='top'))
d.add(elm.SourceControlledI().at((x0 + 3.2, 3)).down(3).label('$g_m v_\\pi$', loc='bottom', ofst=.15))
d.add(elm.Line().at((x0 + 3.2, 3)).right(1.8)); d.add(elm.Resistor().down(3).label('$r_o$', loc='bottom'))
d.add(elm.Line().at((x0 + 5.0, 3)).right(.8)); d.add(elm.Dot(open=True)); L(d, (x0 + 5.8, 2.4), T('$I_1$ →\naçık devre', '$I_1$ →\nopen circuit'), fontsize=10, color=GRY)
d.add(elm.Line().at((x0 + 3.2, 3)).up(.7)); d.add(elm.Dot(open=True)); L(d, (x0 + 3.55, 3.75), '$v_{out}$', halign='left')
d.add(elm.Line().at((x0, 0)).right(5.0))
save_sd(d, str(OUT / f"e1-20-akim-yuk{SUF}.svg"))
