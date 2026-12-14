"""E1-15 şekilleri: kutuplamasız ve kutuplamalı basit kuvvetlendirici, I_C-V_BE üzerinde çalışma noktaları, V_BE(t), geçiş iletkenliği (eğim) ve g_m-I_C."""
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
GRN = '#1f9e5a'; IS = 5e-16; VT = .026
ic = lambda v: IS * np.exp(v / VT)
def clean(ax):
    for s in ('top', 'right'): ax.spines[s].set_visible(False)

def amp(bias):
    d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
    d += (Q := elm.BjtNpn(circle=False).at((3, 2.2)).anchor('base'))
    d += elm.Line().at(Q.base).left(1.2)
    if bias:
        d += elm.SourceSin().down(1.1).label(T('mikrofon', 'mic'), loc='top')
        d += elm.Battery().down().reverse().toy(0).label('750 mV', loc='top')
    else:
        d += elm.SourceSin().down().toy(0).label(T('mikrofon', 'mic'), loc='top')
    d += elm.Line().right(Q.emitter[0] - Q.base[0] + 1.2)
    d += elm.Line().at(Q.emitter).toy(0)
    d += elm.Line().at(Q.collector).up(.7); d += elm.Line().right(2.0); d += (r := elm.Resistor().down().toy(0).label('$R_L$'))
    d += elm.Line().left(2.0)
    d += elm.Line().at((r.start[0], r.start[1])).right(1.1); d += elm.Dot(open=True); d += elm.Line().at((r.end[0], 0)).right(1.1); d += elm.Dot(open=True)
    d += elm.Label().at((r.start[0] + 1.35, r.start[1] / 2)).label('$V_{out}$', halign='left')
    d += elm.Label().at((r.start[0] + 1.25, r.start[1] - .35)).label('+'); d += elm.Label().at((r.start[0] + 1.25, .35)).label('−')
    return d
save_sd(amp(False), str(OUT / f"e1-15-kutuplamasiz{SUF}.svg"))
save_sd(amp(True), str(OUT / f"e1-15-kutuplamali{SUF}.svg"))

# Çalışma noktaları
fig, (a0, ax) = plt.subplots(1, 2, figsize=(7.4, 3.2), gridspec_kw=dict(width_ratios=[1, 1.25]))
v = np.linspace(0, .8, 800); a0.plot(v * 1e3, ic(v) * 1e3, color='black', lw=2)
a0.plot([0, 10], [0, 0], 'o', color=GRN, ms=5); a0.axvspan(740, 790, color=COB, alpha=.12)
a0.text(20, .5, T('0 → 10 mV:\nΔ$I_C$ ≈ 2,4×10$^{-16}$ A', '0 → 10 mV:\nΔ$I_C$ ≈ 2.4×10$^{-16}$ A'), fontsize=9.5, color=GRN)
a0.text(20, 5.2, '$I_S = 5\\times10^{-16}$ A', fontsize=9.5, color='black')
a0.set_xlabel('$V_{BE}$ (mV)'); a0.set_ylabel('$I_C$ (mA)'); a0.set_xlim(0, 800); a0.set_ylim(0, 5.8); a0.grid(alpha=.25); clean(a0)
v = np.linspace(.74, .79, 300); ax.plot(v * 1e3, ic(v) * 1e3, color='black', lw=2)
for v0, c, lbl in ((.75, COB, '750 → 760 mV'), (.77, ACC, '770 → 780 mV')):
    i0, i1 = ic(v0) * 1e3, ic(v0 + .01) * 1e3
    ax.plot([v0 * 1e3, (v0 + .01) * 1e3], [i0, i1], 'o', color=c, ms=5)
    ax.annotate('', ((v0 + .0115) * 1e3, i1), ((v0 + .0115) * 1e3, i0), arrowprops=dict(arrowstyle='<->', color=c, lw=1.2))
    dI = f'{(i1 - i0) * 1e3:.0f} µA'
    ax.text((v0 + .013) * 1e3, (i0 + i1) / 2, f'{lbl}\nΔ$I_C$ ≈ {dI}', va='center', fontsize=9.5, color=c)
ax.set_xlabel('$V_{BE}$ (mV)'); ax.set_xlim(740, 800); ax.set_ylim(0, 5.8); ax.grid(alpha=.25); clean(ax)
ax.set_title(T('yakın görünüm', 'zoomed in'), fontsize=10.5)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-15-calisma-noktasi{SUF}.svg"))

# V_BE(t)
fig, ax = plt.subplots(figsize=(5.4, 2.4))
t = np.linspace(0, 3, 900); sig = 10 * np.sin(2 * np.pi * t) * (.6 + .4 * np.sin(2 * np.pi * .37 * t + 1))
ax.plot(t, 750 + sig, color=ACC, lw=2.2); ax.axhline(750, color=COB, lw=1.2, ls='--'); ax.text(3.02, 750, T('kutuplama\n750 mV', 'bias\n750 mV'), va='center', fontsize=10, color=COB)
ax.set_ylabel('$V_{BE}$ (mV)'); ax.set_xticks([]); ax.set_xlabel(T('zaman', 'time')); ax.set_ylim(730, 768); clean(ax)
save_mpl(fig, str(OUT / f"e1-15-vbe-zaman{SUF}.svg"))

# Eğim ve g_m - I_C
fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.2, 3.0))
v = np.linspace(.70, .79, 300); a1.plot(v * 1e3, ic(v) * 1e3, color='black', lw=2)
for v0, c in ((.75, COB), (.77, ACC)):
    i0 = ic(v0); g = i0 / VT; vv = np.linspace(v0 - .012, v0 + .012, 10)
    a1.plot(vv * 1e3, (i0 + g * (vv - v0)) * 1e3, color=c, lw=2); a1.plot(v0 * 1e3, i0 * 1e3, 'o', color=c, ms=5)
    a1.text((v0 + .006) * 1e3 if v0 < .76 else (v0 - .004) * 1e3, i0 * 1e3 - .9 if v0 < .76 else i0 * 1e3 + .5, f'$g_m$ = {g * 1e3:.0f} mS', fontsize=10, color=c, ha='left' if v0 < .76 else 'right')
a1.set_xlabel('$V_{BE}$ (mV)'); a1.set_ylabel('$I_C$ (mA)'); a1.set_ylim(0, 6); a1.grid(alpha=.25); clean(a1)
a1.set_title(T('eğim = $g_m = dI_C/dV_{BE}$', 'slope = $g_m = dI_C/dV_{BE}$'), fontsize=11)
i = np.linspace(0, 4, 50); a2.plot(i, i / 26 * 1e3, color=ACC, lw=2.4)
a2.plot(1, 1 / 26 * 1e3, 'o', color=COB, ms=5); a2.text(1.15, 33, T('1 mA → 38 mS ≈ 1/(26 Ω)', '1 mA → 38 mS ≈ 1/(26 Ω)'), fontsize=9.5, color=COB)
a2.set_xlabel('$I_C$ (mA)'); a2.set_ylabel('$g_m$ (mS)'); a2.set_title('$g_m = I_C / V_T$', fontsize=11); a2.grid(alpha=.25); clean(a2); a2.set_xlim(0, 4); a2.set_ylim(0, 160)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-15-gm{SUF}.svg"))
