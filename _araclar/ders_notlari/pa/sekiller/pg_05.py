"""PG-05 şekilleri: ideal ve gerçek PA için C/I, NPR ve geri çekilme; ön bozma eğrileri; yayılan spektrum; bastırma ve hata."""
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
SAT = 1.0
def pa(x, P=1.2, dphi=35):
    """Yumuşak sıkışan PA (VARSAYIM): Rapp P=1,2; doymada ~35° faz kayması."""
    r = np.abs(x); return x/(1 + r**(2*P))**(1/(2*P))*np.exp(1j*np.radians(dphi)*r**2/(1 + r**2))
def lim(x): r = np.abs(x); return x/np.maximum(r, 1)
def cor(x, top=.97, P=1.2):
    """Tersi alınmış PA: |çıkış| <= top bölgesinde genlik ve faz tam düzeltilir."""
    r = np.minimum(np.abs(x), top); u = r/(1 - r**(2*P))**(1/(2*P)); return pa(u*np.exp(1j*np.angle(x)))*np.exp(-1j*np.radians(35)*u**2/(1 + u**2))
def tone(f, a, N=1024):
    y = np.fft.fft(f(a*np.cos(2*np.pi*np.arange(N)/N)))/N; c = abs(y[1])**2 + abs(y[-1])**2; i = abs(y[3])**2 + abs(y[-3])**2
    return 10*np.log10(c), 10*np.log10(c/max(i, 1e-14))
NN = 1 << 16; K = np.fft.fftfreq(NN, 1/NN); BW = NN//32
rng = np.random.default_rng(1); S0 = (rng.normal(size=NN) + 1j*rng.normal(size=NN))*(abs(K) < BW)*(abs(K) > BW/20); x0 = np.fft.ifft(S0); x0 /= np.sqrt(np.mean(abs(x0)**2))
def npr(f, a):
    Y = np.abs(np.fft.fft(f(a*x0))/NN)**2; s = Y[(abs(K) < BW)*(abs(K) > BW/20)]; n = Y[abs(K) < BW/22]; return 10*np.log10(s.sum()), 10*np.log10(s.mean()/n.mean())
def at(xs, ys, v): o = np.argsort(ys); return np.interp(v, np.array(ys)[o], np.array(xs)[o])
if __name__ == '__main__':
    A = 10**(np.linspace(-20, 16, 73)/20); cur = {(n, k): np.array([m(f, a) for a in A]).T for n, m in (('t', tone), ('n', npr)) for k, f in (('pa', pa), ('lin', cor), ('id', lim))}
    fig, ax = plt.subplots(1, 2, figsize=(9.8, 4), sharey=True)
    for x, n, t in zip(ax, 'tn', (T('iki ton, C/I', 'two tones, C/I'), T('gürültü benzeri işaret, NPR', 'noise-like signal, NPR'))):
        for k, c, l, q in (('pa', GR, '-', T('PA tek başına', 'PA alone')), ('lin', ACC, '-', T('ön bozma ile', 'with predistortion')), ('id', COB, '--', T('ideal sınırlayıcı', 'ideal limiter'))): x.plot(-cur[n, k][0], cur[n, k][1], color=c, ls=l, lw=2.3, label=q)
        x.set_xlim(0, 14); x.set_ylim(5, 55); x.axhline(30, color='#111111', lw=.7); x.set_title(t, fontsize=12); x.set_xlabel(T('çıkışta geri çekilme (dB)', 'output back-off (dB)'))
    ax[0].set_ylabel('dB'); ax[0].legend(frameon=False, fontsize=10, loc='lower right'); fig.tight_layout(); save_mpl(fig, str(OUT / f'pg-05-gericekilme{SUF}.svg'))
    # AM-AM / AM-PM
    pin = np.linspace(-25, 5, 300); r = 10**(pin/20); g = 20*np.log10(abs(pa(r))/r); p = np.degrees(np.angle(pa(r))); ok = r <= .97; u = np.where(ok, r, .97); u = u/(1 - u**2.4)**(1/2.4)
    fig, ax = plt.subplots(1, 2, figsize=(9.8, 3.7)); ax[0].plot(pin, g, color=GR, lw=2.2, label='PA'); ax[0].plot(pin[ok], 20*np.log10(u/r)[ok], color=COB, lw=2.2, ls='--', label=T('ön bozucu', 'predistorter')); ax[0].plot(pin, 20*np.log10(abs(cor(r + 0j))/r), color=ACC, lw=2.6, label=T('ikisi birlikte', 'both together')); ax[0].set_ylim(-6, 8); ax[0].set_ylabel(T('kazanç değişimi (dB)', 'gain change (dB)'))
    ax[1].plot(pin, p, color=GR, lw=2.2); ax[1].plot(pin[ok], -np.degrees(np.angle(pa(u)))[ok], color=COB, lw=2.2, ls='--'); ax[1].plot(pin[ok], 0*pin[ok], color=ACC, lw=2.6); ax[1].set_ylabel(T('faz değişimi (derece)', 'phase change (degrees)'))
    for x in ax: x.set_xlabel(T('giriş gücü, doymaya göre (dB)', 'input power relative to saturation (dB)'))
    ax[0].legend(frameon=False, fontsize=10, loc='upper left'); fig.tight_layout(); save_mpl(fig, str(OUT / f'pg-05-onbozma{SUF}.svg'))
    # bastırma - hata
    ph = np.linspace(0, 30, 200); fig, a = plt.subplots(figsize=(7.4, 3.9)); sup = lambda d, q: -10*np.log10(np.maximum(1 + 10**(d/10) - 2*10**(d/20)*np.cos(np.radians(q)), 1e-6))
    for d, c, l in ((.2, ACC, '-'), (1, COB, '-'), (2, COB, '--')): a.plot(ph, sup(d, ph), color=c, ls=l, lw=2.3, label=T(f'genlik hatası {dec(d)} dB', f'amplitude error {dec(d)} dB'))
    a.set_ylim(0, 35); a.set_xlabel(T('faz hatası (derece)', 'phase error (degrees)')); a.set_ylabel(T('bozulmadaki azalma (dB)', 'reduction of distortion (dB)')); a.legend(frameon=False, fontsize=10); fig.tight_layout(); save_mpl(fig, str(OUT / f'pg-05-hata{SUF}.svg'))
    if LANG == 'tr':
        for n in 'tn':
            for k in ('pa', 'lin', 'id'):
                q = cur[n, k]; m = -q[0] > .3; print(n, k, 'OBO @20,25,30,40', [round(float(at(-q[0][m], q[1][m], v)), 2) for v in (20, 25, 30, 40)], 'maxP', q[0].max().round(2))
        print('hata', [(d, f, sup(d, f).round(1)) for d, f in ((.2, 1), (1, 5), (1, 10), (2, 0), (2, 10), (.5, 3))])
        r = np.linspace(.01, 5, 5000); print('P1dB cikis', 20*np.log10(abs(pa(r)))[np.argmin(abs(20*np.log10(abs(pa(r))/r) + 1))], '1dB duz', )
