"""RF-35 şekilleri: ÷N/N+1 denetim biti (düzenli ve delta-sigma), delta-sigma blok, bölme oranı dizisinin spektrumu."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
import schemdraw, schemdraw.elements as elm
import schemdraw.dsp as dsp
schemdraw.use('matplotlib')
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/rfic/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GR = '#888888'
fmt = (lambda s: s.replace('.', ',')) if LANG == 'tr' else (lambda s: s)

M = 2**20; K = int(0.1*M); n = 2**16
def acc(inp, init=0):
    s = init; c = np.zeros(len(inp), int); e = np.zeros(len(inp), int)
    for i, x in enumerate(inp):
        s += x
        if s >= M: s -= M; c[i] = 1
        e[i] = s
    return c, e
c1, e1 = acc(np.full(n, K), 1)
c2, e2 = acc(e1); c3, e3 = acc(e2)
y3 = c1 + np.diff(np.r_[0, c2]) + np.diff(np.r_[0, 0, c3], 2)
reg = np.array(([0]*9 + [1]) * (n//10 + 1))[:n]

# 1) Denetim dizisi: düzenli ve MASH 1-1-1
k = np.arange(40)
fig, axs = plt.subplots(2, 1, figsize=(6.6, 3.4), sharex=True)
axs[0].step(k, 90 + reg[:40], where='post', color=COB, lw=1.5)
axs[0].set_title(T('düzenli: 10 çevrimde bir ÷91 (periyot 10)', 'regular: one ÷91 every 10 cycles (period 10)'), fontsize=9)
axs[0].set_yticks([90, 91]); axs[0].set_ylim(89.5, 91.5)
axs[1].step(k, 90 + y3[200:240], where='post', color=ACC, lw=1.5)
axs[1].set_title(T('3. derece delta-sigma (MASH 1-1-1): ortalama yine 90,1', '3rd-order delta-sigma (MASH 1-1-1): average still 90.1'), fontsize=9)
axs[1].set_yticks(range(87, 95, 2)); axs[1].set_xlabel(T('referans çevrimi', 'reference cycle'))
for a in axs: a.grid(alpha=0.3); a.set_ylabel(T('bölme', 'divide'), fontsize=9)
fig.tight_layout()
save_mpl(fig, str(OUT / f"rf-35-dizi{SUF}.svg"))

# 2) Delta-sigma blok
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=1.0)
d.add(elm.Label().at((-0.15, 0)).label('$x$', loc='left'))
d.add(dsp.Arrow().at((0, 0)).right(0.9))
sm = d.add(dsp.SumSigma().anchor('W'))
d.add(elm.Label().at((sm.S[0] + 0.3, sm.S[1] - 0.35)).label('−', fontsize=12))
d.add(dsp.Arrow().at(sm.E).right(0.8)); d.add(elm.Label().at((sm.E[0] + 0.4, 0.2)).label('$e$', fontsize=10))
h = d.add(dsp.Box(w=1.2, h=1.0).anchor('W').label('$H$', fontsize=12))
d.add(dsp.Arrow().at(h.E).right(0.8))
ad = d.add(dsp.Box(w=1.5, h=1.0).anchor('W').label(T('1 bit\nADC', '1-bit\nADC'), fontsize=9))
d.add(dsp.Line().at(ad.E).right(0.5)); d.add(dsp.Dot())
d.add(dsp.Arrow().right(0.8)); d.add(elm.Label().label('$y$', loc='right'))
d.add(dsp.Arrow().at((ad.N[0], 1.4)).to(ad.N)); d.add(elm.Label().at((ad.N[0], 1.75)).label(T('$q$ (nicemleme)', '$q$ (quantisation)'), fontsize=9))
xd = ad.E[0] + 0.5
d.add(dsp.Line().at((xd, 0)).down(1.6))
da = d.add(dsp.Box(w=1.2, h=0.8).at((h.S[0], -1.6)).anchor('center').label('DAC', fontsize=10))
d.add(dsp.Arrow().at((xd, -1.6)).to(da.E)); d.add(dsp.Line().at(da.W).tox(sm.S[0])); d.add(dsp.Arrow().to(sm.S))
save_sd(d, str(OUT / f"rf-35-ds{SUF}.svg"))

# 3) Spektrum: düzenli/1. derece ve MASH-3, NTF eğrileri
w = np.hanning(n)
fig, ax = plt.subplots(figsize=(6.4, 3.0))
def psd(s):
    S = np.abs(np.fft.rfft((s - s.mean())*w))**2
    return S/np.sum(w**2)
f = np.arange(n//2 + 1)/n
S1 = psd(c1.astype(float)); S3 = psd(y3.astype(float))
m = f > 0
ax.semilogx(f[m][::4], 10*np.log10(S1[m][::4] + 1e-12), color=COB, lw=0.8, label=T('1. derece (akümülatör taşması)', '1st order (accumulator overflow)'))
idx = np.unique(np.logspace(np.log10(40), np.log10(n//2), 600).astype(int))
S3s = np.convolve(S3, np.ones(31)/31, 'same')
ax.semilogx(f[idx], 10*np.log10(S3s[idx] + 1e-12), color=ACC, lw=1.6, label='MASH 1-1-1')
ff = np.logspace(-4, np.log10(0.5), 200)
ax.semilogx(ff, 10*np.log10(1/12*(2*np.sin(np.pi*ff))**6), color=GR, ls='--', lw=1, label=T('$|1-z^{-1}|^6/12$ (60 dB/dekad)', '$|1-z^{-1}|^6/12$ (60 dB/decade)'))
ax.set_xlim(1e-4, 0.5); ax.set_ylim(-120, 30)
ax.set_xlabel(r'$f/f_{ref}$'); ax.set_ylabel(T('güç yoğunluğu (dB)', 'power density (dB)'))
ax.grid(alpha=0.3, which='both'); ax.legend(fontsize=7.5, loc='upper left')
save_mpl(fig, str(OUT / f"rf-35-spektrum{SUF}.svg"))
