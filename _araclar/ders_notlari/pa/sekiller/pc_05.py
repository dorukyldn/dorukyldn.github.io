"""PC-05 şekilleri: sabit, zarfı izleyen ve yavaş besleme; zarfın spektrumu; yavaş zarfın bandına göre verim çarpanı."""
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
FS = 16; NS = 2**17   # bant genişliği = 1
def ofdm(cars=(0.,), fs=FS, n=NS, seed=5):
    r = np.random.default_rng(seed); f = np.fft.fftfreq(n, 1/fs); X = np.zeros(n, complex)
    for c in cars: m = abs(f - c) < .5; X[m] += (r.standard_normal(m.sum()) + 1j*r.standard_normal(m.sum()))
    e = np.abs(np.fft.ifft(X)); return e/np.sqrt(np.mean(e**2))
def clipn(e, papr): return np.minimum(e/10**(papr/20), 1)          # tepe 1
def shape(e, b=.1): return e + b*np.exp(-e/b)
def slow(e, B, it=300):
    """Bandı B olan ve e'nin altına inmeyen yavaş zarf (yinelemeli)."""
    f = abs(np.fft.fftfreq(len(e), 1/FS)); H = f <= B; s = e.copy(); lp = lambda x: np.fft.ifft(np.fft.fft(x)*H).real; s = lp(e)
    for _ in range(it): s = s + 1.6*lp(np.maximum(e - s, 0))
    return s + max((e - s).max(), 0)
if __name__ == '__main__':
    e = clipn(ofdm(), 9.); v = shape(e); sl = slow(e[:2**14], .2); t = np.arange(len(e))/FS
    k = slice(3000, 3400); fig, a = plt.subplots(figsize=(8.6, 3.9)); a.fill_between(t[k], v[k], 1, color=ACC, alpha=.13, lw=0); a.plot(t[k], 1 + 0*t[k], color=ACC, lw=2, label=T('sabit besleme', 'fixed supply')); a.plot(t[k], sl[k], color='#111111', lw=1.8, ls='--', label=T('yavaş zarf', 'slow envelope')); a.plot(t[k], v[k], color=COB, lw=2.2, label=T('biçimlendirilmiş zarf', 'shaped envelope')); a.plot(t[k], e[k], color=GR, lw=1.2, label=T('RF zarfı', 'RF envelope')); a.set_ylim(0, 1.32); a.legend(frameon=False, fontsize=10, ncol=2, loc='upper center'); a.set_xlabel(T('zaman (1 / bant genişliği)', 'time (1 / bandwidth)')); a.set_ylabel(T('gerilim (tepe = 1)', 'voltage (peak = 1)')); fig.tight_layout(); save_mpl(fig, str(OUT / f'pc-05-zarf{SUF}.svg'))
    def psd(x): m = len(x)//2**11; X = np.abs(np.fft.rfft(x[:m*2**11].reshape(m, -1)*np.hanning(2**11), axis=1))**2; return X.mean(0)
    fr = np.arange(2**10 + 1)*FS/2**11; fig, a = plt.subplots(figsize=(7.8, 3.8)); P = psd(e); Q = psd(v); a.plot(fr[2:], 10*np.log10(P[2:]/P[0]), color=GR, lw=2, label=T('RF zarfı', 'RF envelope')); a.plot(fr[2:], 10*np.log10(Q[2:]/Q[0]), color=COB, lw=2.2, label=T('biçimlendirilmiş zarf', 'shaped envelope')); a.set_xlim(0, 7); a.set_ylim(-90, 0); a.axvline(1, color=GR, ls='--', lw=1); a.text(1.08, -8, T('işaret bandı', 'signal bandwidth'), fontsize=10); a.set_xlabel(T('frekans / işaretin bant genişliği', 'frequency / signal bandwidth')); a.set_ylabel(T('DC\'ye göre (dB)', 'relative to DC (dB)')); a.legend(frameon=False, fontsize=10); fig.tight_layout(); save_mpl(fig, str(OUT / f'pc-05-spektrum{SUF}.svg'))
    q = e[:2**14]; BB = [.02, .05, .1, .2, .3, .5, .7, 1., 1.5, 2.]; K = [np.mean(q*q)/np.mean(slow(q, b)*q) for b in BB]; fx = np.mean(q*q)/np.mean(q); fig, a = plt.subplots(figsize=(7.4, 3.7)); a.semilogx(BB, 100*np.array(K), 'o-', color=COB, lw=2.2, label=T('yavaş zarf', 'slow envelope')); a.axhline(100*fx, color=ACC, lw=2, ls='--', label=T('sabit besleme', 'fixed supply')); a.set_ylim(0, 105); a.set_xticks([.02, .05, .1, .2, .5, 1, 2]); a.set_xticklabels([dec(z) for z in (.02, .05, .1, .2, .5, 1, 2)]); a.minorticks_off(); a.set_xlabel(T('yavaş zarfın bandı / işaretin bandı', 'slow envelope bandwidth / signal bandwidth')); a.set_ylabel(T('ideal izlemeye göre verim (%)', 'efficiency relative to ideal tracking (%)')); a.legend(frameon=False, fontsize=10, loc='lower right'); fig.tight_layout(); save_mpl(fig, str(OUT / f'pc-05-yavas{SUF}.svg'))
    if LANG == 'tr':
        print('papr', -20*np.log10(np.sqrt(np.mean(e**2)))); print('ort zarf', 28*e.mean(), 'bicimli', 28*v.mean(), 'min', 28*v.min())
        print('B sabit', 78.5*np.mean(e**2)/e.mean(), 'ET ideal', 78.5, 'bicimli', 78.5*np.mean(e**2)/np.mean(v*e)); print('K', list(zip(BB, np.round(K, 3))), 'sabit', fx)
        for n, z in (('e', P), ('v', Q)): c = np.cumsum(z[2:])/z[2:].sum(); print(n, 'AC gucun %99u', fr[2:][np.argmax(c > .99)], '%99.9', fr[2:][np.argmax(c > .999)], '-60dB', fr[np.where(10*np.log10(z/z[0]) > -60)[0].max()], '-40', fr[np.where(10*np.log10(z/z[0]) > -40)[0].max()])
        w = np.fft.rfft(v); pw = abs(w)**2; pw[1:] *= 2; print('DC payi', pw[0]/pw.sum())
        print('DC guc payi (yuk direnc) v', v.mean()**2/np.mean(v**2)); print(.77*.71, .49*.88, .72*.6)
