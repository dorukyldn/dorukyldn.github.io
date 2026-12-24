"""Q2-28 şekilleri: faz yitimi (hızlı ve yavaş gürültü, yankı) ve kuantum gürültü tayfı."""
from q2_27 import *
if __name__ == '__main__':
    rng = np.random.default_rng(1); n, R = 401, 8000; t = np.linspace(0, 20, n); d = t[1]; s = 2*np.pi*.05
    gp = 1/6; w = np.cumsum(rng.normal(0, np.sqrt(2*gp*d), (R, n)), 1); hiz = np.abs(np.exp(1j*w).mean(0)); w0 = rng.normal(0, s, R); yav = np.abs(np.exp(1j*np.outer(t, w0)).mean(1)); print('T2* µs', np.sqrt(2)/s, 'hızlı fark', np.abs(hiz - np.exp(-gp*(t + d))).max(), 'yavaş', np.abs(yav - np.exp(-(s*t)**2/2)).max())
    fig, ax = plt.subplots(1, 2, figsize=(10.4, 4.1)); a = ax[0]; a.plot(t, hiz, color=COB, lw=2.4, label=T('hızlı gürültü', 'fast noise')); a.plot(t, yav, color=ACC, lw=2.4, label=T('yavaş gürültü', 'slow noise')); a.plot(t, np.exp(-t/100), color=GR, lw=1.8, ls='--', label=T('yavaş gürültü, yankıyla', 'slow noise with echo')); a.set_xlabel(T('süre (µs)', 'time (µs)')); a.set_ylabel(T('eşevre (göreli)', 'coherence (relative)')); a.legend(frameon=False, fontsize=10, loc='center right', bbox_to_anchor=(1, .6)); a.margins(x=0); a.set_ylim(0, 1.04)
    f = np.linspace(-12, 12, 802); SV = lambda f, T_: 2*50*hbar*2*np.pi*f*1e9/(1 - np.exp(-h*f*1e9/kB/T_)); b = ax[1]
    for T_, c, l in ((.01, COB, '10 mK'), (.15, ACC, '150 mK'), (.5, GR, '500 mK')): b.plot(f, SV(f, T_)*1e22, color=c, lw=2.4, label=l)
    b.axvline(0, color=BK, lw=.8); b.set_xlabel(T('frekans (GHz)', 'frequency (GHz)')); b.set_ylabel(T(r'gürültü ($10^{-22}$ V$^2$/Hz)', r'noise ($10^{-22}$ V$^2$/Hz)')); b.legend(frameon=False, loc='upper left'); b.margins(x=0); b.set_ylim(0, 12); fmt(*ax); out(fig, 'q2-28-faz')
    e = np.diag([0, 1.]).astype(complex)
    for c in (1, 2): t, Y = lind(0*e, [np.sqrt(c)*e], np.full((2, 2), .5, complex), 2); print('çarpan', c, 'eşevre hızı', -np.log(abs(Y[-1][0, 1])*2)/2)
    print('T2', 1/(1/100 + 1/30), 'oran 50 mK', np.exp(-h*6e9/kB/.05), '4K', np.exp(-h*6e9/kB/4), 'SV T=0, 4K nV', [np.sqrt(SV(6., x))*1e9 for x in (.001, 4)], 'klasik', np.sqrt(2*kB*4*50)*1e9)
    k = 2*np.pi*2e6; print('foton kaynaklı Tφ µs', 1e6/(k*.00316/2))
