"""M6-01 şekilleri: Foster reaktans teoremi, Hermitsel simetri, dalga kılavuzunda empedans tanımları."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/mikrodalga/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GR = '#888888'
import matplotlib.pyplot as plt

def dec(s): return s.replace('.', ',') if LANG == 'tr' else s
FMT = plt.FuncFormatter(lambda v, p: dec(f'{v:g}'))

# ---- 1) Foster: seri L1 + seri C1 + paralel (L2 || C2) tankı; normalize birimler
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.8, 2.9))
L1, C1, L2, C2 = 1.0, 1.0, 0.5, 0.5   # tank rezonansı w = 2
w = np.linspace(0.05, 4, 4000)
X = w*L1 - 1/(w*C1) + (w*L2)/(1 - w**2*L2*C2)
X[np.abs(np.diff(np.r_[X[0], X])) > 20] = np.nan
a1.plot(w, X, color=COB, lw=1.6); a1.axhline(0, color=GR, lw=0.6)
a1.axvline(2, color=ACC, lw=0.8, ls='--'); a1.text(2.06, 6.2, T('kutup', 'pole'), color=ACC, fontsize=7)
zs = [w[i] for i in range(1, len(w)) if np.isfinite(X[i]) and np.isfinite(X[i-1]) and X[i-1] < 0 <= X[i]]
for z in zs: a1.plot(z, 0, 'o', color='#111111', ms=4)
a1.text(0.3, 1.0, T('sıfırlar (●)', 'zeros (●)'), fontsize=7)
a1.set_ylim(-8, 8); a1.set_xlim(0, 4)
a1.set_xlabel(T('ω (normalize)', 'ω (normalised)'), fontsize=8); a1.set_ylabel('X(ω)', fontsize=8)
a1.xaxis.set_major_formatter(FMT); a1.yaxis.set_major_formatter(FMT); a1.tick_params(labelsize=7)
a1.set_title(T('Foster: kayıpsız ağda dX/dω > 0', 'Foster: dX/dω > 0 in a lossless network'), fontsize=8.5)
# Hermitsel simetri: seri R + L + C, R = 0.5
R = 0.5; ww = np.linspace(-3, 3, 2001); ww = ww[np.abs(ww) > 0.15]
Z = R + 1j*(ww*1.0 - 1/(ww*1.0))
G = (Z - 1)/(Z + 1)
a2.plot(ww, np.full_like(ww, R), color=COB, lw=1.5, label=T('R(ω): çift', 'R(ω): even'))
a2.plot(ww, Z.imag, color=ACC, lw=1.5, label=T('X(ω): tek', 'X(ω): odd'))
a2.plot(ww, np.abs(G), color='#111111', lw=1.2, ls='--', label=T('|Γ(ω)|: çift', '|Γ(ω)|: even'))
a2.axhline(0, color=GR, lw=0.6); a2.axvline(0, color=GR, lw=0.6)
a2.set_ylim(-4, 4); a2.set_xlim(-3, 3)
a2.set_xlabel(T('ω (normalize; negatif frekans dahil)', 'ω (normalised; incl. negative frequency)'), fontsize=8)
a2.xaxis.set_major_formatter(FMT); a2.yaxis.set_major_formatter(FMT); a2.tick_params(labelsize=7)
a2.legend(fontsize=6.8, frameon=False, loc='lower right')
a2.set_title(T('seri RLC: Z(−ω) = Z*(ω)', 'series RLC: Z(−ω) = Z*(ω)'), fontsize=8.5)
fig.tight_layout()
save_mpl(fig, str(OUT / f"m6-01-foster{SUF}.svg"))

# ---- 2) WR-90 TE10 için üç empedans tanımı
c = 299792458; a, b = 22.86e-3, 10.16e-3; fc = c/(2*a); eta = 376.73
f = np.linspace(7e9, 13e9, 300); Zte = eta/np.sqrt(1 - (fc/f)**2)
fig, ax = plt.subplots(figsize=(6.0, 2.8))
for k, lb, col, ls in ((2*b/a, 'Z_PV = (2b/a) Z_TE', COB, '-'), (np.pi*b/(2*a), 'Z_VI = (πb/2a) Z_TE', ACC, '-'),
                       (np.pi**2*b/(8*a), 'Z_PI = (π²b/8a) Z_TE', '#111111', '--')):
    ax.plot(f/1e9, k*Zte, color=col, lw=1.5, ls=ls, label=lb)
ax.plot(f/1e9, Zte, color=GR, lw=1.0, ls=':', label=T('Z_TE (dalga empedansı)', 'Z_TE (wave impedance)'))
ax.axvspan(8.2, 12.4, color=COB, alpha=0.07)
ax.set_xlabel(T('frekans (GHz)', 'frequency (GHz)'), fontsize=8); ax.set_ylabel(T('empedans (Ω)', 'impedance (Ω)'), fontsize=8)
ax.xaxis.set_major_formatter(FMT); ax.tick_params(labelsize=7); ax.set_ylim(0, 1000)
ax.legend(fontsize=6.8, frameon=False, loc='upper right')
ax.set_title(T('WR-90 TE₁₀: tanıma göre farklı "karakteristik empedans"', 'WR-90 TE₁₀: different "characteristic impedance" per definition'), fontsize=8.5)
fig.tight_layout()
save_mpl(fig, str(OUT / f"m6-01-tanimlar{SUF}.svg"))
if LANG == 'tr':
    zt = eta/np.sqrt(1 - (fc/10e9)**2); print('10GHz', zt, 2*b/a*zt, np.pi*b/(2*a)*zt, np.pi**2*b/(8*a)*zt); print('zeros', zs)
