"""PD-05 şekilleri: 140 GHz GaN transistöründe endüktif dejenerasyon ve nötrleştirme, K = 1 sınırı, kat kazancı ve kayba göre PAE."""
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
P0 = dict(gm=.075, Cgs=85e-15, Cgd=16e-15, Cds=26e-15, Ri=2., gd=3e-3, Rg=1.5, Rs=1., Rd=1.5, tau=.35e-12)        # 150 um, VARSAYIM
def zmat(f, Ls=0., Cn=0., **k):
    p = {**P0, **k}; s = 2j*np.pi*np.atleast_1d(np.asarray(f, float)); d = 1 + s*p['Cgs']*p['Ri']; G = p['gm']*np.exp(-s*p['tau'])/d
    Y = np.moveaxis(np.array([[s*p['Cgs']/d + s*p['Cgd'], -s*p['Cgd']], [G - s*p['Cgd'], p['gd'] + s*(p['Cds'] + p['Cgd'])]]), -1, 0); Z = np.linalg.inv(Y) + p['Rs']
    Z[:, 0, 0] += p['Rg']; Z[:, 1, 1] += p['Rd']; Z += (s*Ls)[:, None, None]
    if Cn: Y = np.linalg.inv(Z); y = -s*Cn; Y[:, 0, 0] += y; Y[:, 1, 1] += y; Y[:, 0, 1] -= y; Y[:, 1, 0] -= y; Z = np.linalg.inv(Y)
    return Z
def figs(Z):
    """K, en büyük kazanç (K<1 ise MSG) ve Mason U."""
    a, b, c, d = Z[:, 0, 0], Z[:, 0, 1], Z[:, 1, 0], Z[:, 1, 1]; r = a.real*d.real; K = (2*r - (b*c).real)/abs(b*c); m = abs(c/b)
    return K, np.where(K > 1, m*(K - np.sqrt(np.maximum(K**2 - 1, 0))), m), abs(c - b)**2/(4*(r - b.real*c.real))
def dB(x): return 10*np.log10(x)
if __name__ == '__main__':
    f = np.linspace(60e9, 220e9, 641); g = f/1e9; fig, ax = plt.subplots(1, 2, figsize=(9.8, 3.9), sharey=True); C = ('#111111', GR, COB, ACC)
    for L, c in zip((0, 4, 8, 12), C): ax[0].plot(g, dB(figs(zmat(f, L*1e-12))[1]), color=c, lw=2.2, label=f'{L} pH')
    for n, c in zip((0, 5, 10, 15), C): ax[1].plot(g, dB(figs(zmat(f, 0, n*1e-15))[1]), color=c, lw=2.2, label=f'{n} fF')
    ax[0].set_title(T('kaynak endüktansı', 'source inductance'), fontsize=12); ax[1].set_title(T('nötrleştirme kapasitesi', 'neutralization capacitance'), fontsize=12); ax[0].set_ylabel(T('en büyük kazanç (dB)', 'maximum gain (dB)'))
    for a in ax: a.axvline(140, color=GR, ls='--', lw=1); a.set_xlabel(T('frekans (GHz)', 'frequency (GHz)')); a.legend(frameon=False, fontsize=10); a.set_ylim(0, 16)
    fig.tight_layout(); save_mpl(fig, str(OUT / f'pd-05-kazanc{SUF}.svg'))
    F = 140e9; fig, a = plt.subplots(figsize=(7.4, 4)); Ls = np.linspace(0, 40e-12, 1601); Cn = np.linspace(0, 40e-15, 1601); RL = [figs(zmat(F, x)) for x in Ls]; RC = [figs(zmat(F, 0, x)) for x in Cn]; out = {}
    for nm, X, R, c in ((T('kaynak endüktansı', 'source inductance'), Ls, RL, ACC), (T('nötrleştirme', 'neutralization'), Cn, RC, COB)):
        K = np.array([r[0][0] for r in R]); G = dB(np.array([r[1][0] for r in R])); j = np.argmax(K); i = j + np.argmax(K[j:] < 1); out[nm] = (X, K, G, i); e = i + 1; a.plot(K[:e], G[:e], color=c, lw=2.6, ls='-' if c == ACC else '--', label=nm)
    U = figs(zmat(F))[2][0]; lim = dB(2*U - 1 + 2*np.sqrt(U*(U - 1))); a.axhline(lim, color='#111111', lw=1, ls=':', label=T('kayıpsız gömme sınırı', 'lossless embedding limit')); a.set_xlabel('K'); a.set_ylabel(T('en büyük kazanç, 140 GHz (dB)', 'maximum gain, 140 GHz (dB)')); a.legend(frameon=False); fig.tight_layout(); save_mpl(fig, str(OUT / f'pd-05-k{SUF}.svg'))
    G = np.linspace(2, 12, 200); q = 10**(G/10); fig, a = plt.subplots(figsize=(7.4, 3.9)); pae = lambda eta, Lo, Li, Ls_, q, n: chain(eta, Lo, Li, Ls_, q, n)
    def chain(eta, Lo, Li, Lm, q, n):
        """Son kat 1 birim güç; her sürücü aynı verimle, bir önceki katın girişini üretir."""
        p = 1.; dc = 0.; l = lambda x: 10**(-x/10)
        for k in range(n): dc = dc + p/eta; p = p/q; p = p/l(Lm) if k < n - 1 else p/l(Li)
        return 100*(l(Lo) - p)/dc
    for n, Lo, Li, c, ls, t in ((1, 0, 0, '#111111', '-', T('kayıpsız', 'lossless')), (2, 1.2, 0, COB, '-', T('iki kat + çıkış balunu', 'two stages + output balun')), (2, 1.2, 1.5, ACC, '-', T('+ giriş balunu ve ara uyum', '+ input balun and interstage'))): a.plot(G, chain(.177, Lo, Li, .5 if Lo else 0, q, n), color=c, ls=ls, lw=2.4, label=t)
    a.set_ylim(0, 20); a.set_xlabel(T('kat başına kazanç (dB)', 'gain per stage (dB)')); a.set_ylabel('PAE (%)'); a.legend(frameon=False, fontsize=10); fig.tight_layout(); save_mpl(fig, str(OUT / f'pd-05-pae{SUF}.svg'))
    if LANG == 'tr':
        k, m, u = figs(zmat(f)); print('fmax U', g[np.argmin(abs(u - 1))], 'U140', dB(U), 'lim', lim, 'K140', figs(zmat(F))[0], 'G140', dB(figs(zmat(F))[1])); print('fmax genis', [x for x in range(150, 900, 10) if figs(zmat(x*1e9))[2][0] < 1][:1])
        for nm, (X, K, Gx, i) in out.items(): print(nm, 'K=1 icin', X[i], Gx[i], 'K0', K[0])
        for L in (0, 4, 8, 12): r = figs(zmat(F, L*1e-12)); print('Ls', L, r[0], dB(r[1]))
        for n in (0, 5, 10, 15): r = figs(zmat(F, 0, n*1e-15)); print('Cn', n, r[0], dB(r[1]))
        for x in (4, 5, 6, 7, 8): print('PAE', x, [round(chain(.177, a_, b, c, 10**(x/10), n), 1) for n, a_, b, c in ((1, 0, 0, 0), (2, 1.2, 0, 0), (2, 1.2, 1.5, .5), (3, 1.2, 1.5, .5))])
