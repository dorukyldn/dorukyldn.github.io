"""PC-01 şekilleri: 64-QAM zarf dağılımı ve verim, kayıp zinciri, sabit panelde bağlantı bütçesinin frekansla değişimi."""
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
def qam(ro=.35, n=6000, os=8, seed=3):
    r = np.random.default_rng(seed); L = np.arange(-7, 8, 2); s = r.choice(L, n) + 1j*r.choice(L, n)
    x = np.zeros(n*os, complex); x[::os] = s; f = np.abs(np.fft.fftfreq(n*os, 1/os)); H = np.where(f < (1 - ro)/2, 1, np.where(f > (1 + ro)/2, 0, .5*(1 + np.cos(np.pi/ro*(f - (1 - ro)/2)))))
    y = np.abs(np.fft.ifft(np.fft.fft(x)*np.sqrt(H))); return y/np.sqrt(np.mean(y**2))
def link(f, fc=85., joh=True, pitch=True):
    N = np.minimum(f, fc)**2 if pitch else f**2; p = f**-2. if joh else 1; q = N**3*p/f**2; return q
if __name__ == '__main__':
    y = qam(); pk = np.quantile(y, 1 - 1e-4); v = np.minimum(y/pk, 1); papr = 20*np.log10(pk)
    eB = np.pi/4*np.mean(v**2)/np.mean(v); eA = .5*np.mean(v**2); fig, a = plt.subplots(figsize=(8, 4)); h, b = np.histogram(20*np.log10(v + 1e-6), bins=np.arange(-20, .26, .5), density=True); a.bar((b[1:] + b[:-1])/2, h/h.max()*60, .45, color=GR, alpha=.45, label=T('zarfın bulunma sıklığı (ölçeksiz)', 'how often the envelope is there (not to scale)'))
    x = np.linspace(-20, 0, 200); a.plot(x, 78.5*10**(x/20), color=COB, lw=2.4, label=T('B sınıfı verim', 'class B efficiency')); a.plot(x, 50*10**(x/10), color=ACC, lw=2.4, label=T('A sınıfı verim', 'class A efficiency')); a.set_xlabel(T('tepe güce göre çıkış (dB)', 'output relative to peak power (dB)')); a.set_ylabel(T('verim (%)', 'efficiency (%)')); a.set_ylim(0, 85); a.legend(frameon=False, fontsize=10, loc='upper left'); fig.tight_layout(); save_mpl(fig, str(OUT / f'pc-01-zarf{SUF}.svg'))
    # zincir
    fig, a = plt.subplots(figsize=(8.6, 3.4)); a.axis('off'); a.set_xlim(0, 100); a.set_ylim(0, 36)
    def bx(x, w, t, c): a.add_patch(plt.Rectangle((x, 14), w, 10, fill=False, ec=c, lw=1.8)); a.text(x + w/2, 19, t, ha='center', va='center', fontsize=11)
    def ar(p, q, c='#111111'): a.annotate('', q, p, arrowprops=dict(arrowstyle='->', color=c, lw=1.6))
    bx(26, 18, T('transistör', 'transistor'), COB); bx(60, 18, T('çıkış ağı\n1 dB kayıp', 'output network\n1 dB loss'), COB)
    ar((4, 19), (26, 19)); ar((44, 19), (60, 19)); ar((78, 19), (95, 19)); ar((35, 14), (35, 5), ACC); ar((69, 14), (69, 5), ACC); ar((35, 33), (35, 24))
    a.text(14, 21, T('giriş 10 mW', 'input 10 mW'), ha='center', fontsize=10); a.text(52, 21, T('1,26 W', '1.26 W'), ha='center', fontsize=10); a.text(86, 21, T('yük 1 W', 'load 1 W'), ha='center', fontsize=10); a.text(37, 29, T('DC 2,5 W (2,5 V, 1 A)', 'DC 2.5 W (2.5 V, 1 A)'), fontsize=10); a.text(35, 1, T('1,25 W ısı', '1.25 W heat'), ha='center', fontsize=10, color=ACC); a.text(69, 1, T('0,26 W ısı', '0.26 W heat'), ha='center', fontsize=10, color=ACC); save_mpl(fig, str(OUT / f'pc-01-zincir{SUF}.svg'))
    # link
    f = np.logspace(np.log10(20), np.log10(300), 200); fig, a = plt.subplots(figsize=(8, 4)); r = 28.
    for j, p, c, l in ((0, 0, GR, T('ideal: her şey sabit, $f^4$', 'ideal: everything constant, $f^4$')), (1, 0, COB, T('PA gücü 20 dB/dekad düşüyor, $f^2$', 'PA power falls 20 dB/decade, $f^2$')), (1, 1, ACC, T('ayrıca eleman 85 GHz üstünde küçülemiyor', 'also, element cannot shrink above 85 GHz'))): a.semilogx(f, 10*np.log10(link(f, joh=j, pitch=p)/link(r, joh=j, pitch=p)), color=c, lw=2.4, label=l)
    a.set_xticks([20, 30, 50, 100, 200, 300]); a.set_xticklabels(['20', '30', '50', '100', '200', '300']); a.minorticks_off(); a.axhline(0, color=GR, lw=.8); a.set_xlabel(T('frekans (GHz)', 'frequency (GHz)')); a.set_ylabel(T('28 GHz\'e göre SNR (dB)', 'SNR relative to 28 GHz (dB)')); a.legend(frameon=False, fontsize=10); fig.tight_layout(); save_mpl(fig, str(OUT / f'pc-01-link{SUF}.svg'))
    if LANG == 'tr':
        print('papr', papr, 'B', 100*eB, 'A', 100*eA, 'B at papr', 78.5*10**(-papr/20)); L = 10**(-.1)
        print('zincir', .4/L, 1/L - 1, .4*(1 - .01)); 
        for g in (20, 10, 6): print(g, 40*(1 - 10**(-g/10)))
        for q in (100., 200., 300.): print(q, [10*np.log10(link(q, joh=j, pitch=p)/link(r, joh=j, pitch=p)) for j, p in ((0, 0), (1, 0), (1, 1))])
        for n in (16, 64, 256, 1024): print(n, 60 - 5 - 20*np.log10(n), n*10**((60 - 5 - 20*np.log10(n))/10)/1000)
