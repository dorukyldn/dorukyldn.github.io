"""Q1-06 şekilleri: kaymanın Rabi salınımına etkisi, frekans-zaman haritası (şerit deseni)."""
from q1_05 import *


def pe(D, Om, t): W = np.hypot(D, Om); return (Om/W)**2*np.sin(W*t/2)**2


if __name__ == '__main__':
    fig, ax = plt.subplots(1, 2, figsize=(10, 3.9)); t = np.linspace(0, 4, 600)
    for d, c in ((0, COB), (1, ACC), (3, GR)): ax[0].plot(t, pe(d, 1, t*np.pi), color=c, lw=2.3, label=rf'$\Delta = {d if d != 1 else ""}{"" if d == 0 else chr(92) + "Omega"}$')
    ax[0].set_ylim(0, 1.25); ax[0].legend(frameon=False, ncol=3, loc='upper center', fontsize=11); ax[0].set_xlabel(r'$\Omega t/\pi$'); ax[0].set_ylabel(T('uyarılmış durum olasılığı', 'excited-state probability')); ax[0].margins(x=0)
    d = np.linspace(-6, 6, 600); ax[1].plot(d, 1/(1 + d*d), color=BK, lw=1.8, ls='--', label=T('ulaşılabilen en büyük', 'largest reachable')); ax[1].plot(d, pe(d, 1, np.pi), color=COB, lw=2.4, label=T('π darbesinin sonunda', 'at the end of a π pulse')); ax[1].set_ylim(0, 1.32); ax[1].legend(frameon=False, loc='upper center', fontsize=10.5); ax[1].set_xlabel(r'$\Delta/\Omega$'); ax[1].margins(x=0); fmt(*ax); out(fig, 'q1-06-kayma')
    fig, a = plt.subplots(figsize=(8.4, 4.2)); N, M = 61, 40; D = np.linspace(-60, 60, N); tt = np.linspace(0, 100, M + 1); tt = (tt[1:] + tt[:-1])/2; h = D[1] - D[0]; O = 2*np.pi*20e6
    from matplotlib.collections import PatchCollection
    for lo in np.arange(.05, 1, .1):
        R = [plt.Rectangle((x - h/2, y - 1.25), h, 2.5) for x in D for y in tt if lo <= pe(2*np.pi*x*1e6, O, y*1e-9) < lo + .1]; a.add_collection(PatchCollection(R, fc=COB, ec='none', alpha=min(1, lo + .05)))
    a.set_xlim(-60, 60); a.set_ylim(0, 100); a.set_xlabel(T('kayma (MHz)', 'detuning (MHz)')); a.set_ylabel(T('darbe süresi (ns)', 'pulse length (ns)')); fmt(a); out(fig, 'q1-06-harita')
    h_ = 6.62607e-34; print('atom d=3 e a0, 1 kV/m: Om/2pi MHz', 3*qe*5.29e-11*1e3/h_/1e6, 'kübit d=2e*100um, 25 MHz için alan V/m', 25e6*h_/(2*qe*100e-6)); print('dalga boyu 5 GHz mm', 300/5)
    for d in (1, 2.5, 5, 25): print('kayma MHz', d, '20 ns pi darbesi kaybı', 1 - pe(2*np.pi*d*1e6, 2*np.pi*25e6, 20e-9))
    g = np.linspace(0, 6, 60001); y = pe(g, 1, np.pi); print('pi darbesi yarı yükseklik ±', g[np.argmax(y < .5)], 'ilk sıfır', np.sqrt(3))
