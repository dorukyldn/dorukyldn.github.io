"""Q2-29 şekilleri: geçiş olasılığının üç evresi ve daralan frekans süzgeci."""
from q2_28 import *
if __name__ == '__main__':
    M, B = 1201, 60.; w = np.linspace(-B/2, B/2, M); d = w[1] - w[0]; H = np.diag(np.r_[0, w]); H[0, 1:] = H[1:, 0] = np.sqrt(d/2/np.pi); E, V = np.linalg.eigh(H); c = V[0]**2
    t = np.geomspace(1e-3, 10, 500); y = 1 - np.abs((c*np.exp(-1j*np.outer(t, E))).sum(1))**2; print('kısa', y[0]/(B/2/np.pi*t[0]**2), 'orta', [(x, float(np.interp(x, t, y)/x)) for x in (.05, .1, .2, .5)])
    fig, ax = plt.subplots(1, 2, figsize=(10.4, 4.1)); a = ax[0]; a.loglog(t, y, color=COB, lw=2.8, label=T('tam çözüm', 'exact')); a.loglog(t, t, color=ACC, lw=1.7, ls='--', label=T('altın kural', 'golden rule')); a.loglog(t, B/2/np.pi*t*t, color=GR, lw=1.5, ls=':', label=T('kısa süre', 'short time')); a.set_ylim(1e-5, 3); a.set_xlabel(T(r'süre $\times\gamma$', r'time $\times\gamma$')); a.set_ylabel(T('geçiş olasılığı', 'transition probability')); a.legend(frameon=False, loc='lower right'); a.margins(x=0)
    x = np.linspace(-30, 30, 1500); b = ax[1]
    for s, c_ in ((20, GR), (50, ACC), (200, COB)): b.plot(x, s/1e3*np.sinc(x*s/1e3)**2, color=c_, lw=2.2, label=f'{s} ns')
    b.set_xlabel(T('frekans farkı (MHz)', 'frequency offset (MHz)')); b.set_ylabel(T('ağırlık (1/MHz)', 'weight (1/MHz)')); b.legend(frameon=False); b.margins(x=0); b.set_ylim(0, .21); fmt(*ax); out(fig, 'q2-29-altin')
    C_, w_ = 77.5e-15, 2*np.pi*6e9
    for Cc in (.1e-15, 1e-15): S = 2*hbar*w_*50; Q2 = hbar*w_*C_/2; G = Q2*(Cc/C_)**2*S/hbar**2; print('Cc', Cc, 'T1 µs altın kural', 1e6/G, 'devre', C_/(w_**2*50*Cc**2)*1e6)
