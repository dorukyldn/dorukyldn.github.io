"""PD-03 şekilleri: on hücreli NDPA boyutları ve hat empedansları, besleme ve yük direncine göre güç, hücrelerin gördüğü yük ve ısı."""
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
RMM, PMM, CMM = 80., 2.5, .25e-12        # ohm*mm ve W/mm (20 V), F/mm
def sizes(n, V=20., Z1=100., Rout=50.): r = RMM*V/20; W = r/Rout; w1 = r/Z1; w = np.r_[w1, np.full(n - 1, (W - w1)/(n - 1))]; return w, r/np.cumsum(w)
FR = np.linspace(2e9, 20e9, 25)
def loads(x, w, f=FR):
    """Hücrelerin gördüğü yük (kendi en uygun direncine bölünmüş). x: hat empedansı, hat gecikmesi, sürüş gecikmesi."""
    n = len(w); Z, td, tg = np.split(x, 3); om = 2*np.pi*f; Y = np.zeros((len(f), n, n), complex)
    for k in range(n):
        Y[:, k, k] += 1j*om*CMM*w[k]
        if k < n - 1: t = om*td[k]; c, s = 1/(1j*Z[k]*np.tan(t)), -1/(1j*Z[k]*np.sin(t)); Y[:, k, k] += c; Y[:, k + 1, k + 1] += c; Y[:, k, k + 1] += s; Y[:, k + 1, k] += s
        else: t = np.tan(om*td[k]); Y[:, k, k] += (Z[k] + 50j*t)/(Z[k]*(50 + 1j*Z[k]*t))
    I = w*np.exp(-1j*np.outer(om, np.r_[0, np.cumsum(np.abs(tg[1:]))])); V = np.linalg.solve(Y, I[..., None])[..., 0]; return V/I*w/RMM/w*w        # Z*W/RMM
def cost(z, w): P = (z.real*w).sum(1)/w.sum(); return -P.min() - .3*P.mean() + 2*max(0, np.abs(z).max() - 1.25) + .3*max(0, .5 - z.real.min())
def opt(n=6, it=20000, seed=4):
    w, Zl = sizes(n); r = np.random.default_rng(seed); x = np.r_[np.minimum(Zl*1.25, 100), np.full(n, 3.5e-12), np.full(n, 4e-12)]; lo = np.r_[np.full(n, 25.), np.full(2*n, .5e-12)]; hi = np.r_[np.full(n, 105.), np.full(2*n, 9e-12)]
    c = cost(loads(x, w), w); st = .15
    for _ in range(it):
        y = np.clip(x*np.exp(st*r.standard_normal(3*n)*(r.random(3*n) < .25)), lo, hi); d = cost(loads(y, w), w)
        if d < c: x, c, st = y, d, min(st*1.3, .3)
        else: st = max(st*.99, 2e-3)
    return x, w, c
if __name__ == '__main__':
    w, Z = sizes(10); k = np.arange(1, 11); fig, ax = plt.subplots(1, 2, figsize=(9.6, 3.6)); ax[0].bar(k, w*1000, color=COB); ax[0].set_ylabel(T('transistör çevresi (µm)', 'device periphery (µm)')); ax[1].step(np.r_[k, 11], np.r_[Z, Z[-1]], where='post', color=ACC, lw=2.4); ax[1].set_ylim(0, 110); ax[1].set_ylabel(T('ardından gelen hattın empedansı (Ω)', 'impedance of the following line (Ω)'))
    for a in ax: a.set_xlabel(T('hücre', 'cell')); a.set_xticks(k)
    fig.tight_layout(); save_mpl(fig, str(OUT / f'pd-03-hucre{SUF}.svg'))
    V = np.linspace(12, 32, 100); fig, a = plt.subplots(figsize=(7.6, 3.9))
    for R, c in ((50., '#111111'), (22.2, COB), (12.5, ACC)): a.plot(V, PMM*RMM/R*(V/20)**2, color=c, lw=2.4, label=T(f'yük {dec(R)} Ω', f'load {dec(R)} Ω'))
    a.axhline(10, color=GR, ls='--', lw=1); a.set_xticks(range(12, 33, 4)); a.set_xlabel(T('drain beslemesi (V)', 'drain supply (V)')); a.set_ylabel(T('ideal çıkış gücü (W)', 'ideal output power (W)')); a.set_ylim(0, 40); a.legend(frameon=False, fontsize=10); fig.tight_layout(); save_mpl(fig, str(OUT / f'pd-03-guc{SUF}.svg'))
    x, w6, c = opt(); z = loads(x, w6); eta = np.pi/4*z.real; isi = 1 - .8*eta; fig, ax = plt.subplots(1, 2, figsize=(9.8, 3.8)); f = FR/1e9; P = (z.real*w6).sum(1)/w6.sum()
    for i, cl in enumerate((ACC, '#f0a030', GR, GR, GR, COB)): ax[0].plot(f, z.real[:, i], color=cl, lw=2.4 if i in (0, 5) else 1.3, label=f'Q{i + 1}'); ax[1].plot(f, 100*isi[:, i], color=cl, lw=2.4 if i in (0, 5) else 1.3)
    ax[0].plot(f, P, color='#111111', ls='--', lw=2, label=T('toplam güç', 'total power')); ax[0].axhline(1, color=GR, lw=.7); ax[0].set_ylabel(T('verilen güç / en uygun', 'delivered power / optimum')); ax[1].set_ylabel(T('ısıya giden DC güç (%)', 'DC power turned into heat (%)')); ax[0].legend(frameon=False, fontsize=9, ncol=3); ax[0].set_ylim(0, 1.4); ax[1].set_ylim(0, 110)
    for a in ax: a.set_xlabel(T('frekans (GHz)', 'frequency (GHz)')); 
    fig.tight_layout(); save_mpl(fig, str(OUT / f'pd-03-yuk{SUF}.svg'))
    if LANG == 'tr':
        print(w*1000, Z); print('28V', sizes(10, 28.)[0]*1000); print('P', [(R, v, PMM*RMM/R*(v/20)**2) for R in (50, 22.2, 12.5) for v in (20, 28)]); print('10W icin V', [20*np.sqrt(10*R/PMM/RMM) for R in (50, 22.2, 12.5)])
        g = abs((z - 1)/(z + 1)); print('c', c, 'Z', x[:6], 'td', x[6:12]*1e12, 'tg', x[13:]*1e12); print('en kotu RL', 20*np.log10(g.max(0))); print('guc min/max', P.min(), P.max()); print('isi max', isi.max(0), 'ort', isi.mean(0)); print('kanal W/mm', 'isi yog', isi.max(0)*PMM/.6)
