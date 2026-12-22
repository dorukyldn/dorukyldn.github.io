"""PG-04 şekilleri: f/f_max'a göre kazanç ve PAE, düzgün olmayan dağıtılmış PA, birleştirme kaybı."""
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
def ln(a, *p, c='#111111', w=1.6): a.plot([q[0] for q in p], [q[1] for q in p], color=c, lw=w)
if __name__ == '__main__':
    r = np.linspace(.03, .95, 300); G = (1/r)**2; fig, ax = plt.subplots(1, 2, figsize=(9.6, 3.7)); ax[0].plot(r, 10*np.log10(G), color=COB, lw=2.4); ax[0].set_ylabel(T('en yüksek kazanç (dB)', 'maximum gain (dB)')); ax[0].set_ylim(0, 25)
    for gc, c, l in ((0, GR, T('kazancın tamamı', 'all of the gain')), (3, ACC, T('3 dB sıkışma', '3 dB compression'))): g = G/10**(gc/10); ax[1].plot(r, np.maximum(60*(1 - 1/g), 0), color=c, lw=2.4, label=l)
    for x in ax:
        x.set_xlabel('$f/f_{max}$'); x.xaxis.set_major_formatter(FMT)
        for q in (1/3, .5): x.axvline(q, color=GR, lw=.9, ls='--')
    ax[1].set_ylabel(T('PAE (%), drain verimi %60', 'PAE (%), 60% drain efficiency')); ax[1].set_ylim(0, 65); ax[1].legend(frameon=False, fontsize=10); fig.tight_layout(); save_mpl(fig, str(OUT / f'pg-04-kazanc{SUF}.svg'))
    # NDPA
    fig, a = plt.subplots(figsize=(9.6, 4)); a.axis('off'); a.set_xlim(0, 100); a.set_ylim(0, 42); X = [20, 40, 60, 80]; Z = [100, 50, 33, 25]
    a.text(1, 34, T('drain hattı', 'drain line'), fontsize=10, color=ACC); a.text(1, 7, T('geçit hattı', 'gate line'), fontsize=10, color=COB); ln(a, (6, 11), (80, 11), c=COB); a.text(1, 11, T('giriş', 'input'), va='center', fontsize=10); ln(a, (80, 30), (94, 30), c=ACC); a.text(95, 30, T('çıkış', 'output'), va='center', fontsize=10)
    for k, x in enumerate(X):
        a.add_patch(plt.Rectangle((x - 5, 16), 10, 8, fill=False, ec='#111111', lw=1.8)); a.text(x, 20, f'Q{k + 1}', ha='center', va='center', fontsize=11); ln(a, (x, 11), (x, 16)); ln(a, (x, 24), (x, 30))
        x2 = X[k + 1] if k < 3 else 90; h = 1.0 + .9*k; a.add_patch(plt.Rectangle((x + 3, 30 - h/2), x2 - x - 6 if k < 3 else 8, h, color=ACC, lw=0)); a.text((x + x2)/2 + (2 if k == 3 else 0), 34, f'{Z[k]} Ω', ha='center', fontsize=11, color=ACC); ln(a, (x, 30), (x2, 30), c=ACC)
        a.annotate('', (x + 1.6, 28.5), (x + 1.6, 24.8), arrowprops=dict(arrowstyle='->', color=GR)); a.text(x + 2.4, 25.6, '$I$', fontsize=10, color='#111111')
    a.text(50, 2, T('iki hatta da sonlandırma direnci yok; her düğümde aynı gerilim, akım ise birikiyor', 'no termination resistor on either line; same voltage at every node while the current accumulates'), ha='center', fontsize=10); save_mpl(fig, str(OUT / f'pg-04-ndpa{SUF}.svg'))
    # birleştirme
    k = np.arange(0, 11); n = 2.0**k; fig, a = plt.subplots(figsize=(7.4, 3.9))
    for L, c, l in ((.2, COB, '-'), (.5, COB, '--')): a.plot(n, 100*10**(-L*k/10), 'o', ls=l, color=c, lw=2, label=T(f'ağaç birleştirici, basamak başına {dec(L)} dB', f'tree combiner, {dec(L)} dB per stage'))
    a.plot(n, 0*n + 100*10**(-.05), color=ACC, lw=2.4, label=T('uzamsal birleştirme, toplam 0,5 dB', 'spatial combining, 0.5 dB in total')); a.set_xscale('log', base=2); a.set_xticks(n[::2]); a.set_xticklabels([str(int(q)) for q in n[::2]]); a.set_ylim(0, 105); a.set_xlabel(T('birleştirilen kuvvetlendirici sayısı', 'number of combined amplifiers')); a.set_ylabel(T('birleştirme verimi (%)', 'combining efficiency (%)')); a.legend(frameon=False, fontsize=10, loc='lower left'); fig.tight_layout(); save_mpl(fig, str(OUT / f'pg-04-birlestirme{SUF}.svg'))
    if LANG == 'tr':
        for q in (1/3, .5, 90/230): g = 1/q**2; print(q, 10*np.log10(g), 60*(1 - 1/g), 60*(1 - 2/g))
        print([(int(2**i), 100*10**(-L*i/10)) for L in (.2, .5) for i in (3, 6, 10)])
