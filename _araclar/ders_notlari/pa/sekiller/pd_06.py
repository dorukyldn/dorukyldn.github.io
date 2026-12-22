"""PD-06 şekilleri: hüzme oluşturma mimarileri, EIRP bütçesinde PA gücü, yörünge yüksekliğinin etkisi."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/pa/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GR = '#888888'
import matplotlib.pyplot as plt
import schemdraw, schemdraw.elements as elm
from matplotlib.ticker import FuncFormatter
def dec(v, p=None):
    s = f'{v:g}'; return s.replace('.', ',') if LANG == 'tr' else s
FMT = FuncFormatter(dec)
def pel(E, N, ge=5.): return E - 20*np.log10(N) - ge          # eleman başına güç (dBm)
def dc(E, N, eta, Po, ge=5.): return N*(10**((pel(E, N, ge) - 30)/10)/eta + Po)
RE, MU = 6371., 398600.
def cover(h, el=10.): e = np.radians(el); lam = np.arccos(RE*np.cos(e)/(RE + h)) - e; return 2/(1 - np.cos(lam)), RE*np.sin(lam)/np.cos(lam + e)
if __name__ == '__main__':
    fig, ax = plt.subplots(1, 3, figsize=(10.4, 3.9)); bx = lambda a, x, y, t, c, w=1.5: (a.add_patch(plt.Rectangle((x - w/2, y - .32), w, .64, fill=False, ec=c, lw=1.8)), a.text(x, y, t, ha='center', va='center', fontsize=9, color=c))
    ph, dg = T('faz', 'phase'), T('sayısal', 'digital')
    for a, t, m in zip(ax, (T('analog', 'analog'), T('sayısal', 'digital'), T('karma', 'hybrid')), (4, 1, 2)):
        a.axis('off'); a.set_xlim(-.3, 8.3); a.set_ylim(-.2, 6.4); a.set_title(t, fontsize=13)
        for k in range(4):
            x = 1 + 2*k; a.plot([x, x, x - .4, x + .4, x], [5.2, 5.6, 6.1, 6.1, 5.6], color='#111111', lw=1.5); bx(a, x, 4.9, 'PA', ACC)
            if m > 1: a.plot([x, x], [4.58, 4.02], color=GR, lw=1.3); bx(a, x, 3.7, ph, COB); a.plot([x, x], [3.38, 2.9], color=GR, lw=1.3)
            else: a.plot([x, x], [4.58, 1.92], color=GR, lw=1.3)
        for j in range(4//m):
            xs = [1 + 2*(j*m + i) for i in range(m)]; xc = np.mean(xs); a.plot([xs[0], xs[-1]], [2.9, 2.9], color=GR, lw=1.3) if m > 1 else None; a.plot([xc, xc], [2.9, 1.92], color=GR, lw=1.3); bx(a, xc, 1.6, 'DAC', COB); a.plot([xc, xc], [1.28, .72], color=GR, lw=1.3)
        a.add_patch(plt.Rectangle((.25, .08), 7.5, .64, fill=False, ec='#111111', lw=1.6)); a.text(4, .4, T('sayısal işleme', 'digital processing'), ha='center', va='center', fontsize=9)
    fig.tight_layout(); save_mpl(fig, str(OUT / f'pd-06-mimari{SUF}.svg'))
    N = np.unique(np.round(np.logspace(1, 3.3, 200))); fig, ax = plt.subplots(1, 2, figsize=(9.8, 3.8)); ax[0].semilogx(N, pel(60, N), color=ACC, lw=2.5, label=T('eleman başına', 'per element')); ax[0].semilogx(N, pel(60, N) + 10*np.log10(N), color=COB, lw=2.5, label=T('toplam', 'total')); ax[0].set_ylabel(T('PA çıkış gücü (dBm)', 'PA output power (dBm)')); ax[0].legend(frameon=False)
    for Po, c in ((.05, '#111111'), (.15, COB), (.4, ACC)): y = dc(60, N, .2, Po); ax[1].loglog(N, y, color=c, lw=2.4, label=T(f'eleman başına {dec(Po)} W ek', f'{dec(Po)} W extra per element')); i = np.argmin(y); ax[1].plot(N[i], y[i], 'o', color=c); print(Po, N[i], y[i], pel(60, N[i])) if LANG == 'tr' else None
    ax[1].set_ylim(10, 2000); ax[1].set_yticks([10, 100, 1000]); ax[1].set_yticklabels(['10', '100', '1000']); ax[1].set_ylabel(T('dizinin DC gücü (W)', 'DC power of the array (W)')); ax[1].legend(frameon=False, fontsize=9)
    for a in ax: a.set_xticks([10, 100, 1000]); a.set_xticklabels(['10', '100', '1000']); a.set_xlabel(T('eleman sayısı', 'number of elements'))
    fig.tight_layout(); save_mpl(fig, str(OUT / f'pd-06-eirp{SUF}.svg'))
    h = np.logspace(np.log10(400), np.log10(35786), 200); n, d = cover(h); fig, ax = plt.subplots(1, 2, figsize=(9.8, 3.7)); ax[0].loglog(h, 2*d/299792.458*1e3, color=COB, lw=2.5); ax[1].loglog(h, n, color=ACC, lw=2.5); ax[0].set_ylabel(T('yer-uydu-yer gecikmesi (ms)', 'ground-satellite-ground delay (ms)')); ax[1].set_ylabel(T('geometrik en az uydu', 'geometric minimum satellites')); ax[0].set_yticks([10, 100]); ax[0].set_yticklabels(['10', '100']); ax[1].set_yticks([1, 10, 100]); ax[1].set_yticklabels(['1', '10', '100'])
    for a in ax: a.set_xticks([500, 2000, 8000, 35786]); a.set_xticklabels(['500', '2000', '8000', '35 786']); a.minorticks_off(); a.set_xlabel(T('yörünge yüksekliği (km)', 'orbit altitude (km)'))
    fig.tight_layout(); save_mpl(fig, str(OUT / f'pd-06-yorunge{SUF}.svg'))
    if LANG == 'tr':
        print('10log640', 10*np.log10(640), '640 el:', pel(60, 640), pel(60, 640, 0), 'top', pel(60, 640, 0) + 10*np.log10(640))
        for H in (550, 1100, 8000, 20200, 35786): n, d = cover(H); print(H, 'uydu', n, 'd', d, 'ms', 2*d/299.792458, 'yol farki GEO', 20*np.log10(cover(35786)[1]/d), 'periyot dk', 2*np.pi*np.sqrt((RE + H)**3/MU)/60, 'dik gecikme', 2*H/299.792)
