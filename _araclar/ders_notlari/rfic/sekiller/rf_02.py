"""RF-02 şekilleri: sıçrama (kafes) diyagramı, yükteki gerilimin zamanla değişimi, kayıpsız hat modeli."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
from fractions import Fraction as F
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/rfic/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""

def bounce(ZS, Z0, ZL, n):
    """Kaynak ve yükteki gerilim adımları (Fraction)."""
    gS, gL = F(ZS - Z0, ZS + Z0), F(ZL - Z0, ZL + Z0)
    v = F(Z0, ZS + Z0)
    waves = [v]
    for k in range(n):
        v = v * (gL if k % 2 == 0 else gS); waves.append(v)
    return waves, gS, gL

# 1) Kafes diyagramı: ZS=100, Z0=200, ZL=100
w, gS, gL = bounce(100, 200, 100, 5)
fig, ax = plt.subplots(figsize=(6.6, 4.6))
ax.plot([0, 0], [0, 5.4], color='currentColor' if False else '#111111', lw=2.5)
ax.plot([1, 1], [0, 5.4], color='#111111', lw=2.5)
for k in range(5):
    x0, x1 = (0, 1) if k % 2 == 0 else (1, 0)
    c = COB if k % 2 == 0 else ACC
    ax.annotate('', (x1, k + 1), (x0, k), arrowprops=dict(arrowstyle='->', color=c, lw=1.6))
    fr = w[k]
    ax.text((x0 + x1) / 2 + (0.06 if k % 2 == 0 else -0.06), k + 0.5, f'{fr.numerator}/{fr.denominator} V'.replace('-', '−'), color=c,
            ha='left' if k % 2 == 0 else 'right', va='center', fontsize=10.5)
ax.text(0, 5.6, T('Kaynak\n$Z_S$ = 100 Ω', 'Source\n$Z_S$ = 100 Ω'), ha='center', va='top', fontsize=10)
ax.text(1, 5.6, T('Yük\n$Z_L$ = 100 Ω', 'Load\n$Z_L$ = 100 Ω'), ha='center', va='top', fontsize=10)
ax.text(0.5, 5.6, T('hat, $Z_0$ = 200 Ω', 'line, $Z_0$ = 200 Ω'), ha='center', va='top', fontsize=10)
ax.text(1.05, 2.5, r'$\Gamma_L=-1/3$', fontsize=10, va='center'); ax.text(-0.05, 2.0, r'$\Gamma_S=-1/3$', fontsize=10, va='center', ha='right')
ax.set_ylim(6.4, -0.2); ax.set_xlim(-0.55, 1.55)
ax.set_yticks(range(6)); ax.set_yticklabels(['0', 'T', '2T', '3T', '4T', '5T'])
ax.set_xticks([]); ax.set_ylabel(T('zaman', 'time'))
for sp in ['top', 'right', 'bottom', 'left']: ax.spines[sp].set_visible(False)
save_mpl(fig, str(OUT / f"rf-02-kafes{SUF}.svg"))

# 2) Yükteki gerilim: uyumlu ve uyumsuz yük
fig, ax = plt.subplots(figsize=(6.6, 3.4))
for ZL, c, lab in [(200, COB, T('$Z_L$ = 200 Ω (uyumlu)', '$Z_L$ = 200 Ω (matched)')), (100, ACC, '$Z_L$ = 100 Ω'), (10000, '#888888', T('$Z_L$ ≈ açık devre', '$Z_L$ ≈ open'))]:
    ww, _, _ = bounce(100, 200, ZL, 40)
    t, vL, cur = [0], [0.0], 0.0
    for k in range(0, 40, 2):  # yük olayları: tek T katları
        cur += float(ww[k] + ww[k + 1]); t.append(k + 1); vL.append(cur)
    ax.step(t + [41], vL + [vL[-1]], where='post', color=c, lw=2, label=lab)
    vinf = ZL / (100 + ZL)
    ax.axhline(vinf, color=c, lw=0.7, ls=':')
ax.set_xlim(0, 12); ax.set_xticks(range(0, 13, 2)); ax.set_xticklabels(['0'] + [f'{k}T' for k in range(2, 13, 2)])
ax.set_ylabel(T('$v_L$ (V)', '$v_L$ (V)')); ax.set_xlabel(T('zaman', 'time')); ax.grid(alpha=0.3); ax.legend(fontsize=9, loc='lower right')
save_mpl(fig, str(OUT / f"rf-02-yuk-gerilimi{SUF}.svg"))
