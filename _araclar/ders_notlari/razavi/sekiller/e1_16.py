"""E1-16 şekilleri: I-V özeti, zaman tepkisi ile I-V'yi birleştirme, basit BJT modeli, emetör dirençli örnek ve çözümü, büyük/küçük sinyal çalışma."""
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
DEC = (lambda s: s.replace('.', ',')) if LANG == 'tr' else (lambda s: s)

# 1) I-V özeti
fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.2, 2.9))
v = np.linspace(.6, .8, 300); a1.plot(v * 1e3, ic(v) * 1e3, color='black', lw=2.2)
a1.set_xlabel('$V_{BE}$ (mV)'); a1.set_ylabel('$I_C$ (mA)'); a1.set_title(T('$V_{CE}$ sabit', '$V_{CE}$ constant'), fontsize=11)
a1.set_ylim(0, 8); a1.grid(alpha=.25); clean(a1)
for vb, c in ((.74, GRY), (.76, COB), (.78, ACC)):
    i = ic(vb) * 1e3; a2.plot([0, 3], [i, i], color=c, lw=2.2); a2.text(3.05, i, f'$V_{{BE}}$ = {vb * 1e3:.0f} mV', va='center', fontsize=9.5, color=c)
a2.set_xlabel('$V_{CE}$ (V)'); a2.set_ylabel('$I_C$ (mA)'); a2.set_title(T('$V_{BE}$ sabit', '$V_{BE}$ constant'), fontsize=11)
a2.set_xlim(0, 4.3); a2.set_ylim(0, 6); a2.grid(alpha=.25); clean(a2)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-16-iv-ozet{SUF}.svg"))

# 2) Zaman tepkisi + I-V birleştirme
V0, VM = .75, .015
fig = plt.figure(figsize=(6.6, 5.6)); g = fig.add_gridspec(2, 2, width_ratios=[1, 1], height_ratios=[1, 1], wspace=.08, hspace=.08)
aIV = fig.add_subplot(g[0, 0]); aT = fig.add_subplot(g[1, 0], sharex=aIV); aI = fig.add_subplot(g[0, 1], sharey=aIV)
v = np.linspace(.70, .78, 300); aIV.plot(v * 1e3, ic(v) * 1e3, color='black', lw=2.2)
tt = np.linspace(0, 2, 400); vbe = V0 + VM * np.sin(2 * np.pi * tt)
aT.plot(vbe * 1e3, tt, color=COB, lw=2); aT.axvline(V0 * 1e3, color=GRY, ls='--', lw=1); aT.invert_yaxis()
aI.plot(tt, ic(vbe) * 1e3, color=ACC, lw=2); aI.axhline(ic(V0) * 1e3, color=GRY, ls='--', lw=1)
for tk in (.25, .75, 1.1):
    vk = V0 + VM * np.sin(2 * np.pi * tk); ik = ic(vk) * 1e3
    aT.plot([vk * 1e3] * 2, [0, tk], color=GRY, lw=.8, ls=':'); aT.plot(vk * 1e3, tk, 'o', color=COB, ms=4)
    aIV.plot([vk * 1e3] * 2, [0, ik], color=GRY, lw=.8, ls=':'); aIV.plot([vk * 1e3, 780], [ik, ik], color=GRY, lw=.8, ls=':')
    aI.plot([0, tk], [ik, ik], color=GRY, lw=.8, ls=':'); aIV.plot(vk * 1e3, ik, 'o', color=COB, ms=4); aI.plot(tk, ik, 'o', color=ACC, ms=4)
aIV.text(702, 4.0, '$I_C$ – $V_{BE}$', fontsize=11); aIV.set_ylabel('$I_C$ (mA)'); aIV.set_ylim(0, 4.6); aIV.set_xlim(700, 780)
aT.set_xlabel('$V_{BE}$ (mV)'); aT.set_ylabel(T('zaman ↓', 'time ↓')); aT.set_yticks([]); aT.text(V0 * 1e3 + 1, 1.95, '$V_0$', color=GRY, fontsize=10)
aT.text(702, .3, T('$V_{BE}(t)$\n(90° döndürülmüş)', '$V_{BE}(t)$\n(rotated 90°)'), fontsize=10, color=COB)
aI.set_xlabel(T('zaman →', 'time →')); aI.set_xticks([]); aI.text(.05, 4.0, '$I_C(t)$', fontsize=11, color=ACC)
aI.text(2.0, ic(V0) * 1e3 + .12, '$I_{C0}$', color=GRY, fontsize=10, ha='right')
plt.setp(aIV.get_xticklabels(), visible=False); plt.setp(aI.get_yticklabels(), visible=False)
for a in (aIV, aT, aI): clean(a)
save_mpl(fig, str(OUT / f"e1-16-zaman-esleme{SUF}.svg"))

# 3) Basit model
d = schemdraw.Drawing(show=False); d.config(fontsize=13, unit=2.5)
d += (Q := elm.BjtNpn(circle=False).at((0, 1.5)).anchor('base'))
d += elm.Line().at(Q.base).left(.6); d += elm.Label().at((Q.base[0] - .9, Q.base[1])).label('B')
d += elm.Line().at(Q.collector).up(.6); d += elm.Label().at((Q.collector[0] + .35, Q.collector[1] + .6)).label('C')
d += elm.Line().at(Q.emitter).down(.6); d += elm.Label().at((Q.emitter[0] + .35, Q.emitter[1] - .6)).label('E')
d += elm.Arrow().at((2.4, 1.5)).right(1.0)
def kaynak(xs):
    d.add(elm.Line().at((xs, 3.6)).down(.4)); d.add(elm.Label().at((xs + .35, 3.6)).label('C'))
    d.add(elm.SourceI().down(2.8).label('$I_S\\,e^{V_{BE}/V_T}$', loc='bottom', ofst=.15))
    d.add(elm.Line().down(.4)); d.add(elm.Label().at((xs + .35, 0)).label('E'))
x = 4.6; kaynak(x + 1.6)
d += elm.Dot(open=True).at((x, 1.5)); d += elm.Label().at((x - .35, 1.5)).label('B')
d += elm.Label().at((x, .9)).label(T('(açık)', '(open)'), fontsize=11, color=GRY)
d += elm.Arrow().at((x + 4.0, 1.5)).right(1.0)
x = 10.4; kaynak(x + 3.2)
d += elm.Dot(open=True).at((x, 2.6)); d += elm.Label().at((x - .35, 2.6)).label('B')
d += elm.Line().at((x, 2.6)).right(1.2)
d += elm.Diode().down(2.2).color(COB)
d += elm.Line().right(2.0)
d += elm.Label().at((x + 1.65, 1.5)).label('$I_S/\\beta$', color=COB, halign='left')
d += elm.Label().at((x + .75, 2.15)).label('+'); d += elm.Label().at((x + .55, 1.5)).label('$V_{BE}$', halign='right')
d += elm.Label().at((x + .75, .75)).label('−')
save_sd(d, str(OUT / f"e1-16-model{SUF}.svg"))

# 4) Örnek devreler
def devre(d, x0, mic, R1):
    Q = elm.BjtNpn(circle=False).theta(0).at((x0 + 2.6, 2.6)).anchor('base'); d.add(Q)
    d.add(elm.Line().at(Q.base).left(1.4))
    if mic:
        d.add(elm.SourceSin().down(1.2).label(T('mikrofon', 'mic'), loc='top'))
        d.add(elm.Battery().down().reverse().toy(0).label('$V_0$', loc='top'))
    else:
        d.add(elm.Battery().down().reverse().toy(0).label('$V_0$ = 800 mV', loc='top'))
    if R1:
        d.add(elm.Resistor().at(Q.emitter).down().toy(0).label('$R_1$' + ('' if mic else ' = 100 Ω'), loc='bottom'))
    else:
        d.add(elm.Line().at(Q.emitter).toy(0))
    d.add(elm.Line().at((x0 + 1.2, 0)).right(Q.emitter[0] - x0 - 1.2 + 2.2))
    lc = d.add(elm.Line().at(Q.collector).up(.9)); d.add(elm.Line().right(2.2 - (Q.collector[0] - Q.emitter[0])))
    d.add(elm.Battery().down().reverse().toy(0).label('$V_{CE}$', loc='bottom'))
    d.add(elm.CurrentLabel(top=False, reverse=True, ofst=.25, length=.6).at(lc).label('$I_C$'))
    return Q

d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
devre(d, 0, False, True)
d += elm.Arrow().at((7.0, 2.2)).right(1.0)
x = 9.2
d += elm.Battery().at((x, 0)).up(3.6).label('$V_0$', loc='bottom')
d += elm.Line().right(1.6); d += elm.Dot(open=True); d += elm.Label().at((x + 1.6, 4.0)).label('B')
d += elm.Diode().down(2.0).color(COB)
d += elm.Line().right(1.6); d += elm.Dot(); d += elm.Label().at((x + 3.55, 1.85)).label('E')
d += elm.Resistor().down().toy(0).label('$R_1$', loc='bottom')
d += elm.Line().left(3.2)
d += elm.Line().at((x + 3.2, 1.6)).up(0.0001)
d += elm.SourceI().at((x + 3.2, 4.6)).down(3.0).label('$I_S\\,e^{V_{BE}/V_T}$', loc='bottom', ofst=.15)
d += elm.Line().at((x + 3.2, 4.6)).up(.5); d += elm.Label().at((x + 2.9, 5.0)).label('C')
d += elm.Line().right(2.0); d += elm.Battery().down().reverse().toy(0).label('$V_{CE}$', loc='bottom'); d += elm.Line().left(2.0)
d += elm.Label().at((x + 1.35, 2.6)).label('$V_{BE}$', halign='right')
save_sd(d, str(OUT / f"e1-16-ornek1{SUF}.svg"))

d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
devre(d, 0, True, True); d += elm.Label().at((2.5, -1.0)).label(T('(a) emetörde $R_1$ var', '(a) with $R_1$ in the emitter'))
devre(d, 8.5, True, False); d += elm.Label().at((11.0, -1.0)).label(T('(b) $R_1$ yok', '(b) no $R_1$'))
save_sd(d, str(OUT / f"e1-16-ornek23{SUF}.svg"))

# 5) Grafik çözüm ve iterasyon
V0, R1 = .8, 100.
fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.4, 3.0), gridspec_kw=dict(width_ratios=[1.15, 1]))
v = np.linspace(.68, .78, 300); a1.plot(v * 1e3, ic(v) * 1e3, color='black', lw=2, label=T('transistör: $I_S e^{V_{BE}/V_T}$', 'transistor: $I_S e^{V_{BE}/V_T}$'))
a1.plot(v * 1e3, (V0 - v) / R1 * 1e3, color=COB, lw=2, label=T('KVL: $(V_0 - V_{BE})/R_1$', 'KVL: $(V_0 - V_{BE})/R_1$'))
I = 1e-3
for _ in range(60): I = (V0 - VT * np.log(I / IS)) / R1
vq = VT * np.log(I / IS); a1.plot(vq * 1e3, I * 1e3, 'o', color=ACC, ms=7)
a1.annotate(DEC(f'{vq * 1e3:.1f} mV\n{I * 1e3:.3f} mA'), (vq * 1e3, I * 1e3), (742, .15), fontsize=10, color=ACC, arrowprops=dict(arrowstyle='->', color=ACC))
a1.set_xlabel('$V_{BE}$ (mV)'); a1.set_ylabel('$I_C$ (mA)'); a1.set_ylim(0, 2.2); a1.legend(fontsize=8.5, loc='upper left', frameon=False); a1.grid(alpha=.25); clean(a1)
fp = [1e-3]; nw = [1e-3]
for _ in range(6):
    fp.append((V0 - VT * np.log(fp[-1] / IS)) / R1)
    x_ = nw[-1]; g_ = V0 - R1 * x_ - VT * np.log(x_ / IS); nw.append(x_ + g_ / (R1 + VT / x_))
k = np.arange(7)
a2.axhline(I * 1e3, color=GRY, ls='--', lw=1)
a2.plot(k, np.array(fp) * 1e3, 'o-', color=COB, lw=1.6, ms=5, label=T('yerine koyma (ders)', 'substitution (lecture)'))
a2.plot(k, np.array(nw) * 1e3, 's-', color=ACC, lw=1.6, ms=5, label=T('Newton (bizim ek)', 'Newton (our addition)'))
a2.set_xlabel(T('adım', 'step')); a2.set_ylabel('$I_C$ (mA)'); a2.set_ylim(.6, 1.02); a2.legend(fontsize=8.5, frameon=False); a2.grid(alpha=.25); clean(a2)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-16-cozum{SUF}.svg"))

# 6) Büyük ve küçük sinyal
fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.4, 3.0))
v = np.linspace(.70, .79, 300); a1.plot(v * 1e3, ic(v) * 1e3, color='black', lw=2)
for vm, c, lb in ((.0026, COB, T('küçük: ±2,6 mV', 'small: ±2.6 mV')), (.026, ACC, T('büyük: ±26 mV', 'large: ±26 mV'))):
    lo, hi = V0s = .75 - vm, .75 + vm
    a1.axvspan(lo * 1e3, hi * 1e3, color=c, alpha=.13)
    for vv in (lo, hi): a1.plot([700, vv * 1e3], [ic(vv) * 1e3] * 2, color=c, lw=1, ls=':'); a1.plot(vv * 1e3, ic(vv) * 1e3, 'o', color=c, ms=4)
    a1.text(702, ic(hi) * 1e3 + .05, lb, color=c, fontsize=9.5, va='bottom')
a1.plot(750, ic(.75) * 1e3, 'o', color='black', ms=4)
a1.set_xlabel('$V_{BE}$ (mV)'); a1.set_ylabel('$I_C$ (mA)'); a1.set_ylim(0, 5); a1.set_xlim(700, 790); a1.grid(alpha=.25); clean(a1)
t = np.linspace(0, 2, 600); w = 2 * np.pi * t
a2.plot(t, np.sin(w), color=GRY, lw=4, alpha=.5, label=T('ideal sinüs', 'ideal sine'))
for vm, c in ((.0026, COB), (.026, ACC)):
    y = (np.exp(vm * np.sin(w) / VT) - 1) / (vm / VT)
    a2.plot(t, y, color=c, lw=1.8, label=f'$V_m$ = {DEC(f"{vm * 1e3:.1f}")} mV')
a2.set_xlabel(T('zaman', 'time')); a2.set_xticks([]); a2.set_ylabel(r'$\Delta I_C \,/\, (g_m V_m)$'); a2.legend(fontsize=8.5, frameon=False, loc='upper right', ncol=1)
a2.set_ylim(-1.2, 2.2); a2.grid(alpha=.25); clean(a2)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-16-buyuk-kucuk{SUF}.svg"))
