"""P8-62 şekilleri: üç gürültü aktarımı; titremenin bantla değişimi; nicemlemenin beyaz sayılmasının sınanması."""
from ortak import *
from p8_hesap import *
if __name__ == '__main__':
    f = np.logspace(4, 8, 500); s = 2j*np.pi*f; a, z = w(1e6); L = a*(s + z)/s**2; fig, ax = plt.subplots(1, 2, figsize=(9.4, 3.9)); dB = lambda x: 20*np.log10(abs(x)); b = a*s/(s*s + a*s + a*z)
    for v, c, n in ((L/(1 + L), COB, 'TDC'), (b, GR, 'DAC'), (1/(1 + L), ACC, 'VCO')): ax[0].semilogx(f, dB(v), color=c, lw=2.2, label=n)
    ax[0].set_ylim(-50, 8); ax[0].set_xlabel(T('frekans (Hz)', 'frequency (Hz)')); ax[0].set_ylabel(T('aktarım (dB, tepeye göre)', 'transfer (dB, relative to peak)')); ax[0].legend(frameon=False, fontsize=9.5); fu = np.logspace(4.3, 6.8, 200)
    for d, c in ((20e-12, ACC), (5e-12, COB), (1e-12, GR)): y = np.sqrt(s_tdc(d, fu)**2 + s_bir(fu)**2)*1e12; ax[1].loglog(fu, y, color=c, lw=2.2, label=T('TDC adımı', 'TDC step') + f' {d*1e12:.0f} ps'); i = y.argmin(); ax[1].plot(fu[i], y[i], 'o', color=c, ms=6)
    ax[1].set_yticks([.2, .5, 1, 2, 5]); ax[1].yaxis.set_major_formatter(FMT); ax[1].yaxis.set_minor_formatter(plt.NullFormatter()); ax[1].set_xlabel(T('döngü bandı (Hz)', 'loop bandwidth (Hz)')); ax[1].set_ylabel(T('titreme (ps)', 'jitter (ps)')); ax[1].legend(frameon=False, fontsize=9.5); fmt(*ax); out(fig, 'p8-62-titreme')
