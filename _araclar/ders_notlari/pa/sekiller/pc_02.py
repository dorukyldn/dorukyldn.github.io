"""PC-02 şekilleri: yük çekme eğrileri, nötrleme kapasitesi ile kazanç ve K, çok kesimli L uyumunda verim."""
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
R0 = 20.
def contour(k, b=0.0, n=60):
    """k kat güç veren yükler; b = w*Cout*Ropt (yük düzlemine taşıma)."""
    s = np.linspace(-1, 1, n)*np.sqrt(1 - k*k); z = np.concatenate([k + 1j*s, 1/(k + 1j*s)]); return R0/(1/z - 1j*b)
def smith(a):
    t = np.linspace(0, 2*np.pi, 300); a.plot(np.cos(t), np.sin(t), color='#111111', lw=1.2); a.plot([-1, 1], [0, 0], color=GR, lw=.7)
    for r in (.2, .5, 1, 2): a.plot((r + np.cos(t))/(1 + r), np.sin(t)/(1 + r), color=GR, lw=.6)
    for x in (.5, 1, 2):
        w = np.linspace(0, 60, 900) + 1j*x; g = (w - 1)/(w + 1); a.plot(g.real, g.imag, color=GR, lw=.6); a.plot(g.real, -g.imag, color=GR, lw=.6)
    a.set_aspect('equal'); a.axis('off')
def yfet(f, cn=0., gm=.06, cgs=60e-15, cgd=20e-15, rg=8., gds=5e-3, cds=40e-15):
    w = 2*np.pi*f; gg = 1/rg; y = np.zeros((2, 2), complex); yi = 1j*w*(cgs + cgd + cn); D = gg + yi; m = 1j*w*(cgd - cn)  # diferansiyel: Cn geri beslemeyi ters isaretle surer
    y[0, 0] = gg - gg*gg/D; y[0, 1] = -gg*m/D; y[1, 0] = (gm - m)*gg/D; y[1, 1] = gds + 1j*w*(cds + cgd + cn) + (gm - m)*m/D; return y
def kg(y):
    K = (2*y[0, 0].real*y[1, 1].real - (y[0, 1]*y[1, 0]).real)/abs(y[0, 1]*y[1, 0]); m = abs(y[1, 0]/y[0, 1]); return K, m*(K - np.sqrt(K*K - 1)) if K > 1 else m
def lsec(r, n, Q): q = np.sqrt(r**(1/n) - 1); return q, (1/(1 + q/Q))**n
if __name__ == '__main__':
    fig, ax = plt.subplots(1, 2, figsize=(9.4, 4.7))
    for a, b, t in ((ax[0], 0., T('akım kaynağı düzlemi', 'current generator plane')), (ax[1], .8, T('$C_{out}$ dışındaki düzlem', 'plane outside $C_{out}$'))):
        smith(a); a.set_title(t, fontsize=11)
        for d, c in ((1, ACC), (2, COB), (3, '#111111')):
            z = contour(10**(-d/10), b)/50; g = (z - 1)/(z + 1); a.plot(np.r_[g.real, g.real[:1]], np.r_[g.imag, g.imag[:1]], color=c, lw=2, label=f'−{d} dB')
        z = R0/(1 - 1j*b)/50; g = (z - 1)/(z + 1); a.plot(g.real, g.imag, 'o', color=ACC, ms=5)
    ax[0].legend(frameon=False, fontsize=10, loc='lower left', bbox_to_anchor=(-.1, -.06)); fig.tight_layout(); save_mpl(fig, str(OUT / f'pc-02-yuk{SUF}.svg'))
    c = np.linspace(0, 40, 401); f0 = 28e9; r = np.array([kg(yfet(f0, q*1e-15)) if abs(q - 20) > .04 else (np.nan, np.nan) for q in c]); fig, a = plt.subplots(1, 2, figsize=(9.4, 3.6)); a[0].plot(c, 10*np.log10(r[:, 1]), color=COB, lw=2.4); a[1].plot(c, np.minimum(r[:, 0], 6), color=ACC, lw=2.4); a[1].axhline(1, color=GR, ls='--', lw=1); a[1].set_ylim(0, 5); a[0].set_ylabel(T('kazanç, MAG ya da MSG (dB)', 'gain, MAG or MSG (dB)')); a[1].set_ylabel(T('kararlılık çarpanı K', 'stability factor K'))
    for q in a: q.set_xlabel(T('nötrleme kapasitesi $C_N$ (fF)', 'neutralization capacitor $C_N$ (fF)')); q.axvline(20, color=GR, lw=.8, ls=':')
    fig.tight_layout(); save_mpl(fig, str(OUT / f'pc-02-notr{SUF}.svg'))
    n = np.arange(1, 7); fig, a = plt.subplots(figsize=(7.4, 3.8))
    for rr, cc in ((4, GR), (10, COB), (18.9, ACC)): a.plot(n, [100*lsec(rr, k, 15)[1] for k in n], 'o-', color=cc, lw=2.2, label=T(f'dönüşüm oranı {dec(rr)}', f'transformation ratio {dec(rr)}'))
    a.set_xlabel(T('L kesimi sayısı', 'number of L sections')); a.set_ylabel(T('uyum ağının verimi (%)', 'network efficiency (%)')); a.legend(frameon=False, fontsize=10); fig.tight_layout(); save_mpl(fig, str(OUT / f'pc-02-l{SUF}.svg'))
    if LANG == 'tr':
        for q in (0, 10, 16, 18, 19.9, 22, 24): K, g = kg(yfet(f0, q*1e-15)); print('Cn', q, 'K', K, 'G', 10*np.log10(g))
        for rr in (4, 10, 18.9): print(rr, [(k, *(round(float(v), 3) for v in lsec(rr, k, 15))) for k in (1, 2, 3, 4)])
        print('1dB', (1 - 10**(-.05)), np.degrees(1 - 10**(-.05)), 'PAE carpan', 1 - .1, 1 - 10**(-.75), 2.3**2/2, 50/2.645)
