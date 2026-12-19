"""RF-11 şekilleri: dalganın ilk anda gördüğü eşdeğer, kafes diyagramı (50/200/50), yük gerilimi, kayıplı hatta Z0(f)."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
import schemdraw, schemdraw.elements as elm
schemdraw.use('matplotlib')
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/rfic/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GR = '#888888'
def num(x): return f'{x:+.3f}'.replace('.', ',' if LANG == 'tr' else '.').replace('-', '−')

# 1) İlk anda: kaynak Z0'a bakar
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=1.6)
d.add(elm.SourceV().up(2.2).at((0, 0)).label('$V$', loc='left'))
d.add(elm.Resistor().right(2.2).label('$R_S$')); d.add(elm.Dot(open=True))
d.add(elm.Label().at((2.2, 0.55 + 2.2)).label('$V^+$', color=ACC))
d.add(elm.Line().right(0.8)); d.add(elm.Resistor().down(2.2).label(T('$Z_0$ (direnç değil!)', '$Z_0$ (not a resistor!)'), loc='bottom'))
d.add(elm.Line().left(3.0))
d.add(elm.Label().at((8.4, 1.5)).label(r'$V^+=V\,\frac{Z_0}{R_S+Z_0}$', halign='left', color=COB))
d.add(elm.Label().at((8.4, 0.5)).label(T(r'$t=0^+$, geri dalga yok', r'$t=0^+$, no backward wave'), halign='left', fontsize=11))
save_sd(d, str(OUT / f"rf-11-baslangic{SUF}.svg"))

# 2) Kafes diyagramı RS=50, Z0=200, RL=50
RS, Z0, RL = 50.0, 200.0, 50.0
gS = (RS - Z0) / (RS + Z0); gL = (RL - Z0) / (RL + Z0)
w = [Z0 / (RS + Z0)]
for k in range(5): w.append(w[-1] * (gL if k % 2 == 0 else gS))
fig, ax = plt.subplots(figsize=(6.6, 4.6))
ax.plot([0, 0], [0, 5.4], color='#111111', lw=2.5); ax.plot([1, 1], [0, 5.4], color='#111111', lw=2.5)
for k in range(5):
    x0, x1 = (0, 1) if k % 2 == 0 else (1, 0); c = COB if k % 2 == 0 else ACC
    ax.annotate('', (x1, k + 1), (x0, k), arrowprops=dict(arrowstyle='->', color=c, lw=1.6))
    ax.text((x0 + x1) / 2 + (0.06 if k % 2 == 0 else -0.06), k + 0.5, num(w[k]) + ' V', color=c, ha='left' if k % 2 == 0 else 'right', va='center', fontsize=10.5)
ax.text(0, 5.6, T('Kaynak\n$R_S$ = 50 Ω', 'Source\n$R_S$ = 50 Ω'), ha='center', va='top', fontsize=10)
ax.text(1, 5.6, T('Yük\n$R_L$ = 50 Ω', 'Load\n$R_L$ = 50 Ω'), ha='center', va='top', fontsize=10)
ax.text(0.5, 5.6, T('hat, $Z_0$ = 200 Ω', 'line, $Z_0$ = 200 Ω'), ha='center', va='top', fontsize=10)
ax.text(1.05, 2.5, r'$\Gamma_L=-0.6$'.replace('.', '{,}' if LANG == 'tr' else '.'), fontsize=10, va='center'); ax.text(-0.05, 2.0, r'$\Gamma_S=-0.6$'.replace('.', '{,}' if LANG == 'tr' else '.'), fontsize=10, va='center', ha='right')
ax.set_ylim(6.4, -0.2); ax.set_xlim(-0.55, 1.55)
ax.set_yticks(range(6)); ax.set_yticklabels(['0', 'T', '2T', '3T', '4T', '5T'])
ax.set_xticks([]); ax.set_ylabel(T('zaman', 'time'))
for sp in ['top', 'right', 'bottom', 'left']: ax.spines[sp].set_visible(False)
save_mpl(fig, str(OUT / f"rf-11-kafes{SUF}.svg"))

# 3) Yük gerilimi: doğru hesap ve hocanın söylediği değerler
ww = [Z0 / (RS + Z0)]
for k in range(40): ww.append(ww[-1] * (gL if k % 2 == 0 else gS))
t, vL, cur = [0], [0.0], 0.0
for k in range(0, 40, 2):
    cur += ww[k] + ww[k + 1]; t.append(k + 1); vL.append(cur)
fig, ax = plt.subplots(figsize=(6.6, 3.4))
ax.step(t + [41], vL + [vL[-1]], where='post', color=COB, lw=2, label=T('doğru hesap', 'correct calculation'))
ax.plot([1.0, 3.0, 5.0], [0.32, 0.62, 0.44], 'x', color=ACC, ms=9, mew=2, label=T('derste söylenen', 'stated in lecture'))
ax.axhline(0.5, color=GR, lw=0.8, ls=':'); ax.text(11.8, 0.51, '0,5 V' if LANG == 'tr' else '0.5 V', ha='right', va='bottom', color=GR, fontsize=9)
ax.set_xlim(0, 12); ax.set_ylim(0, 0.7); ax.set_xticks(range(0, 13, 2)); ax.set_xticklabels(['0'] + [f'{k}T' for k in range(2, 13, 2)])
ax.set_ylabel('$v_L$ (V)'); ax.set_xlabel(T('zaman', 'time')); ax.grid(alpha=0.3); ax.legend(fontsize=9, loc='upper right')
save_mpl(fig, str(OUT / f"rf-11-yuk{SUF}.svg"))

# 4) Kayıplı hatta Z0(f): RF-10 örneği (L'=0.46 nH/mm, C'=94 fF/mm, R'=5.5 ohm/mm, G'=0)
Lp, Cp, Rp = 0.46e-6, 94e-12, 5.5e3
f = np.logspace(6, 11, 500); w_ = 2 * np.pi * f
Zc = np.sqrt((Rp + 1j * w_ * Lp) / (1j * w_ * Cp))
fig, axs = plt.subplots(1, 2, figsize=(8.4, 3.0))
axs[0].semilogx(f / 1e9, np.abs(Zc), color=COB, lw=2); axs[0].axhline(np.sqrt(Lp / Cp), color=GR, ls=':', lw=1)
axs[0].text(1e-3, np.sqrt(Lp / Cp) * 1.15, r"$\sqrt{L'/C'}$ ≈ 70 Ω", fontsize=9, color=GR)
axs[0].set_ylim(0, 400); axs[0].set_ylabel(r'$|Z_0|$ (Ω)')
axs[1].semilogx(f / 1e9, np.degrees(np.angle(Zc)), color=ACC, lw=2); axs[1].set_ylabel(T('$Z_0$ açısı (°)', '$Z_0$ angle (°)'))
for ax in axs: ax.set_xlabel(T('frekans (GHz)', 'frequency (GHz)')); ax.grid(alpha=0.3, which='both')
fig.tight_layout(); save_mpl(fig, str(OUT / f"rf-11-z0{SUF}.svg"))
