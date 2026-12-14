"""E1-10 şekilleri: kondansatörlü yarım dalga doğrultucu (tepe dedektörü), diyotun ters gerilimi, yüklü durumda dalgalanma, üstelin doğrusal yaklaşığı."""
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
VON = .7; V0 = 3.0

def circ(load):
    d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2.2)
    d += (S := elm.SourceSin().up().label('$V_{in}$', loc='bottom'))
    d += elm.Line().right(.6)
    d += elm.Diode().right().label('$D_1$')
    d += (o := elm.Dot())
    d += elm.Capacitor().down().label('$C_1$', loc='bottom')
    d += elm.Line().left().to(S.start)
    xe = o.center[0]
    if load:
        d += elm.Line().right(1.6).at(o.center); d += elm.Resistor().down().label('$R_1$', loc='bottom'); d += elm.Line().left(1.6)
        xe += 1.6
    d += elm.Line().right(1.0).at((xe, o.center[1])); d += elm.Dot(open=True)
    d += elm.Line().right(1.0).at((xe, S.start[1])); d += elm.Dot(open=True)
    d += elm.Label().at((xe + 1.0, o.center[1] - .5)).label('+', fontsize=14)
    d += elm.Label().at((xe + 1.0, S.start[1] + .5)).label('−', fontsize=14)
    d += elm.Label().at((xe + 1.1, (o.center[1] + S.start[1]) / 2)).label('$V_{out}$', fontsize=13)
    return d
save_sd(circ(False), str(OUT / f"e1-10-tepe-devre{SUF}.svg"))
save_sd(circ(True), str(OUT / f"e1-10-yuklu-devre{SUF}.svg"))

def sim(tau, tmax=3.2, n=6000):
    t = np.linspace(0, tmax, n); dt = t[1] - t[0]; vin = V0 * np.sin(2 * np.pi * t); vo = np.zeros(n); on = np.zeros(n, bool)
    for i in range(1, n):
        dec = vo[i - 1] * (np.exp(-dt / tau) if tau else 1.0)
        if vin[i] - VON >= dec: vo[i] = vin[i] - VON; on[i] = True
        else: vo[i] = dec
    return t, vin, vo, on

# 1) Yüksüz: tepe dedektörü + diyot ters gerilimi
t, vin, vo, on = sim(None)
fig, (a1, a2) = plt.subplots(2, 1, figsize=(6.4, 4.4), sharex=True, gridspec_kw=dict(height_ratios=[1.3, 1]))
a1.plot(t, vin, color='black', lw=1.2, ls='--', label='$V_{in}$'); a1.plot(t, vo, color=ACC, lw=2.4, label='$V_{out}$')
a1.axhline(V0 - VON, color=ACC, lw=.7, ls=':'); a1.text(3.22, V0 - VON, '$V_0 - V_{D,on}$', va='center', fontsize=10, color=ACC)
a1.axvline(.25, color='black', lw=.6, ls=':'); a1.text(.27, -2.6, T('$D_1$ kapanır', '$D_1$ turns off'), fontsize=9.5, color='black')
a1.legend(frameon=False, fontsize=10, loc='lower right', ncol=2); a1.set_yticks([]); a1.axhline(0, color='black', lw=.7)
a1.set_ylim(-3.3, 3.3)
vd = vin - vo
a2.plot(t, vd, color=COB, lw=2.2); a2.axhline(0, color='black', lw=.7)
a2.axhline(-(2 * V0 - VON), color=COB, lw=.7, ls=':'); a2.text(3.22, -(2 * V0 - VON), '$-(2V_0 - V_{D,on})$', va='center', fontsize=10, color=COB)
a2.set_ylabel('$V_{D1}$'); a2.set_yticks([]); a2.set_xticks([]); a2.set_xlabel(T('zaman', 'time')); a2.set_xlim(0, 3.2)
for a in (a1, a2):
    for s in ('top', 'right'): a.spines[s].set_visible(False)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-10-tepe-zaman{SUF}.svg"))

# 2) Yüklü: dalgalanma
t, vin, vo, on = sim(2.2)
fig, ax = plt.subplots(figsize=(6.6, 3.2))
ax.plot(t, vin, color='black', lw=1.1, ls='--', label='$V_{in}$'); ax.plot(t, vo, color=ACC, lw=2.4, label='$V_{out}$')
i1 = np.argmin(np.abs(t - 1.25)); pk = vo[i1]
j = i1 + np.argmax(on[i1 + 50:]) + 50; low = vo[j]
ax.annotate('', (2.2, low), (2.2, pk), arrowprops=dict(arrowstyle='<->', color='black', lw=1)); ax.text(2.25, (pk + low) / 2, '$V_R$', fontsize=11, va='center', color='black')
ax.plot([1.25, 2.2], [pk, pk], color='black', lw=.6, ls=':'); ax.plot([t[j], 2.2], [low, low], color='black', lw=.6, ls=':')
ax.annotate('', (2.25, -2.0), (1.25, -2.0), arrowprops=dict(arrowstyle='<->', color='black', lw=1)); ax.text(1.75, -1.85, '$\\approx T_{in}$', fontsize=11, ha='center', color='black')
ax.text(.55, 2.35, T('$D_1$ kapalı:\nüstel boşalma', '$D_1$ off:\nexponential decay'), fontsize=9.5, color='black')
ax.axhline(0, color='black', lw=.7); ax.set_yticks([]); ax.set_xticks([]); ax.set_xlabel(T('zaman', 'time')); ax.set_ylim(-3.3, 3.4); ax.set_xlim(0, 3.2)
for s in ('top', 'right'): ax.spines[s].set_visible(False)
ax.legend(frameon=False, fontsize=10, loc='lower right', ncol=2)
save_mpl(fig, str(OUT / f"e1-10-dalgalanma{SUF}.svg"))

# 3) Üstelin doğrusal yaklaşığı
fig, ax = plt.subplots(figsize=(5.4, 2.9))
tt = np.linspace(0, 1.2, 200)
ax.plot(tt, np.exp(-tt), color=COB, lw=2.3, label='$V_1 e^{-t/\\tau}$'); ax.plot(tt, 1 - tt, color=ACC, lw=2, ls='--', label='$V_1(1 - t/\\tau)$')
ax.axvspan(0, .15, color=COB, alpha=.12); ax.text(.02, .12, T('gözlem\npenceresi\n$t \\ll \\tau$', 'observation\nwindow\n$t \\ll \\tau$'), fontsize=9.5, color='black')
ax.set_xlabel('$t/\\tau$'); ax.set_ylabel('$V_{out}/V_1$'); ax.set_ylim(0, 1.05); ax.set_xlim(0, 1.2); ax.grid(alpha=.25); ax.legend(frameon=False, fontsize=10)
save_mpl(fig, str(OUT / f"e1-10-dogrusal{SUF}.svg"))
