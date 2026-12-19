"""M1-13 şekilleri: arayüzde dalga genlikleri (hocanın 1/3–4/3 örneği), duran dalga zarfı, r/t/R/T eğrileri."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/mikrodalga/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GR = '#888888'
D = (lambda s: s.replace('.', ',')) if LANG == 'tr' else (lambda s: s)

# 1) Bileşen ve toplam alan zarfları: η1 = 1, η2 = 2
fig, axs = plt.subplots(1, 2, figsize=(7.2, 2.7), sharey=True)
for ax, (e1, e2) in zip(axs, [(1, 2), (2, 1)]):
    r = (e2-e1)/(e2+e1); t = 1+r
    b1 = 2*np.pi; b2 = 2*np.pi*1.5
    z1 = np.linspace(-2, 0, 500); z2 = np.linspace(0, 1.5, 300)
    E1 = np.abs(np.exp(-1j*b1*z1) + r*np.exp(1j*b1*z1)); H1 = np.abs(np.exp(-1j*b1*z1) - r*np.exp(1j*b1*z1))/e1
    ax.plot(z1, E1, color=COB, lw=1.6, label='|E|'); ax.plot(z1, H1, color=ACC, lw=1.4, ls='--', label='|H|')
    ax.plot(z2, np.full_like(z2, abs(t)), color=COB, lw=1.6); ax.plot(z2, np.full_like(z2, abs(t)/e2), color=ACC, lw=1.4, ls='--')
    ax.axvline(0, color=GR, lw=1)
    ax.set_title(D(f'η₂/η₁ = {e2/e1:g}:  r = {r:+.3f},  t = {t:.3f}'), fontsize=9)
    ax.text(-1.95, 1.75, T('ortam 1', 'medium 1'), fontsize=8, color=GR); ax.text(0.1, 1.75, T('ortam 2', 'medium 2'), fontsize=8, color=GR)
    ax.set_xlabel('z / λ₁'); ax.set_ylim(0, 1.95)
    ax.spines[['top', 'right']].set_visible(False)
axs[0].legend(fontsize=8, frameon=False, loc='lower left'); axs[0].set_ylabel(T('genlik (gelen E = 1)', 'amplitude (incident E = 1)'))
fig.tight_layout()
save_mpl(fig, str(OUT / f"m1-13-zarf{SUF}.svg"))

# 2) r, t, R, T
q = np.logspace(-2, 2, 400)
r = (q-1)/(q+1); t = 2*q/(q+1); R = r**2; Tt = 1-R
fig, ax = plt.subplots(figsize=(6.0, 2.9))
ax.semilogx(q, r, color=COB, lw=1.6, label='r')
ax.semilogx(q, t, color=ACC, lw=1.6, label='t')
ax.semilogx(q, R, color=COB, lw=1.0, ls=':', label='R = |r|²')
ax.semilogx(q, Tt, color=ACC, lw=1.0, ls=':', label='T = 1 − R')
ax.axhline(0, color=GR, lw=0.5); ax.axhline(1, color=GR, lw=0.5, ls='--'); ax.axvline(1, color=GR, lw=0.5, ls='--')
ax.text(12, 2.05, T('t > 1 olabilir', 't can exceed 1'), color=ACC, fontsize=8)
ax.set_xlabel('η₂ / η₁'); ax.set_ylim(-1.1, 2.3)
ax.legend(fontsize=8, frameon=False, loc='upper left', ncol=2); ax.spines[['top', 'right']].set_visible(False)
save_mpl(fig, str(OUT / f"m1-13-katsayi{SUF}.svg"))
