"""PC-04 şekilleri: faz dışı sürmede yük yörüngeleri, ideal geri çekilme verimi, kırpılan akım ve ikinci harmonikli verim."""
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
from pc_02 import smith
N = 6; TH = np.linspace(-np.pi, np.pi, 4001)[:-1]
def adm(p, xr): return 2*np.sin(p)**2 + 1j*(np.sin(2*p) - 1/xr)    # Y1*R; Y2 eşleniği
def wave(v1, v2=0.): u = v1*np.cos(TH) - v2*np.cos(2*TH); return np.maximum(np.cos(TH), 0)*(1 - u**N), 1 - u
def harm(i, n): return i.mean() if n == 0 else 2*np.mean(i*np.cos(n*TH))
def opt2(v1):
    """ikinci harmonik akımını sıfırlayan v2 (yoksa 0)."""
    f = lambda q: harm(wave(v1, q)[0], 2)
    if f(0) > 0: return 0.
    lo, hi = 0., v1/2
    if f(hi) < 0: return hi
    for _ in range(40): m = (lo + hi)/2; lo, hi = (m, hi) if f(m) < 0 else (lo, m)
    return lo
def curve(V, h2=False):
    o = []
    for v in V:
        i, _ = wave(v, opt2(v) if h2 else 0.); i1, i0 = harm(i, 1), harm(i, 0)
        if i1 > 0.004: o.append((10*np.log10(v*i1/.5), 50*v*i1/i0, v/i1/2))
    return np.array(o)
if __name__ == '__main__':
    fig, ax = plt.subplots(1, 2, figsize=(9.4, 4.7)); p = np.linspace(.02, np.pi/2, 200)
    for a, x in zip(ax, (1., 1.3)):
        smith(a); a.set_title(f'$X/R$ = {dec(x)}', fontsize=11)
        for s, c, l in ((1, COB, T('1. transistör', 'transistor 1')), (-1, ACC, T('2. transistör', 'transistor 2'))): y = adm(p, x); y = y.real + 1j*s*y.imag; g = (1 - y)/(1 + y); a.plot(g.real, g.imag, color=c, lw=2.4, label=l); a.plot(g.real[-1], g.imag[-1], 'o', color=c, ms=5)
    ax[0].legend(frameon=False, fontsize=10, loc='lower left', bbox_to_anchor=(-.1, -.06)); fig.tight_layout(); save_mpl(fig, str(OUT / f'pc-04-yorunge{SUF}.svg'))
    fig, a = plt.subplots(figsize=(7.8, 4)); b = 20*np.log10(np.sin(p))
    for x, c, l in ((1e9, GR, T('reaktans yok (= B sınıfı)', 'no reactance (= class B)')), (1., COB, '$X/R$ = 1'), (1.3, ACC, f'$X/R$ = {dec(1.3)}'), (3., '#111111', '$X/R$ = 3')): y = adm(p, x); a.plot(b, 78.5*y.real/abs(y), color=c, lw=2.2, label=l)
    a.set_xlim(-15, 0); a.set_ylim(0, 85); a.set_xlabel(T('tepe güce göre çıkış (dB)', 'output relative to peak power (dB)')); a.set_ylabel(T('verim (%)', 'efficiency (%)')); a.legend(frameon=False, fontsize=10, loc='lower right'); fig.tight_layout(); save_mpl(fig, str(OUT / f'pc-04-ideal{SUF}.svg'))
    V = np.linspace(.2, 1.35, 231); c1 = curve(V); c2 = curve(np.linspace(.2, 1.9, 341), True); fig, ax = plt.subplots(1, 2, figsize=(9.6, 3.8)); t = np.degrees(TH)
    for v, c, h in ((.7, GR, 0), (1., COB, 0), (1.3, ACC, 1)): i, u = wave(v, opt2(v) if h else 0.); ax[0].plot(t, i, color=c, lw=2, label=(f'$V_1$ = {dec(v)}' + (T(', 2. harmonikle', ', with 2nd harmonic') if h else '')))
    ax[0].set_xlim(-100, 100); ax[0].set_xlabel(T('açı (derece)', 'angle (degrees)')); ax[0].set_ylabel(T('drain akımı ($I_{max}$)', 'drain current ($I_{max}$)')); ax[0].legend(frameon=False, fontsize=9, loc='upper left'); ax[0].set_ylim(None, 1.35)
    ax[1].plot(c1[:, 0], c1[:, 1], color=COB, lw=2.4, label=T('sinüs gerilim', 'sinusoidal voltage')); ax[1].plot(c2[:, 0], c2[:, 1], color=ACC, lw=2, ls='--', label=T('2. harmonik serbest', '2nd harmonic allowed')); ax[1].set_xlim(-12, 1); ax[1].set_ylim(0, 95); ax[1].set_xlabel(T('çıkış gücü (dB, ideal B sınıfına göre)', 'output power (dB, relative to ideal class B)')); ax[1].set_ylabel(T('verim (%)', 'efficiency (%)')); ax[1].legend(frameon=False, fontsize=10, loc='lower left'); fig.tight_layout(); save_mpl(fig, str(OUT / f'pc-04-kirpma{SUF}.svg'))
    if LANG == 'tr':
        for x in (1., 1.3, 3.):
            q = .5*np.arcsin(1/x); g = 2*np.sin(np.array([q, np.pi/2 - q]))**2; print(x, 'gercel G', g, 'dB', 10*np.log10(g/2), 'tepe verim', 78.5*2/abs(2 - 1j/x)); pp = np.arcsin(10**(-np.array([3, 6, 8, 10])/20)); y = adm(pp, x); print('  3 6 8 10 dB', 78.5*y.real/abs(y))
        for n, c in (('sin', c1), ('h2', c2)):
            k = c[:, 1].argmax(); m = c[:, 0].argmax(); print(n, 'max eta', c[k], 'max P', c[m])
            for d in (0, 3, 6, 8, 10): s = c[m:]; j = abs(s[:, 0] - (c[m, 0] - d)).argmin(); print('   ', d, s[j])
        for v in (.9, 1., 1.1, 1.3, 1.6): print(v, opt2(v), harm(wave(v)[0], 2))
        for G in (10, 15, 20): print(G, 60*(1 - 10**(-G/10)), 60*(1 - 10**(-(G - 8)/10)))
