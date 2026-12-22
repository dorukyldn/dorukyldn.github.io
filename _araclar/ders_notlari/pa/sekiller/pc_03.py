"""PC-03 şekilleri: çift sürmede kazanç ve PAE dengesi, yığılmış transistör, çok beslemeli dipol."""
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
def pae(f, eta, g0, f0=28.): g = 10**(g0/10)*(f0/f)**2; return np.maximum(eta*(1 - 1/g), 0)
def feeds(n, d=.12): return (np.arange(n) - (n - 1)/2)*d   # dalga boyu cinsinden konum
if __name__ == '__main__':
    f = np.linspace(10, 110, 300); fig, a = plt.subplots(figsize=(7.8, 3.9)); a.plot(f, pae(f, 50, 16), color=COB, lw=2.4, label=T('ortak kaynak: %50 drain verimi, 16 dB', 'common source: 50% drain efficiency, 16 dB')); a.plot(f, pae(f, 58, 8.5), color=ACC, lw=2.4, label=T('çift sürme: %58, 8,5 dB', 'dual drive: 58%, 8.5 dB')); a.axvline(28, color=GR, ls='--', lw=1); a.set_ylim(0, 62); a.set_xlabel(T('frekans (GHz)', 'frequency (GHz)')); a.set_ylabel('PAE (%)'); a.legend(frameon=False, fontsize=10); fig.tight_layout(); save_mpl(fig, str(OUT / f'pc-03-cift{SUF}.svg'))
    d = schemdraw.Drawing(show=False); d.config(unit=1.6, fontsize=12, lw=1.6); y = 0; F = []
    for k in range(3): F.append(d.add(elm.AnalogNFet().theta(0).at((0, y)).anchor('source').reverse())); y = F[-1].drain[1] + .35; d.add(elm.Line().at(F[-1].drain).to((0, y)))
    d.add(elm.Ground().at(F[0].source)); 
    g0 = F[0].gate; dr = -1 if g0[0] < 0 else 1
    d.add(elm.Line().at(g0).to((g0[0] + dr*1.6, g0[1]))); d.add(elm.Label().at((g0[0] + dr*2.0, g0[1] - .12)).label(T('giriş', 'input')))
    for k in (1, 2):
        g = F[k].gate; p = (g[0] + dr*.9, g[1]); d.add(elm.Line().at(g).to(p)); d.add(elm.Dot().at(p)); d.add(elm.Capacitor().at(p).down().length(1.1).label(f'$C_{k + 1}$', loc='top' if dr < 0 else 'bottom')); d.add(elm.Ground()); d.add(elm.Resistor().at(p).to((p[0] + dr*1.7, p[1]))); d.add(elm.Label().at((p[0] + dr*2.15, p[1] - .12)).label(f'$V_{{b{k + 1}}}$'))
    d.add(elm.Line().at((0, y)).to((-dr*2.2, y))); d.add(elm.Label().at((-dr*3.6, y - .12)).label('$3V$, $3R_{opt}$'))
    for k, t in ((1, '$V$'), (2, '$2V$')): q = F[k].source; d.add(elm.Dot().at(q)); d.add(elm.Label().at((-dr*.7, q[1] - .1)).label(t))
    save_sd(d, str(OUT / f'pc-03-yigin{SUF}.svg'))
    fig, ax = plt.subplots(1, 3, figsize=(9.6, 3.3), sharey=True); z = np.linspace(-.25, .25, 200)
    for a, n in zip(ax, (1, 2, 4)):
        a.plot(z, np.cos(2*np.pi*z), color=COB, lw=2.4); p = feeds(n, .1); a.plot([-.25, .25], [0, 0], color='#111111', lw=3); a.vlines(p, 0, np.cos(2*np.pi*p), color=ACC, lw=1.4); a.plot(p, 0*p, 's', color=ACC, ms=8)
        for i, q in enumerate(p): a.text(q, -.13 - (.13 if i % 2 else 0), f'{dec(round(73/n/np.cos(2*np.pi*q)**2, 1))} Ω', ha='center', va='top', fontsize=10)
        a.set_ylim(-.45, 1.1); a.set_yticks([]); a.set_xticks([-.25, 0, .25]); a.set_xticklabels(['−λ/4', '0', 'λ/4']); a.set_title(T(f'{n} besleme', f'{n} feed' + 's'*(n > 1)), fontsize=11)
    ax[0].set_ylabel(T('akım', 'current')); fig.tight_layout(); save_mpl(fig, str(OUT / f'pc-03-anten{SUF}.svg'))
    if LANG == 'tr':
        for q in (10., 28., 40., 60.): print(q, pae(q, 50, 16), pae(q, 58, 8.5))
        A = 10**-1.6; B = 10**-.85; print('esit f', 28*np.sqrt(8/(58*B - 50*A)))
        for n in (1, 2, 4): p = feeds(n, .1); print(n, 73/n/np.cos(2*np.pi*p)**2)
        print('4 yollu', 10*np.log10(16), 10**(2.8)/1000, 33.1 - 28)
