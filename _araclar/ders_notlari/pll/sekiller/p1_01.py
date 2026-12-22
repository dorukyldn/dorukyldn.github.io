"""P1-01 şekilleri: alıcı-verici ve kanallar, örnekleme, anahtarlı kapasite, gecikme giderme, kenar titremesi ve spektrum."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
from matplotlib.ticker import FuncFormatter
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/pll/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
SUF = "-en" if LANG == "en" else ""
GR = '#888888'


def T(tr, en): return en if LANG == "en" else tr


def dec(v, p=None):
    s = f'{v:g}'
    return s.replace('.', ',') if LANG == 'tr' else s


FMT = FuncFormatter(dec)


def out(fig, ad): save_mpl(fig, str(OUT / f'p1-01-{ad}{SUF}.svg'))


def box(a, x, y, w, h, t, c='#111111', fs=11):
    """Merkezi (x, y) olan kutu."""
    a.add_patch(plt.Rectangle((x - w/2, y - h/2), w, h, fc='none', ec=c, lw=1.6))
    a.text(x, y, t, ha='center', va='center', fontsize=fs, color=c)


def arr(a, *p, c='#111111', ok=True):
    """Noktalardan geçen kırık çizgi; son parça oklu."""
    p = np.array(p, float)
    a.plot(p[:, 0], p[:, 1], color=c, lw=1.5, solid_capstyle='butt')
    if ok:
        a.annotate('', xy=p[-1], xytext=p[-2], arrowprops=dict(arrowstyle='-|>', color=c, lw=1.5, shrinkA=0, shrinkB=0))


def mixer(a, x, y, r=2.6):
    a.add_patch(plt.Circle((x, y), r, fc='none', ec='#111111', lw=1.6))
    k = r*.7
    a.plot([x - k, x + k], [y - k, y + k], color='#111111', lw=1.4)
    a.plot([x - k, x + k], [y + k, y - k], color='#111111', lw=1.4)


def sc_step(n, C1, C):
    """n saat periyodu sonra anahtarlı kapasite süzgecinin birim basamak yanıtı (yük paylaşımı)."""
    v = [0.]
    for _ in range(n):
        v.append((C*v[-1] + C1)/(C + C1))
    return np.array(v)


def phase_psd(phi, fs, nseg):
    """Pencereli ortalama periyodogram: exp(j phi) işaretinin tek yanlı olmayan spektrumu."""
    w = np.hanning(nseg)
    s = np.exp(1j*phi)
    k = len(s)//nseg
    P = np.mean([np.abs(np.fft.fftshift(np.fft.fft(w*s[i*nseg:(i + 1)*nseg])))**2 for i in range(k)], axis=0)
    return np.fft.fftshift(np.fft.fftfreq(nseg, 1/fs)), P/w.sum()**2


if __name__ == '__main__':
    # 1) alıcı-verici zinciri ve kanallar
    fig, (a, b) = plt.subplots(2, 1, figsize=(9.4, 5.2), height_ratios=[1.35, 1])
    a.axis('off'); a.set_xlim(0, 100); a.set_ylim(0, 44); a.set_aspect('equal')
    for x0, ad, blk, ters in ((0, T('verici', 'transmitter'), 'PA', False), (52, T('alıcı', 'receiver'), 'LNA', True)):
        u, v = (T('temel bant', 'baseband'), blk) if not ters else (blk, T('temel bant', 'baseband'))
        xa, xb = (x0 + 9, x0 + 39)
        box(a, xa, 30, 16 if not ters else 10, 8, u, fs=10); box(a, xb, 30, 10 if not ters else 16, 8, v, fs=10)
        mixer(a, x0 + 24, 30)
        arr(a, (xa + (8 if not ters else 5), 30), (x0 + 21.4, 30)); arr(a, (x0 + 26.6, 30), (xb - (5 if not ters else 8), 30))
        box(a, x0 + 24, 11, 12, 8, 'PLL', COB); arr(a, (x0 + 24, 15), (x0 + 24, 27.4), c=COB)
        a.text(x0 + 25.5, 20, r'$f_{LO}$', color=COB, fontsize=12); a.text(x0 + 24, 40, ad, ha='center', fontsize=11, color=GR)
    b.set_xlim(0, 10); b.set_ylim(0, 1.5); b.set_yticks([])
    for i in range(8):
        c = ACC if i == 2 else GR
        b.add_patch(plt.Polygon([(1 + i, 0), (1.15 + i, 1), (1.85 + i, 1), (2 + i, 0)], fc=c, alpha=.35 if i != 2 else .6, ec=c))
        b.plot([1.5 + i]*2, [0, 1.12], color=COB, lw=1.2, ls='--')
    b.text(3.5, 1.2, T('kullanıcı 1', 'user 1'), ha='center', fontsize=10, color=ACC)
    b.annotate('', xy=(5.5, 1.22), xytext=(6.5, 1.22), arrowprops=dict(arrowstyle='<->', color='#111111')); b.text(6, 1.3, '200 kHz', ha='center', fontsize=10)
    b.set_xticks([1.5 + i for i in range(8)]); b.set_xticklabels([r'$f_{%d}$' % (i + 1) for i in range(8)])
    b.set_xlabel(T('frekans: PLL kanal değiştikçe başka bir çizgiye geçer', 'frequency: the PLL moves to another line when the channel changes'))
    for s in ('top', 'right', 'left'): b.spines[s].set_visible(False)
    fig.tight_layout(); out(fig, 'verici')

    # 2) örnekle ve tut
    t = np.linspace(.0003, 1.9987, 1777); x = np.sin(2*np.pi*t*.75 + .3); Ts = .2
    ck = (t % Ts) < Ts/2; hold = np.sin(2*np.pi*(np.floor(t/Ts)*Ts + Ts/2)*.75 + .3)
    fig, (a, b) = plt.subplots(2, 1, figsize=(8.6, 4.2), sharex=True, height_ratios=[2.6, 1])
    a.plot(t, x, color=GR, lw=1.6, label=T('analog işaret', 'analog signal')); a.plot(t, np.where(ck, x, hold), color=ACC, lw=2.2, label=T('örneklenip tutulan', 'sampled and held'))
    a.legend(frameon=False, fontsize=10, loc='lower left'); a.set_ylim(-1.25, 1.25); a.set_yticks([]); b.plot(t, ck*1., color=COB, lw=1.8); b.set_yticks([]); b.set_ylabel('CK'); b.set_ylim(-.2, 1.2)
    b.set_xticks([0, .2, .4]); b.set_xticklabels(['0', 'T', '2T']); b.set_xlabel(T('zaman', 'time'))
    for q in (a, b):
        for s in ('top', 'right'): q.spines[s].set_visible(False)
    fig.tight_layout(); out(fig, 'ornek')

    # 3) anahtarlı kapasite: basamak yanıtı
    C1, C = 1e-12, 10e-12
    fig, a = plt.subplots(figsize=(8, 3.9))
    for f, c in ((.5e6, GR), (1e6, COB), (2e6, ACC)):
        n = int(60e-6*f); v = sc_step(n, C1, C); tt = np.arange(n + 1)/f
        a.step(tt*1e6, v, where='post', color=c, lw=1.8, label=f'{dec(f/1e6)} MHz')
        th = np.linspace(0, 60e-6, 300); a.plot(th*1e6, 1 - np.exp(-th*f*C1/C), color=c, lw=1, ls='--')
    a.set_xlim(0, 60); a.set_ylim(0, 1.05); a.yaxis.set_major_formatter(FMT); a.set_xlabel(T('zaman (µs)', 'time (µs)')); a.set_ylabel(r'$V_{out}/V_{in}$')
    a.legend(frameon=False, title=T('saat frekansı', 'clock frequency'), loc='lower right'); fig.tight_layout(); out(fig, 'sc')

    # 4) saat dağıtımı ve gecikme giderme
    fig, (a, b) = plt.subplots(2, 1, figsize=(9.4, 5.4), height_ratios=[1, 1.15])
    a.axis('off'); a.set_xlim(0, 100); a.set_ylim(4, 40); a.set_aspect('equal')
    a.text(2, 30, r'CK$_{in}$', fontsize=11, va='center'); arr(a, (9, 30), (20, 30)); box(a, 27, 28, 14, 12, 'PLL', COB); arr(a, (34, 28), (42, 28))
    for i in range(3):
        x = 42 + i*11; a.add_patch(plt.Polygon([(x, 23), (x, 33), (x + 7, 28)], fc='none', ec='#111111', lw=1.6))
        arr(a, (x + 7, 28), (x + 11, 28), ok=i == 2)
    a.text(56, 36, T('saat ağacı, gecikme $T_d$', 'clock tree, delay $T_d$'), ha='center', fontsize=10, color=GR); box(a, 84, 28, 18, 10, T('sayısal\ndevre', 'digital\nlogic'), fs=10)
    a.plot([73], [28], 'o', color=ACC, ms=5); arr(a, (73, 28), (73, 10), (15, 10), (15, 26), (20, 26), c=ACC); a.text(45, 12, T('geri besleme: yapraktaki saat', 'feedback: the clock at the leaf'), ha='center', fontsize=10, color=ACC)
    t = np.linspace(0, 3.99, 4000); sq = lambda d: (((t - d) % 1) < .5)*.7
    for k, (d, c, l) in enumerate(((0, '#111111', r'CK$_{in}$'), (.3, GR, T('PLL yok', 'no PLL')), (0, ACC, T('PLL var', 'with PLL')))):
        b.plot(t, sq(d) + 2 - k, color=c, lw=1.8); b.text(-.08, 2.35 - k, l, ha='right', va='center', fontsize=10, color=c)
    b.plot([1, 1], [0, 2.9], color=GR, lw=.8, ls='--'); b.annotate('', xy=(1, 1.85), xytext=(1.3, 1.85), arrowprops=dict(arrowstyle='<->', color=GR)); b.text(1.36, 1.85, r'$T_d$', va='center', fontsize=11)
    b.axis('off'); b.set_xlim(-.7, 4); fig.tight_layout(); out(fig, 'gecikme')

    # 5) titreyen kenarlar ve spektrum
    fs, N, f0 = 200e6, 2**20, 0.
    rng = np.random.default_rng(1); w = rng.normal(size=N); W = np.fft.rfft(w); f = np.fft.rfftfreq(N, 1/fs)
    kirli = np.fft.irfft(W/(1 + 1j*f/20e6)**2, N); kirli *= .35/kirli.std()          # referansın faz gürültüsü
    temiz = np.fft.irfft(np.fft.rfft(kirli)/(1 + 1j*f/1e6), N)                       # 1 MHz bantlı birinci derece döngü
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.6, 3.9), width_ratios=[1, 1.25]); r2 = np.random.default_rng(4)
    for k, (s, c, l) in enumerate(((0, COB, T('temiz', 'clean')), (.055, ACC, T('titreyen', 'jittery')))):
        for tr in range(1 if s == 0 else 14):
            e = np.arange(0, 8)*.5 + r2.normal(size=8)*s; xx = np.repeat(e, 2); yy = np.tile([0, 1, 1, 0], 4)
            a.plot(xx, yy*.75 + 1.2*(1 - k), color=c, lw=1.5 if s == 0 else .7, alpha=1 if s == 0 else .6)
        a.text(0, 1.2*(1 - k) + .84, l, fontsize=10, color=c)
    a.axis('off'); a.set_ylim(-.1, 2.3)
    for ph, c, l in ((kirli, ACC, T('girişteki saat', 'input clock')), (temiz, COB, T('PLL çıkışı', 'PLL output'))):
        x, P = phase_psd(ph, fs, 4096); m = abs(x) < 40e6; b.plot(x[m]/1e6, 10*np.log10(P[m]), color=c, lw=1.5, label=l)
    b.set_ylim(-90, 5); b.set_xlabel(T('taşıyıcıdan uzaklık (MHz)', 'offset from carrier (MHz)')); b.set_ylabel(T('düzey (dB)', 'level (dB)')); b.legend(frameon=False, fontsize=9.5, loc='upper left'); fig.tight_layout(); out(fig, 'titreme')

    if LANG == 'tr':
        print('faz rms kirli/temiz (rad)', kirli.std(), temiz.std(), 'azalma dB', 20*np.log10(kirli.std()/temiz.std()))
        for fc in (.5e6, 1e6, 2e6): print('SC', fc, 'R', 1/(fc*C1), 'yaklasik f3dB', fc*C1/(2*np.pi*C), 'kutuptan', fc*np.log(1 + C1/C)/(2*np.pi))
        for fi in (10e6, 100e6, 1e9):
            for s in (1e-12, 1e-13):
                q = -20*np.log10(2*np.pi*fi*s); print('ADC', fi, s, q, 'bit', (q - 1.76)/6.02)
        # benzetimle denetim: 1 ps rms titremeli örnekleme
        n = np.arange(2**18); ts = n/2.5e9 + rng.normal(size=n.size)*1e-12; fi = 1e9*.99713
        e = np.sin(2*np.pi*fi*ts) - np.sin(2*np.pi*fi*n/2.5e9); print('benzetim SNR', 10*np.log10(.5/np.mean(e**2)))
        # 100/99 ps almaşık periyot: kenarlardan spektrum
        ed = np.cumsum(np.tile([100., 99.], 2**15))*1e-12; Tm = ed[-1]/len(ed); z = ed - Tm*np.arange(1, len(ed) + 1); print('ort periyot', Tm, 'f', 1/Tm, 'kenar kaymasi +-', (z.max() - z.min())/2, 'yan cizgi dBc', 20*np.log10(2*np.pi*(z.max() - z.min())/2/Tm/2))
        print('kayma: 1 bit icin bit sayisi', 100/(100 - Tm*1e12)); print('GSM N', 900e6/200e3, '0.1ppm', 90, '100 bit / 1e9', 100/1e9*1e6, 'ppm')
