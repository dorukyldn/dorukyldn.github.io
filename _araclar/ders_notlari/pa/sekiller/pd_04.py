"""PD-04 şekilleri: bit başına enerji, geri besleme kapasitesi ve kaskod, çok katlı zincirin verimi."""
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
from pd_05 import zmat, figs, dB
def y2(Z): return np.linalg.inv(Z)
def cascode(f, Cx=8e-15, **k):
    """Kaynak ortak + kapı ortak; ikinci kapı ideal topraklı, ara düğümde Cx."""
    Z = zmat(f, **k); y = y2(Z); s = 2j*np.pi*np.atleast_1d(f); Y = np.zeros((len(Z), 3, 3), complex)
    Y[:, 0, 0] += y[:, 0, 0]; Y[:, 0, 1] += y[:, 0, 1]; Y[:, 1, 0] += y[:, 1, 0]; Y[:, 1, 1] += y[:, 1, 1] + s*Cx      # 0 giriş, 1 ara, 2 çıkış
    a, b, c, d = y[:, 0, 0], y[:, 0, 1], y[:, 1, 0], y[:, 1, 1]; Y[:, 1, 1] += a + b + c + d; Y[:, 1, 2] -= b + d; Y[:, 2, 1] -= c + d; Y[:, 2, 2] += d
    return np.linalg.inv(Y)[:, ::2, ::2]
def chain(eta, q, n, Lm=1., Lo=.7):
    p = 1.; dc = 0.; l = 10**(-Lm/10)
    for k in range(n): dc += p/eta; p = p/q/l
    return 100*(10**(-Lo/10) - p)/dc
if __name__ == '__main__':
    B = np.logspace(-1, 1.7, 100); fig, a = plt.subplots(figsize=(7.4, 3.9)); E = lambda e, b: .1/e/(4*b*1e9)*1e12
    for e, c in ((.4, '#111111'), (.1, COB), (.02, ACC)): a.loglog(B, E(e, B), color=c, lw=2.4, label=T(f'verim %{int(e*100)}', f'efficiency {int(e*100)}%'))
    a.plot([.8, 16], [E(.4, .8), E(.02, 16)], 'o', color=GR); a.set_xticks([.1, 1, 10]); a.set_xticklabels([dec(.1), '1', '10']); a.set_yticks([1, 10, 100, 1000]); a.set_yticklabels(['1', '10', '100', '1000']); a.set_xlabel(T('işaret bandı (GHz)', 'signal bandwidth (GHz)')); a.set_ylabel(T('bit başına enerji (pJ)', 'energy per bit (pJ)')); a.legend(frameon=False); fig.tight_layout(); save_mpl(fig, str(OUT / f'pd-04-enerji{SUF}.svg'))
    f = np.linspace(20e9, 220e9, 801); g = f/1e9; fig, ax = plt.subplots(1, 2, figsize=(9.8, 3.9), sharey=True)
    for c_, c in ((24, GR), (16, COB), (10, ACC)): ax[0].plot(g, dB(figs(zmat(f, Cgd=c_*1e-15))[1]), color=c, lw=2.2, label=f'$C_{{gd}}$ = {c_} fF')
    ax[1].plot(g, dB(figs(zmat(f))[1]), color=COB, lw=2.4, label=T('kaynak ortak', 'common source')); ax[1].plot(g, dB(figs(cascode(f))[1]), color=ACC, lw=2.4, label=T('kaskod', 'cascode')); ax[0].set_ylabel(T('en büyük kazanç (dB)', 'maximum gain (dB)')); ax[0].set_ylim(0, 40)
    for a in ax: a.set_xlabel(T('frekans (GHz)', 'frequency (GHz)')); a.legend(frameon=False, fontsize=11)
    fig.tight_layout(); save_mpl(fig, str(OUT / f'pd-04-kazanc{SUF}.svg'))
    G = np.linspace(1.5, 12, 200); fig, a = plt.subplots(figsize=(7.4, 3.9))
    for n, c in ((1, '#111111'), (2, GR), (4, COB), (8, ACC)): a.plot(G, np.maximum(chain(.35, 10**(G/10), n), 0), color=c, lw=2.4, label=T(f'{n} kat', f'{n} stage' + 's'*(n > 1)))
    a.set_ylim(0, 32); a.set_xlabel(T('kat başına transistör kazancı (dB)', 'transistor gain per stage (dB)')); a.set_ylabel('PAE (%)'); a.legend(frameon=False); fig.tight_layout(); save_mpl(fig, str(OUT / f'pd-04-zincir{SUF}.svg'))
    if LANG == 'tr':
        print('E', E(.4, .8), E(.02, 16), E(.1, 4), E(.02, .8))
        for F in (28e9, 78e9, 140e9, 190e9): print(F/1e9, 'Cgd', [(c_, round(dB(figs(zmat(F, Cgd=c_*1e-15))[1])[0], 1), round(figs(zmat(F, Cgd=c_*1e-15))[0][0], 2)) for c_ in (24, 16, 10)], 'casc', dB(figs(cascode(F))[1]).round(1), figs(cascode(F))[0].round(2))
        for x in (3, 4, 5, 6, 8, 10): print(x, [round(chain(.35, 10**(x/10), n), 1) for n in (1, 2, 4, 8)], '20 dB icin kat', np.ceil(20.7/(x - 1)))
