"""Q3-30 şekilleri: iki aynalı oyuğun geçirimi ve içindeki enerjinin boşalması."""
from q2_29 import *
c0 = 299792458.


def ince(R): return np.pi*np.sqrt(R)/(1 - R)


def xz(m, f): return np.sqrt(hbar/2/m/(2*np.pi*f))


if __name__ == '__main__':
    fig, ax = plt.subplots(1, 2, figsize=(10.4, 4.1)); a = ax[0]; x = np.linspace(-.35, 1.35, 4001)
    for R, c in ((.6, GR), (.9, ACC), (.98, COB)): y = 1/(1 + (2*ince(R)/np.pi*np.sin(np.pi*x))**2); a.plot(x, y, color=c, lw=2.2, label=T(f'yansıtma %{R*100:.0f}', f'reflectivity {R*100:.0f}%')); w = x[(y > .5) & (abs(x) < .5)]; print(R, 'incelik', ince(R), 'eğriden', 1/(w[-1] - w[0]))
    a.set_xticks([0, 1]); a.set_xlabel(T('frekans / serbest tayf aralığı', 'frequency / free spectral range')); a.set_ylabel(T('oyuktaki şiddet (göreli)', 'intensity in the cavity (relative)')); a.legend(frameon=False, loc='upper center', fontsize=10); a.margins(x=0); a.set_ylim(0, 1.05)
    L_, R = .01, .9; tr = 2*L_/c0*1e12; n = np.arange(12); b = ax[1]; b.step(np.r_[n, 12]*tr, np.r_[R**(2*n), R**24], where='post', color=COB, lw=2.4, label=T('gidiş dönüşler', 'round trips')); t = np.linspace(0, 12*tr, 200); tau = tr/(1 - R*R); b.plot(t, np.exp(-t/(tr/-np.log(R*R))), color=ACC, lw=1.9, ls='--', label=T('üstel', 'exponential')); b.set_xlabel(T('süre (ps)', 'time (ps)')); b.set_ylabel(T('kalan enerji', 'energy left')); b.legend(frameon=False); b.margins(x=0); b.set_ylim(0, 1.04); fmt(*ax); out(fig, 'q3-30-oyuk')
    print('tr ps', tr, 'STA GHz', 1e3/tr, 'τ', tau, 'F/2π', ince(R)/2/np.pi*tr)
    for R in (.9, .99, .999, .9998): print(R, 'F', ince(R), 'τ ns', ince(R)/2/np.pi*tr/1e3, 'genişlik MHz', 1e6/tr/ince(R))
    for f in (1e6,): z = xz(1e-12, f); print('xzpf fm', z*1e15, 'oran', 8*np.pi*z/1e-6, 'gerekli F', 1e-6/8/np.pi/z)
    z = xz(50e-15, 10e6); print('zar xzpf fm', z*1e15, 'g0 Hz', 6e9/2/50e-9*z, 'MHz/nm', 6e9/2/50e-9*1e-15)
    print('güneş N/m2', 2*1361/c0, '1 mW kuvvet', 2e-3/c0, 'sıcaklık µK', h*1e6/kB*1e6, h*10e6/kB*1e3, h*1e9/kB*1e3)
