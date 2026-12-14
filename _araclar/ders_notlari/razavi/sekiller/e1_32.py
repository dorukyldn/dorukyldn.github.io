"""E1-32 şekilleri: kanal boyu modülasyonu, yükselteç denemeleri, çalışma noktası, zaman yanıtı ile I–V birleştirme, geçiş iletkenliği."""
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

# 1) Kanal boyu modülasyonu
lam = .1; v = np.linspace(0, 3, 400)
fig, ax = plt.subplots(figsize=(6.6, 3.0))
for vgs, c in ((1.1, COB), (1.4, GRN), (1.7, ACC)):
    vo = vgs - vth
    I = np.where(v < vo, k1 * (vo * v - v ** 2 / 2), k1 * vo ** 2 / 2) * (1 + lam * v)
    ax.plot(v, I * 1e3, color=c, lw=2, label=DEC(f'$V_{{GS}}$ = {vgs} V'))
    xe = np.linspace(-1 / lam, vo, 50); ax.plot(xe, k1 * vo ** 2 / 2 * (1 + lam * xe) * 1e3, color=c, lw=.8, ls=':')
ax.axvline(0, color='black', lw=.8); ax.plot(-1 / lam, 0, 'o', color=GRY)
ax.text(-1 / lam, .06, '$-1/\\lambda$', ha='center', fontsize=10, color=GRY)
ax.set_xlim(-10.5, 3.2); ax.set_ylim(0, 1.0)
ax.set_xlabel('$V_{DS}$ (V)'); ax.set_ylabel('$I_D$ (mA)'); ax.legend(fontsize=8.5, frameon=False, loc='upper left'); ax.grid(alpha=.25); clean(ax)
ax.set_title(DEC(T('$\\lambda$ = 0.1 V⁻¹ (abartılı): doymada eğim, uzantılar $-1/\\lambda$ noktasında buluşur', '$\\lambda$ = 0.1 V⁻¹ (exaggerated): slope in saturation, extensions meet at $-1/\\lambda$')), fontsize=9.5)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-32-clm{SUF}.svg"))

# 2) Yükselteç denemeleri (devre)
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
for i, (bat, ttl) in enumerate(((None, T('(1) yalnız mikrofon', '(1) microphone only')),
                                ('$V_{TH}$', T('(2) pil = $V_{TH}$', '(2) battery = $V_{TH}$')),
                                ('$V_0$', T('(3) pil $V_0 > V_{TH}$', '(3) battery $V_0 > V_{TH}$')))):
    x0 = i * 5.2
    M = Fet(d, (x0 + 2.4, 1.6))
    d.add(elm.Line().at(M.gate).left(.9))
    gx = M.gate[0] - .9; ys = M.source[1] - .4
    if bat:
        d.add(elm.Battery().down(1.1).reverse().label(bat, loc='top'))
        d.add(elm.SourceSin().down().toy(ys).label('mic', loc='top', color=ACC).color(ACC))
    else:
        d.add(elm.SourceSin().down().toy(ys).label('mic', loc='top', color=ACC).color(ACC))
    d.add(elm.Line().right().tox(M.source[0])); d.add(elm.Line().up().toy(M.source[1]))
    d.add(elm.Ground().at((M.source[0], ys)))
    d.add(elm.Resistor().at(M.drain).up(1.6).label('$R_L$', loc='bottom'))
    d.add(elm.Dot(open=True)); L(d, (M.drain[0] + .25, M.drain[1] + 1.95), '?', halign='left', color=GRY)
    d.add(elm.Line().at(M.drain).right(.6)); d.add(elm.Dot(open=True)); L(d, (M.drain[0] + .75, M.drain[1]), '$V_{out}$', halign='left')
    L(d, (x0 + 1.9, ys - 1.9), ttl, fontsize=10.5, color=GRY)
save_sd(d, str(OUT / f"e1-32-denemeler{SUF}.svg"))

# 3) Çalışma noktaları
vg = np.linspace(0, 1.1, 400); I = np.where(vg > vth, k1 * (vg - vth) ** 2 / 2, 0)
fig, axs = plt.subplots(1, 2, figsize=(9.4, 3.0), gridspec_kw=dict(width_ratios=[1, 1.35]))
ax = axs[0]; ax.plot(vg, I * 1e6, color=COB, lw=2)
for x, lbl, c in ((0, '1', GRY), (vth, '2', GRN), (.9, '3', ACC)):
    ax.plot(x, k1 * max(x - vth, 0) ** 2 / 2 * 1e6, 'o', color=c, ms=7); ax.text(x + .02, k1 * max(x - vth, 0) ** 2 / 2 * 1e6 + 8, lbl, color=c, fontsize=11)
ax.set_xlabel('$V_{GS}$ (V)'); ax.set_ylabel('$I_D$ (µA)'); ax.grid(alpha=.25); clean(ax)
ax.set_title(T('üç deneme, üç çalışma noktası', 'three attempts, three operating points'), fontsize=10)
ax = axs[1]
rows = [(T('deneme', 'attempt'), '$I_{D0}$', '$\\Delta I_D$ (±5 mV)', T('$R_L$ (50 mV için)', '$R_L$ (for 50 mV)')),
        ('1', '0', '0', '—'), ('2', '0', '12.5 nA', '4 MΩ'), ('3', '80 µA', '≈ 2 µA', '25 kΩ')]
for r, row in enumerate(rows):
    for c, t in enumerate(row):
        col = (GRY, GRY, GRN, ACC)[r] if c == 0 and r else 'black'
        ax.text(.0 + (0, .2, .42, .7)[c], .82 - r * .2, DEC(t) if r else t, fontsize=9.5, color=col, weight='bold' if r == 0 else 'normal')
ax.axhline(.74, xmin=0, xmax=1, color=GRY, lw=.8); ax.set_xlim(0, 1.05); ax.set_ylim(0, 1); ax.axis('off')
ax.set_title(DEC(T('$\\mu_n C_{ox}$ = 100 µA/V², $W/L$ = 10, $V_{TH}$ = 0.5 V, $V_0$ = 0.9 V', '$\\mu_n C_{ox}$ = 100 µA/V², $W/L$ = 10, $V_{TH}$ = 0.5 V, $V_0$ = 0.9 V')), fontsize=9)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-32-calisma{SUF}.svg"))

# 4) Zaman yanıtını I–V eğrisiyle birleştirme
fig = plt.figure(figsize=(6.6, 5.4)); gs = fig.add_gridspec(2, 2, width_ratios=[1, 1.15], height_ratios=[1, 1], wspace=.08, hspace=.08)
a1 = fig.add_subplot(gs[0, 0]); a2 = fig.add_subplot(gs[1, 0], sharex=a1); a3 = fig.add_subplot(gs[0, 1], sharey=a1)
V0, A = .9, .25; t = np.linspace(0, 2, 400); vgs = V0 + A * np.sin(2 * np.pi * t); idt = k1 * (vgs - vth) ** 2 / 2 * 1e6
a1.plot(vg, I * 1e6, color=COB, lw=2); a1.set_ylabel('$I_D$ (µA)'); a1.grid(alpha=.25); clean(a1); plt.setp(a1.get_xticklabels(), visible=False)
for vv in (V0 - A, V0, V0 + A):
    ii = k1 * (vv - vth) ** 2 / 2 * 1e6
    a1.plot([vv, vv], [0, ii], color=GRY, lw=.8, ls='--'); a1.plot([vv, 1.25], [ii, ii], color=GRY, lw=.8, ls='--')
a2.plot(vgs, t, color=ACC, lw=2); a2.invert_yaxis(); a2.axvline(V0, color=GRY, lw=.8, ls='--'); a2.text(V0 + .01, 1.98, '$V_0$', fontsize=10, color=GRY)
a2.set_xlabel('$V_{GS}$ (V)'); a2.set_ylabel(T('zaman ↓', 'time ↓')); a2.set_yticks([]); clean(a2); a2.set_xlim(0, 1.25)
a3.plot(t, idt, color=GRN, lw=2); a3.set_xlabel(T('zaman →', 'time →')); a3.set_xticks([]); clean(a3); plt.setp(a3.get_yticklabels(), visible=False); a3.grid(alpha=.25)
a3.set_title(T('$I_D(t)$: tepeler simetrik değil', '$I_D(t)$: peaks are not symmetric'), fontsize=9.5)
fig.text(.70, .40, T('$V_{GS}(t) = V_0 + v_{mic}(t)$,\n90° döndürülmüş', '$V_{GS}(t) = V_0 + v_{mic}(t)$,\nrotated 90°'), fontsize=9.5, color=ACC, ha='center')
fig.text(.70, .25, DEC(T('genlik abartılı:\n±0.25 V\n(gerçekte ±5 mV)', 'amplitude exaggerated:\n±0.25 V\n(really ±5 mV)')), fontsize=9.5, color=GRY, ha='center')
save_mpl(fig, str(OUT / f"e1-32-zaman{SUF}.svg"))

# 5) Geçiş iletkenliği
fig, axs = plt.subplots(1, 2, figsize=(8.2, 3.0))
ax = axs[0]; ax.plot(vg, I * 1e6, color=COB, lw=2)
for x, c in ((.7, GRN), (1.0, ACC)):
    y = k1 * (x - vth) ** 2 / 2 * 1e6; g = k1 * (x - vth) * 1e6; xx = np.array([x - .18, x + .12])
    ax.plot(xx, y + g * (xx - x), color=c, lw=1.6); ax.plot(x, y, 'o', color=c)
    ax.text(x + .06, y - 12, DEC(f'$g_m$ = {g / 1000:.1f} mS'), fontsize=9, color=c, ha='left')
ax.set_xlabel('$V_{GS}$ (V)'); ax.set_ylabel('$I_D$ (µA)'); ax.grid(alpha=.25); clean(ax); ax.set_ylim(0, 140)
ax.set_title(T('$g_m$ = eğrinin eğimi', '$g_m$ = slope of the curve'), fontsize=10)
ax = axs[1]; ax.plot(vg, np.where(vg > vth, k1 * (vg - vth), 0) * 1e3, color=ACC, lw=2)
ax.axvline(vth, color=GRY, ls='--', lw=1); ax.text(vth + .02, .5, '$V_{TH}$', color=GRY, fontsize=10)
ax.set_xlabel('$V_{GS}$ (V)'); ax.set_ylabel('$g_m$ (mS)'); ax.grid(alpha=.25); clean(ax)
ax.set_title(T('$g_m = \\mu_n C_{ox}(W/L)(V_{GS} - V_{TH})$', '$g_m = \\mu_n C_{ox}(W/L)(V_{GS} - V_{TH})$'), fontsize=10)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-32-gm{SUF}.svg"))
