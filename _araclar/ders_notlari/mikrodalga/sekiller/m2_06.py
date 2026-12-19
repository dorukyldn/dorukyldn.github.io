"""M2-06 şekilleri: çeyrek dalga dönüştürücü bant genişliği, paralel kısa devreli λ/4 saplama."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/mikrodalga/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GR = '#888888'


def dec(s): return s.replace('.', ',') if LANG == 'tr' else s
Z0, ZL = 50.0, 120.0
Zt = np.sqrt(Z0*ZL)
f = np.linspace(0.001, 2, 4001)
bl = np.pi/2*f

# 1) Çeyrek dalga dönüştürücü: |Γ| frekansa göre
Zin = Zt*(ZL + 1j*Zt*np.tan(bl))/(Zt + 1j*ZL*np.tan(bl))
G = np.abs((Zin - Z0)/(Zin + Z0))
G0 = (ZL - Z0)/(ZL + Z0)
fig, ax = plt.subplots(figsize=(6.4, 2.9))
ax.axvspan(0.857, 1.143, color=COB, alpha=0.10, lw=0)
ax.plot(f, G, color=COB, lw=1.8, label=dec(T('77.5 Ω çeyrek dalga dönüştürücü ile', 'with a 77.5 Ω quarter-wave transformer')))
ax.axhline(G0, color=ACC, lw=1.5, ls='--', label=dec(T('dönüştürücüsüz (Γ = 0.41)', 'no transformer (Γ = 0.41)')))
ax.axhline(0.1, color=GR, lw=0.6, ls=':')
ax.text(1.62, 0.07, dec('∣Γ∣ = 0.1'), fontsize=7.5, color=GR)
ax.text(1.0, 0.25, dec(T('%28.6 bant', '28.6% band')), fontsize=7.5, color=COB, ha='center')
ax.set_xlim(0, 2); ax.set_ylim(0, 0.5)
ax.set_xticks([0, 0.5, 1, 1.5, 2]); ax.set_xticklabels([dec(s) for s in ['0', '0.5', '1', '1.5', '2']])
ax.set_xlabel('f / f₀'); ax.set_ylabel(r'$|\Gamma|$  (50 Ω → 120 Ω)')
ax.legend(fontsize=7.5, frameon=False, loc='upper center', bbox_to_anchor=(0.5, 1.2), ncol=2)
ax.spines[['top', 'right']].set_visible(False)
save_mpl(fig, str(OUT / f"m2-06-ceyrek{SUF}.svg"))

# 2) Paralel kısa devreli λ/4 saplama: |S21|
f2 = np.linspace(0.001, 3, 6001)
b2 = np.pi/2*f2
with np.errstate(divide='ignore', invalid='ignore'):
    y = -1j/np.tan(b2)          # normalize saplama admitansı
    S21 = 2/(2 + y)
S21dB = 20*np.log10(np.maximum(np.abs(S21), 1e-6))
fig, ax = plt.subplots(figsize=(6.4, 2.8))
ax.plot(f2, S21dB, color=COB, lw=1.8)
for x0 in [1, 3]:
    ax.axvline(x0, color=GR, lw=0.6, ls=':')
ax.text(1.03, -38, T('λ/4: açık devre\ngibi, sinyal geçer', 'λ/4: looks open,\nsignal passes'), fontsize=7.5, color=GR)
ax.text(2.03, -38, T('λ/2: kısa devre,\nsinyal yansır', 'λ/2: short,\nsignal reflects'), fontsize=7.5, color=ACC)
ax.axvline(2, color=ACC, lw=0.6, ls=':')
ax.set_xlim(0, 3); ax.set_ylim(-42, 2)
ax.set_xticks([0, 1, 2, 3]); ax.set_xlabel(T('f / f₀  (f₀: saplamanın λ/4 olduğu frekans)', 'f / f₀  (f₀: stub is λ/4)'))
ax.set_ylabel(r'$|S_{21}|$ (dB)')
ax.spines[['top', 'right']].set_visible(False)
save_mpl(fig, str(OUT / f"m2-06-saplama{SUF}.svg"))
