"""E1-12 şekilleri: sınırlayıcı, RFID güç toplama blok şeması, kondansatör gözlemleri, kenetleyiciler, gerilim katlayıcı, seviye kaydırıcı."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
import schemdraw, schemdraw.elements as elm
from matplotlib.patches import FancyBboxPatch
schemdraw.use('matplotlib')
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/razavi/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GRY = '#9a9a9a'; VD = .7
def clean(ax):
    for s in ('top', 'right'): ax.spines[s].set_visible(False)
def outport(d, x, ytop, ybot, lbl='$V_{out}$'):
    d += elm.Dot(open=True).at((x, ytop)); d += elm.Dot(open=True).at((x, ybot))
    d += elm.Label().at((x + .15, (ytop + ybot) / 2)).label(lbl, loc='right', halign='left')

# 1) Sınırlayıcı devresi
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2.2)
d += (S := elm.SourceSin().up(3).label('$V_{in}$', loc='bottom'))
d += elm.Resistor().right(2.5).label('$R_1$')
d += (n := elm.Dot())
d += elm.Diode().down(3).label('$D_1$', loc='bottom')
d += elm.Line().left(2.5)
d += elm.Line().at(n.center).right(2); d += (n2 := elm.Dot())
d += elm.Diode().at((n2.center[0], 0)).up(3).label('$D_2$')
d += elm.Line().at((n2.center[0], 0)).left(2)
d += elm.Line().at(n2.center).right(1.2); d += elm.Line().at((n2.center[0], 0)).right(1.2)
outport(d, n2.center[0] + 1.2, 3, 0)
save_sd(d, str(OUT / f"e1-12-sinirlayici-devre{SUF}.svg"))

# 2) Sınırlayıcı eğrileri
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.6, 3.0), gridspec_kw=dict(width_ratios=[1, 1.5]))
x = np.linspace(-3, 3, 601)
a1.plot(x, np.minimum(x, VD), color=COB, lw=1.8, ls='--', label=T('yalnız $D_1$', '$D_1$ only'))
a1.plot(x, np.clip(x, -VD, VD), color=ACC, lw=2.6, label=T('$D_1$ ve $D_2$', '$D_1$ and $D_2$'))
a1.axhline(0, color='black', lw=.7); a1.axvline(0, color='black', lw=.7)
a1.set_yticks([-VD, VD]); a1.set_yticklabels(['$-V_{D,on}$', '$V_{D,on}$']); a1.set_xticks([]); a1.set_xlabel('$V_{in}$'); a1.set_ylabel('$V_{out}$')
a1.legend(frameon=False, fontsize=9.5, loc='upper left'); clean(a1); a1.set_ylim(-3.1, 3.1)
t = np.linspace(0, 2.2, 1200); vin = 2.5 * np.sin(2 * np.pi * t)
a2.plot(t, vin, color='black', lw=1, ls='--', label='$V_{in}$'); a2.plot(t, np.minimum(vin, VD), color=COB, lw=1.6, ls='--', label=T('yalnız $D_1$', '$D_1$ only'))
a2.plot(t, np.clip(vin, -VD, VD), color=ACC, lw=2.6, label=T('$D_1$ ve $D_2$', '$D_1$ and $D_2$'))
a2.axhline(0, color='black', lw=.7); a2.set_yticks([-VD, VD]); a2.set_yticklabels(['$-V_{D,on}$', '$V_{D,on}$']); a2.set_xticks([]); a2.set_xlabel(T('zaman', 'time'))
a2.legend(frameon=False, fontsize=10, loc='lower right', ncol=3, bbox_to_anchor=(1.02, -.45)); clean(a2); a2.set_ylim(-3.1, 3.1)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-12-sinirlayici-egri{SUF}.svg"))

# 3) RFID blok şeması
fig, ax = plt.subplots(figsize=(7.0, 2.1)); ax.set_xlim(-.2, 12.4); ax.set_ylim(0, 3); ax.axis('off')
def box(x, w, txt, c='black'):
    ax.add_patch(FancyBboxPatch((x, .9), w, 1.2, boxstyle='round,pad=.05,rounding_size=.15', fc='none', ec=c, lw=1.6))
    ax.text(x + w / 2, 1.5, txt, ha='center', va='center', fontsize=9.5, color=c)
box(0, 1.9, T('Okuyucu', 'Reader'))
for r in (.35, .6, .85): ax.add_patch(matplotlib.patches.Arc((2.1, 1.5), r * 2, r * 2, theta1=-35, theta2=35, color=COB, lw=1.5))
ax.text(3.15, 2.35, T('RF dalga', 'RF wave'), fontsize=9.5, color=COB, ha='center')
ax.plot([4.2, 4.2, 3.9, 4.2, 4.5], [1.5, 2.5, 2.85, 2.5, 2.85], color='black', lw=1.5); ax.text(4.2, .55, T('anten', 'antenna'), fontsize=9.5, ha='center', color='black')
ax.annotate('', (5.0, 1.5), (4.2, 1.5), arrowprops=dict(arrowstyle='-|>', color='black', lw=1.2))
box(5.0, 3.3, T('Gerilim katlayıcı\n(doğrultucu yerine)', 'Voltage multiplier\n(instead of rectifier)'), ACC)
ax.annotate('', (9.2, 1.5), (8.35, 1.5), arrowprops=dict(arrowstyle='-|>', color='black', lw=1.2))
ax.text(8.77, 1.75, 'DC', fontsize=9.5, ha='center', color='black')
box(9.2, 2.3, T('RFID yongası\n(pilsiz)', 'RFID chip\n(no battery)'))
ax.text(6.65, .3, T('≈ 0,3 V yerine ≈ 0,9 V', '≈ 0.9 V instead of ≈ 0.3 V'), fontsize=9.5, ha='center', color=ACC)
save_mpl(fig, str(OUT / f"e1-12-rfid{SUF}.svg"))

# 4) Kondansatör gözlemleri: açık uçlu kondansatör ve kapasitif bölücü
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2.2)
d += elm.SourceV().up(3).label('$V_{in}$', loc='bottom')
d += elm.Capacitor().right(2.2).label('$C_1$')
d += elm.Line().right(.8); d += elm.Dot(open=True)
d += elm.Line().at((0, 0)).right(3.0); d += elm.Dot(open=True)
d += elm.Label().at((3.25, 1.5)).label('$V_{out} = V_{in}$', halign='left')
d += elm.Label().at((1.5, -.9)).label(T('(a) çıkış açık', '(a) output open'), fontsize=11)
X = 7.5
d += elm.SourceV().at((X, 0)).up(3).label('$V_{in}$', loc='bottom')
d += elm.Capacitor().right(2.2).label('$C_1$')
d += (m := elm.Dot())
d += elm.Capacitor().down(3).label('$C_2$', loc='bottom')
d += elm.Line().left(2.2)
d += elm.Line().at(m.center).right(1.0); d += elm.Dot(open=True)
d += elm.Line().at((m.center[0], 0)).right(1.0); d += elm.Dot(open=True)
d += elm.Label().at((m.center[0] + 1.25, 1.5)).label(r'$V_{out} = \frac{C_1}{C_1 + C_2} V_{in}$', halign='left')
d += elm.Label().at((X + 1.8, -.9)).label(T('(b) kapasitif bölücü', '(b) capacitive divider'), fontsize=11)
save_sd(d, str(OUT / f"e1-12-kondansator{SUF}.svg"))

# 5) Kenetleyiciler (ideal diyot)
def clamp_circ(up):
    d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2.2)
    d += elm.SourceSin().up(3).label('$V_{in}$', loc='bottom')
    d += elm.Capacitor().right(2.4).label('$C_1$')
    d += (n := elm.Dot())
    dd = elm.Diode().down(3).label('$D_1$', loc='bottom')
    d += (dd.reverse() if up else dd)
    d += elm.Line().left(2.4)
    d += elm.Line().at(n.center).right(1.2); d += elm.Line().at((n.center[0], 0)).right(1.2)
    outport(d, n.center[0] + 1.2, 3, 0)
    return d
save_sd(clamp_circ(False), str(OUT / f"e1-12-kenet-asagi{SUF}.svg"))
save_sd(clamp_circ(True), str(OUT / f"e1-12-kenet-yukari{SUF}.svg"))
t = np.linspace(0, 2.5, 2000); vin = np.sin(2 * np.pi * t)
vc_dn = np.maximum.accumulate(np.maximum(vin, 0)); vc_up = np.minimum.accumulate(np.minimum(vin, 0))
fig, axs = plt.subplots(1, 2, figsize=(7.8, 2.8), sharey=True)
for ax, vo, ttl, lvl in ((axs[0], vin - vc_dn, T('$D_1$ aşağı bakıyor', '$D_1$ pointing down'), -2), (axs[1], vin - vc_up, T('$D_1$ yukarı bakıyor', '$D_1$ pointing up'), 2)):
    ax.plot(t, vin, color='black', lw=1, ls='--'); ax.plot(t, vo, color=ACC, lw=2.4)
    ax.axhline(0, color='black', lw=.7); ax.axhline(lvl, color=ACC, lw=.6, ls=':'); clean(ax)
    ax.set_xticks([]); ax.set_xlabel(T('zaman', 'time')); ax.set_title(ttl, fontsize=11)
axs[0].set_yticks([-2, -1, 1, 2]); axs[0].set_yticklabels(['$-2V_0$', '$-V_0$', '$V_0$', '$2V_0$'])
axs[0].text(2.52, -.15, '$V_{in}$', fontsize=10, color='black'); axs[1].text(2.52, 1.0, '$V_{out}$', fontsize=10, color=ACC)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-12-kenet-egri{SUF}.svg"))

# 6) Gerilim katlayıcı devresi
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2.2)
d += elm.SourceSin().up(3).label('$V_{in}$', loc='bottom')
d += elm.Capacitor().right(2.4).label('$C_1$')
d += (A := elm.Dot().label('A', loc='top'))
d += elm.Diode().down(3).reverse().label('$D_1$', loc='bottom')
d += elm.Line().left(2.4)
d += elm.Diode().at(A.center).right(2.6).label('$D_2$')
d += (o := elm.Dot())
d += elm.Capacitor().down(3).label('$C_2$', loc='bottom')
d += elm.Line().left(2.6)
d += elm.Line().at(o.center).right(1.2); d += elm.Line().at((o.center[0], 0)).right(1.2)
outport(d, o.center[0] + 1.2, 3, 0)
save_sd(d, str(OUT / f"e1-12-katlayici-devre{SUF}.svg"))

# 7) Gerilim katlayıcı zaman yanıtı (ideal diyot, C1 = C2)
def doubler(vin, C1=1., C2=1., vd=0.):
    vc1 = 0.; vo = 0.; VA = np.zeros_like(vin); VO = np.zeros_like(vin)
    for i, v in enumerate(vin):
        va = v - vc1
        if va < -vd: va = -vd; vc1 = v - va
        if va - vd > vo:
            vnew = (C1 * va + C2 * (vo + vd)) / (C1 + C2)
            va = vnew; vo = vnew - vd; vc1 = v - va
        VA[i] = va; VO[i] = vo
    return VA, VO
t = np.linspace(0, 6, 6000); vin = -np.sin(2 * np.pi * t)
VA, VO = doubler(vin)
fig, ax = plt.subplots(figsize=(7.2, 3.2))
ax.plot(t, vin, color='black', lw=1, ls='--', label='$V_{in}$'); ax.plot(t, VA, color=COB, lw=1.4, label='$V_A$'); ax.plot(t, VO, color=ACC, lw=2.6, label='$V_{out}$')
for k, lv in enumerate([1, 1.5, 1.75]):
    ax.text(.75 + k, lv + .08, ['$V_0$', r'$\frac{3}{2}V_0$', r'$\frac{7}{4}V_0$'][k], fontsize=10, color=ACC, ha='center')
ax.axhline(2, color=ACC, lw=.6, ls=':'); ax.text(6.05, 2, '$2V_0$', fontsize=10, color=ACC, va='center')
ax.axhline(0, color='black', lw=.7); ax.set_yticks([-1, 0, 1]); ax.set_yticklabels(['$-V_0$', '0', '$V_0$']); ax.set_xticks([]); ax.set_xlabel(T('zaman', 'time'))
ax.legend(frameon=False, fontsize=10, loc='lower right', ncol=3); clean(ax); ax.set_ylim(-1.5, 2.4)
save_mpl(fig, str(OUT / f"e1-12-katlayici-zaman{SUF}.svg"))

# 8) Seviye kaydırıcı
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2.2)
d += elm.SourceSin().up(3).label('$V_{in}$', loc='bottom')
d += elm.Diode().right(2.4).label('$D_1$')
d += (n := elm.Dot())
d += elm.SourceI().down(3).label('$I_1$', loc='bottom')
d += elm.Line().left(2.4)
d += elm.Line().at(n.center).right(1.2); d += elm.Line().at((n.center[0], 0)).right(1.2)
outport(d, n.center[0] + 1.2, 3, 0)
save_sd(d, str(OUT / f"e1-12-seviye-devre{SUF}.svg"))
fig, ax = plt.subplots(figsize=(5.0, 2.5))
t = np.linspace(0, 2, 800); vin = 1.6 + np.sin(2 * np.pi * t)
ax.plot(t, vin, color='black', lw=1.4, ls='--', label='$V_{in}$'); ax.plot(t, vin - VD, color=ACC, lw=2.4, label='$V_{out} = V_{in} - V_{D,on}$')
ax.annotate('', (.75, .6 - VD), (.75, .6), arrowprops=dict(arrowstyle='<->', color='black', lw=1)); ax.text(.8, .25, '$V_{D,on}$', fontsize=10, va='center', ha='left', color='black')
ax.set_xticks([]); ax.set_yticks([]); ax.set_xlabel(T('zaman', 'time')); ax.legend(frameon=False, fontsize=9.5, loc='lower right', ncol=2, bbox_to_anchor=(1, -.05)); clean(ax); ax.set_ylim(-.4, 2.9)
save_mpl(fig, str(OUT / f"e1-12-seviye-egri{SUF}.svg"))
