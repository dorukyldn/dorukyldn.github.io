"""P5-32 şekilleri: ideal ve titreyen saat, histogram, gerilim ve faz spektrumu. 2,56 GHz çıkış; titreme: birinci derece döngüde VCO rastgele yürüyüşü."""
from ortak import *
F0 = 2.56e9


def yuru(n, sig, a, seed=2):
    """Zaman hatası (s): dt[k] = (1-a) dt[k-1] + sig*g."""
    g = np.random.default_rng(seed).normal(0, sig, n); y = np.zeros(n); s = 0.
    for i in range(n): s = (1 - a)*s + g[i]; y[i] = s
    return y


def psd(x, fs, nper):
    w = np.hanning(nper); k = len(x)//nper*2 - 1; P = np.mean([abs(np.fft.rfft(w*x[i*nper//2:i*nper//2 + nper]))**2 for i in range(k)], 0)*2/(fs*(w**2).sum()); return np.fft.rfftfreq(nper, 1/fs), P


if __name__ == '__main__':
    dt = yuru(400000, .05e-12, 2*np.pi*4e6/F0); s = dt.std(); T0 = 1/F0; print('sigma ps', s*1e12, 'tepe tepe', np.ptp(dt)*1e12, 'tp/sigma', np.ptp(dt)/s, 'teori', .05/np.sqrt(2*2*np.pi*4e6/F0))
    rng = np.random.default_rng(5); e = np.clip(rng.normal(0, .09, 9), -.2, .2); e[0] = 0; fig, ax = plt.subplots(2, 1, figsize=(8.4, 2.9), sharex=True); t = np.linspace(-.2, 8.4, 9000)
    ax[0].plot(t, ((t % 1 < .5) & (t > -.5))*1. * (t >= 0), color=GR, lw=1.8); ax[1].plot(t, np.any([(t >= k + e[k]) & (t < k + .5 + e[k]/2) for k in range(9)], 0)*1., color=COB, lw=1.9)
    for k in range(9):
        for a in ax: a.axvline(k, color=GR, ls=':', lw=.9)
    ax[0].set_ylabel(T('ideal', 'ideal'), rotation=0, labelpad=24); ax[1].set_ylabel(T('gerçek', 'real'), rotation=0, labelpad=24); ax[1].set_xlabel(T('zaman / $T_o$', 'time / $T_o$')); ax[1].annotate('', (3 + e[3], 1.15), (3, 1.15), arrowprops=dict(arrowstyle='<->', color=ACC)); ax[1].text(3.25, 1.18, r'$\Delta t_i$', color=ACC); ax[1].set_ylim(-.1, 1.5); fmt(*ax); [a.set_yticks([]) for a in ax]; out(fig, 'p5-32-kenar')
    fig, ax = plt.subplots(1, 2, figsize=(9.2, 3.6), gridspec_kw=dict(width_ratios=[1.6, 1])); ax[0].plot(np.arange(6000)/F0*1e6, dt[5000:11000]*1e12, color=COB, lw=1); ax[0].set_xlabel(T('zaman (µs)', 'time (µs)')); ax[0].set_ylabel(r'$\Delta t$ (ps)'); ax[1].hist(dt*1e12, 60, orientation='horizontal', color=COB, alpha=.35, density=True); z = np.linspace(-2.6, 2.6, 200); ax[1].plot(np.exp(-z**2/2/(s*1e12)**2)/np.sqrt(2*np.pi)/(s*1e12), z, color=ACC, lw=2); ax[1].set_xlabel(T('olasılık yoğunluğu (1/ps)', 'probability density (1/ps)')); fmt(*ax); out(fig, 'p5-32-dagilim')
    f, P = psd(2*np.pi*F0*dt, F0, 2**15); m = f > 0; print('integral sigma ps', np.sqrt(P[m].sum()*(f[1]))/2/np.pi/F0*1e12)
    ov = 4; n = 2**19; tt = np.arange(n)/(ov*F0); ph = np.interp(tt*F0, np.arange(len(dt)), 2*np.pi*F0*dt); fv, V = psd(np.sin(2*np.pi*F0*tt + ph), ov*F0, 2**16); fig, ax = plt.subplots(1, 2, figsize=(9.4, 3.7)); k = abs(fv - F0) < 40e6; rb = 1.5*ov*F0/2**16; ax[0].plot((fv[k] - F0)/1e6, 10*np.log10(V[k]*rb/.5), color=COB, lw=1.4); ax[0].set_xlabel(T('$f - f_o$ (MHz)', '$f - f_o$ (MHz)')); ax[0].set_ylabel(T('gerilim spektrumu (dBc)', 'voltage spectrum (dBc)')); ax[1].semilogx(f[m], 10*np.log10(P[m]/2), color=ACC, lw=1.4); ax[1].set_xlim(1e5, 1e9); ax[1].set_xlabel(T('kayma frekansı (Hz)', 'offset frequency (Hz)')); ax[1].set_ylabel(T('faz gürültüsü (dBc/Hz)', 'phase noise (dBc/Hz)')); fmt(*ax); out(fig, 'p5-32-spektrum')
    for L, B in ((-100, 1e6), (-110, 1e6), (-120, 1e7)): p = np.sqrt(2*10**(L/10)*B); print(L, B, 'mrad', p*1e3, 'fs', p/2/np.pi/F0*1e15)
    print('R 2k', np.sqrt(4*1.380649e-23*300*2e3)*1e9, 'nV; L(1M)', 10*np.log10((1e9**2*4*1.380649e-23*300*2e3)/1e12/2))
