"""M2-07 şekilleri: basamaklı hat ve geri yürüyen empedans dönüşümü; binom dönüştürücü."""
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
from math import comb

def zin(ZL, Zc, bl):
    t = np.tan(bl)
    return Zc*(ZL + 1j*Zc*t)/(Zc + 1j*ZL*t)

def gamma_exact(Zs, Z0, ZL, x):      # x = f/f0, her parça f0'da λ/4
    Z = np.full_like(x, ZL, dtype=complex)
    for Zc in reversed(Zs):
        Z = zin(Z, Zc, np.pi/2*x)
    return np.abs((Z - Z0)/(Z + Z0))

Z0, ZL, N = 50.0, 120.0, 3
lnr = np.log(ZL/Z0)
Zb = [Z0]
for n in range(N):
    Zb.append(Zb[-1]*np.exp(comb(N, n)/2**N*lnr))
Zsec = Zb[1:]
if __name__ == '__main__':
    print('binom', [round(z, 2) for z in Zsec])
x = np.linspace(0.001, 2, 4001)
g1 = gamma_exact([np.sqrt(Z0*ZL)], Z0, ZL, x)
g3 = gamma_exact(Zsec, Z0, ZL, x)
# küçük yansıma yaklaşımı
Gn = [(Zb[i+1]-Zb[i])/(Zb[i+1]+Zb[i]) for i in range(N)] + [(ZL-Zb[N])/(ZL+Zb[N])]
th = np.pi/2*x
g3a = np.abs(sum(G*np.exp(-2j*n*th) for n, G in enumerate(Gn)))
if __name__ == '__main__':
    for g, nm in [(g1, '1'), (g3, '3')]:
        m = x[g <= 0.1]; m = m[(m > 0.2) & (m < 1.8)]; print(nm, m.min(), m.max(), m.max()-m.min())
    print('Gn', Gn, 'max diff', np.max(np.abs(g3-g3a)))

# 1) Basamaklı hat ve geri yürüyüş
fig, ax = plt.subplots(figsize=(6.6, 2.4))
ws = [0.5, 0.25, 0.7, 0.4]; ls = [1.2, 1.0, 1.4, 1.1]
x0 = 0.6
ax.add_patch(plt.Rectangle((0, -0.15), x0, 0.3, color=GR, alpha=0.35, lw=0))
xs = [x0]
for i, (w, L) in enumerate(zip(ws, ls)):
    ax.add_patch(plt.Rectangle((xs[-1], -w/2), L, w, color=COB, alpha=0.18 + 0.08*i, lw=0))
    ax.text(xs[-1] + L/2, 0, f'$Z_{i+1}$', ha='center', va='center', fontsize=9)
    ax.text(xs[-1] + L/2, -0.52, f'$d_{i+1}$', ha='center', fontsize=8, color=GR)
    xs.append(xs[-1] + L)
ax.add_patch(plt.Rectangle((xs[-1], -0.3), 0.35, 0.6, fill=False, ec=ACC, lw=1.4))
ax.text(xs[-1] + 0.175, 0, '$Z_L$', ha='center', va='center', fontsize=9, color=ACC)
ax.text(0.3, 0.27, '$Z_0$', ha='center', fontsize=9)
lab = ["$Z_1'$", "$Z_2'$", "$Z_3'$", "$Z_4'$"]
for i, xp in enumerate(xs[:-1]):
    ax.plot([xp, xp], [-0.45, 0.62], color='#444444', lw=0.7, ls=':')
    ax.annotate('', xy=(xp + 0.35, 0.55), xytext=(xp, 0.55), arrowprops=dict(arrowstyle='->', color='#444444', lw=0.8))
    ax.text(xp + 0.04, 0.66, lab[i], fontsize=8.5)
ax.annotate('', xy=(xs[0] + 0.1, -0.78), xytext=(xs[-1], -0.78), arrowprops=dict(arrowstyle='->', color=ACC, lw=1.0))
ax.text((xs[0] + xs[-1])/2, -0.95, T('yükten başla, her parçada empedans dönüşümüyle geri yürü', 'start at the load, walk back with impedance transformation in each segment'),
        ha='center', fontsize=8, color=ACC)
ax.set_xlim(-0.05, xs[-1] + 0.45); ax.set_ylim(-1.05, 0.85); ax.axis('off')
save_mpl(fig, str(OUT / f"m2-07-basamak{SUF}.svg"))

# 2) Tek λ/4 ve üç parçalı binom dönüştürücü
fig, ax = plt.subplots(figsize=(6.4, 2.9))
ax.plot(x, g1, color=ACC, lw=1.5, ls='--', label=dec(T('tek λ/4 (77.5 Ω)', 'single λ/4 (77.5 Ω)')))
ax.plot(x, g3, color=COB, lw=1.8, label=dec(T('3 parçalı binom (55.8 / 77.5 / 107.6 Ω)', '3-section binomial (55.8 / 77.5 / 107.6 Ω)')))
ax.plot(x, g3a, color=GR, lw=1.0, ls=':', label=T('küçük yansıma yaklaşımı', 'small-reflection approximation'))
ax.axhline(0.1, color=GR, lw=0.6, ls=':')
ax.text(1.75, 0.11, dec('∣Γ∣ = 0.1'), fontsize=7.5, color=GR)
ax.set_xlim(0, 2); ax.set_ylim(0, 0.45)
ax.set_xticks([0, 0.5, 1, 1.5, 2]); ax.set_xticklabels([dec(s) for s in ['0', '0.5', '1', '1.5', '2']])
ax.set_xlabel('f / f₀'); ax.set_ylabel(r'$|\Gamma|$  (50 Ω → 120 Ω)')
ax.legend(fontsize=7.5, frameon=False, loc='upper center', bbox_to_anchor=(0.5, 1.27), ncol=2)
ax.spines[['top', 'right']].set_visible(False)
save_mpl(fig, str(OUT / f"m2-07-binom{SUF}.svg"))
