"""M2-02 şekilleri: koaksiyel hatta empedansa göre kayıp/gerilim/güç; bozulmasız hat."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/mikrodalga/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GR = '#888888'


Z0 = 50
d = np.linspace(0, 1, 1200)           # yükten uzaklık (λ)
bd = 2*np.pi*d
def zarf(ZL):
    G = 0j if ZL == Z0 else (-1 if ZL == 0 else (ZL-Z0)/(ZL+Z0))
    V = np.abs(1 + G*np.exp(-2j*bd)); I = np.abs(1 - G*np.exp(-2j*bd))
    return V, I

def dec(s): return s.replace('.', ',') if LANG == 'tr' else s

# 1) Farklı yükler için gerilim zarfı
fig, ax = plt.subplots(figsize=(6.4, 3.0))
yuk = [(0, T('kısa devre, Γ = −1', 'short, Γ = −1'), COB, '-'),
       (50/3, dec('16.7 Ω, Γ = −0.5'), ACC, '-'),
       (150, dec('150 Ω, Γ = +0.5'), ACC, '--'),
       (50+50j, dec('50 + j50 Ω, ∣Γ∣ = 0.45'), GR, '-.')]
for ZL, lb, c, ls in yuk:
    V, _ = zarf(ZL); ax.plot(-d, V, color=c, ls=ls, lw=1.6, label=lb)
ax.axhline(1, color='#444444', lw=0.6, ls=':')
ax.text(0.025, 1.04, 'Γ = 0', fontsize=8, color='#444444')
ax.axvline(0, color='#444444', lw=1.2)
ax.text(0.01, 1.9, T('yük', 'load'), fontsize=8)
ax.set_xlim(-1, 0.12); ax.set_ylim(0, 2.25)
ax.set_xticks([-1, -0.75, -0.5, -0.25, 0]); ax.set_xticklabels([dec(s) for s in ['−1', '−0.75', '−0.5', '−0.25', '0']])
ax.set_xlabel(T('yüke uzaklık  z / λ', 'distance from load  z / λ'))
ax.set_ylabel(r'$|V(z)|\,/\,|V_0^+|$')
ax.legend(fontsize=7.5, frameon=False, loc='upper center', bbox_to_anchor=(0.45, 1.22), ncol=2)
ax.spines[['top', 'right']].set_visible(False)
save_mpl(fig, str(OUT / f"m2-04-zarf{SUF}.svg"))

# 2) Karmaşık yükte gerilim ve akım zarfı birbirinin tersi
V, I = zarf(50+50j)
fig, ax = plt.subplots(figsize=(6.4, 2.8))
ax.fill_between(-d, -V, V, color=COB, alpha=0.12, lw=0)
ax.plot(-d, V, color=COB, lw=1.7, label=r'$|V|\,/\,|V_0^+|$')
ax.plot(-d, -V, color=COB, lw=1.7)
ax.plot(-d, I, color=ACC, lw=1.5, ls='--', label=r'$Z_0|I|\,/\,|V_0^+|$')
ax.plot(-d, -I, color=ACC, lw=1.5, ls='--')
dmin = 0.3381
for k in [0, 0.5]:
    x = -(dmin+k)
    if x > -1: ax.axvline(x, color=GR, lw=0.6, ls=':')
ax.annotate('', xy=(-0.3381, -1.85), xytext=(0, -1.85), arrowprops=dict(arrowstyle='<->', color=GR, lw=0.8))
ax.text(-0.17, -1.75, dec('0.338 λ'), fontsize=8, color=GR, ha='center')
ax.annotate('', xy=(-0.8381, 1.75), xytext=(-0.3381, 1.75), arrowprops=dict(arrowstyle='<->', color=GR, lw=0.8))
ax.text(-0.588, 1.82, 'λ/2', fontsize=8, color=GR, ha='center')
ax.axvline(0, color='#444444', lw=1.2)
ax.set_xlim(-1, 0.05); ax.set_ylim(-2.1, 2.25)
ax.set_xticks([-1, -0.75, -0.5, -0.25, 0]); ax.set_xticklabels([dec(s) for s in ['−1', '−0.75', '−0.5', '−0.25', '0']])
ax.set_xlabel(T('yüke uzaklık  z / λ   ($Z_L$ = 50 + j50 Ω, $Z_0$ = 50 Ω)', 'distance from load  z / λ   ($Z_L$ = 50 + j50 Ω, $Z_0$ = 50 Ω)'))
ax.legend(fontsize=8, frameon=False, loc='upper right', bbox_to_anchor=(1.0, 1.2), ncol=2)
ax.spines[['top', 'right']].set_visible(False)
save_mpl(fig, str(OUT / f"m2-04-vi{SUF}.svg"))
