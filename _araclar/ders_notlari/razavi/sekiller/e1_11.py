"""E1-11 şekilleri: tam dalga doğrultucu (diyot köprüsü): kavram, anahtar fikri, köprü ve iletim yolları, giriş-çıkış karakteristiği, zaman yanıtları, yarım/tam dalga dalgalanma karşılaştırması."""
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
GRY = '#9a9a9a'
def clean(ax):
    for s in ('top', 'right'): ax.spines[s].set_visible(False)

# 1) Kavram: yarım dalga ve tam dalga çıkışı
t = np.linspace(0, 3, 1500); vin = np.sin(2 * np.pi * t)
fig, axs = plt.subplots(1, 2, figsize=(6.4, 2.5), sharey=True)
for ax, (y, ttl) in zip(axs, [(np.maximum(vin, 0), T('Yarım dalga', 'Half-wave')), (np.abs(vin), T('Tam dalga', 'Full-wave'))]):
    ax.plot(t, vin, color='black', lw=1, ls='--'); ax.plot(t, y, color=ACC, lw=2.4)
    ax.axhline(0, color='black', lw=.7); ax.set_xticks([]); ax.set_yticks([]); ax.set_title(ttl, fontsize=12); clean(ax)
    ax.set_xlabel(T('zaman', 'time'))
axs[0].text(2.75, -1.05, '$V_{in}$', fontsize=10, color='black'); axs[1].text(3.02, .75, '$V_{out}$', fontsize=11, color=ACC)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-11-kavram{SUF}.svg"))

# 2) Dört anahtar fikri
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2.5)
d += (S := elm.SourceV().at((0, 0)).up(3).label('$V_{in}$', loc='bottom'))
d += elm.Line().at((0, 3)).right(1.5); d += elm.Line().at((0, 0)).right(1.5)
LT, LB, RT, RB = (1.5, 3), (1.5, 0), (5.5, 3), (5.5, 0)
for p in (LT, LB, RT, RB): d += elm.Dot().at(p)
d += elm.Switch().endpoints(LT, RT).label('$S_1$')
d += elm.Switch().endpoints(LB, RB).label('$S_2$', loc='bottom')
for y0, src, dst, lbl, dy in ((2.2, LT, RB, '$S_3$', 0), (.8, LB, RT, '$S_4$', 0)):
    d += elm.Line().endpoints(src, (2.4, y0)).color(COB)
    d += elm.Switch().endpoints((2.4, y0), (3.7, y0)).color(COB)
    d += elm.Line().endpoints((3.7, y0), dst).color(COB)
    d += elm.Label().at((1.9, y0 + .05)).label(lbl, color=COB)
d += elm.Resistor().at(RT).down(3).label('$R$', loc='bottom')
d += elm.Line().at(RT).right(1.2); d += elm.Dot(open=True)
d += elm.Line().at(RB).right(1.2); d += elm.Dot(open=True)
d += elm.Label().at((7.0, 2.6)).label('+'); d += elm.Label().at((7.0, .4)).label('−')
d += elm.Label().at((7.2, 1.5)).label('$V_{out}$')
save_sd(d, str(OUT / f"e1-11-anahtar{SUF}.svg"))

# 3) Diyot köprüsü ve iletim yolları
def bridge(on=None, title=None):
    d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2.5)
    A, Bn, Nn, Pn = (3, 5), (3, 0), (.5, 2.5), (5.5, 2.5)
    col = lambda k: (ACC if k in on else GRY) if on else 'black'
    d += elm.Diode().endpoints(A, Pn).color(col(1)).label('$D_1$', loc='top', ofst=.15)
    d += elm.Diode().endpoints(Bn, Pn).color(col(2)).label('$D_2$', loc='bottom', ofst=.15)
    d += elm.Diode().endpoints(Nn, Bn).color(col(3)).label('$D_3$', loc='bottom', ofst=.15)
    d += elm.Diode().endpoints(Nn, A).color(col(4)).label('$D_4$', loc='top', ofst=.15)
    for p in (A, Bn, Nn, Pn): d += elm.Dot().at(p)
    d += elm.Line().at(A).up(.8); d += elm.Line().left(4.5)
    d += elm.Line().at(Bn).down(.8); d += elm.Line().left(4.5)
    d += elm.SourceSin().at((-1.5, -.8)).up(6.6).label('$V_{in}$', loc='bottom')
    d += elm.Resistor().endpoints((1.6, 2.5), (4.4, 2.5)).label('$R_1$', ofst=.1).color(ACC if on else 'black')
    d += elm.Line().endpoints(Nn, (1.6, 2.5)).color(ACC if on else 'black'); d += elm.Line().endpoints((4.4, 2.5), Pn).color(ACC if on else 'black')
    d += elm.Label().at((5.75, 2.95)).label('+'); d += elm.Label().at((.25, 2.95)).label('−')
    d += elm.Label().at((3, 1.85)).label('$V_{out}$', fontsize=11)
    if on:
        sgn = '+' if 1 in on else '−'
        d += elm.Label().at((-1.0, 5.4)).label(sgn, fontsize=13, color=ACC)
    if title: d += elm.Label().at((2.0, -1.7)).label(title, fontsize=12)
    return d
save_sd(bridge(), str(OUT / f"e1-11-kopru{SUF}.svg"))
save_sd(bridge({1, 3}, T('$V_{in} > 2V_{D,on}$: $D_1$, $D_3$ açık', '$V_{in} > 2V_{D,on}$: $D_1$, $D_3$ on')), str(OUT / f"e1-11-yol-pozitif{SUF}.svg"))
save_sd(bridge({2, 4}, T('$V_{in} < -2V_{D,on}$: $D_2$, $D_4$ açık', '$V_{in} < -2V_{D,on}$: $D_2$, $D_4$ on')), str(OUT / f"e1-11-yol-negatif{SUF}.svg"))

# 4) Giriş-çıkış karakteristiği
VD = .7
fig, ax = plt.subplots(figsize=(5.2, 3.2))
x = np.linspace(-5, 5, 801); y = np.maximum(np.abs(x) - 2 * VD, 0)
ax.plot(x, np.maximum(x - VD, 0), color=GRY, lw=1.6, ls='--', label=T('yarım dalga', 'half-wave'))
ax.plot(x, y, color=ACC, lw=2.6, label=T('tam dalga (köprü)', 'full-wave (bridge)'))
ax.axhline(0, color='black', lw=.8); ax.axvline(0, color='black', lw=.8)
ax.set_xticks([-2 * VD, 2 * VD]); ax.set_xticklabels(['$-2V_{D,on}$', '$2V_{D,on}$']); ax.set_yticks([])
ax.text(3.2, 1.1, T('eğim +1', 'slope +1'), fontsize=10, color='black'); ax.text(-4.6, 1.1, T('eğim −1', 'slope −1'), fontsize=10, color='black')
ax.text(-1.35, .25, T('dört diyot\nkapalı', 'all four\noff'), fontsize=9, color='black', ha='center')
ax.set_xlabel('$V_{in}$'); ax.set_ylabel('$V_{out}$'); ax.legend(frameon=False, fontsize=10, loc='upper center'); ax.set_ylim(-.3, 4.2); clean(ax)
save_mpl(fig, str(OUT / f"e1-11-karakteristik{SUF}.svg"))

# 5) Zaman yanıtları
V0 = 3.0
def sim(tau, full, tmax=3.0, n=6000):
    t = np.linspace(0, tmax, n); dt = t[1] - t[0]; vin = V0 * np.sin(2 * np.pi * t); drop = 2 * VD if full else VD
    src = (np.abs(vin) if full else vin) - drop; vo = np.zeros(n)
    for i in range(1, n):
        dec = vo[i - 1] * (np.exp(-dt / tau) if tau else 1.0)
        vo[i] = max(src[i], dec)
    return t, vin, vo
fig, axs = plt.subplots(3, 1, figsize=(6.4, 5.6), sharex=True)
t, vin, _ = sim(None, True)
cases = [(np.maximum(np.abs(vin) - 2 * VD, 0), T('yalnız $R_1$', '$R_1$ only')), (sim(None, True)[2], T('yalnız $C_1$', '$C_1$ only')), (sim(1.3, True)[2], T('$R_1$ ve $C_1$', '$R_1$ and $C_1$'))]
for ax, (y, lbl) in zip(axs, cases):
    ax.plot(t, vin, color='black', lw=1, ls='--'); ax.plot(t, y, color=ACC, lw=2.3)
    ax.axhline(0, color='black', lw=.7); ax.set_yticks([]); clean(ax); ax.set_ylim(-3.3, 3.3)
    ax.text(3.05, 1.6, lbl, fontsize=10.5, color='black')
axs[1].axhline(V0 - 2 * VD, color=ACC, lw=.7, ls=':'); axs[1].text(.45, V0 - 2 * VD + .35, '$V_0 - 2V_{D,on}$', fontsize=10, color=ACC)
axs[0].text(.02, -2.9, '$V_{in}$ ' + T('(kesikli)', '(dashed)'), fontsize=9.5, color='black')
axs[2].set_xticks([]); axs[2].set_xlabel(T('zaman', 'time')); axs[2].set_xlim(0, 3)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-11-zaman{SUF}.svg"))

# 6) Dalgalanma karşılaştırması
fig, ax = plt.subplots(figsize=(6.6, 2.9))
_, _, vh = sim(2.0, False); _, _, vf = sim(2.0, True)
ax.plot(t, vh, color=COB, lw=2.1, label=T('yarım dalga', 'half-wave')); ax.plot(t, vf, color=ACC, lw=2.3, label=T('tam dalga', 'full-wave'))
ax.set_ylim(0, 2.75); ax.set_yticks([]); ax.set_xticks([])
ax.set_xlim(.0, 3); ax.set_xlabel(T('zaman', 'time')); ax.set_ylabel('$V_{out}$'); clean(ax); ax.legend(frameon=False, fontsize=10, loc='lower right', ncol=2)
ax.text(.3, 2.55, T('tam dalgada boşalma ≈ $T_{in}/2$, yarım dalgada ≈ $T_{in}$', 'discharge ≈ $T_{in}/2$ in full-wave, ≈ $T_{in}$ in half-wave'), fontsize=9.5, color='black')
save_mpl(fig, str(OUT / f"e1-11-karsilastirma{SUF}.svg"))
