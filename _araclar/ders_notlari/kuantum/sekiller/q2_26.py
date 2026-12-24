"""Q2-26 şekilleri: transmon merdiveni ve çok kipli ortama kendiliğinden ışıma."""
from q2_25 import *
if __name__ == '__main__':
    Cq, Lq = 65e-15, 14e-9; Ej = (F0_/2/np.pi)**2/Lq/h/1e9; Ec = qe**2/2/Cq/h/1e9; e = cpb(Ec, Ej, 0, 15); print('Ej', Ej, 'Ec', Ec, 'oran', Ej/Ec, 'kısa', np.sqrt(8*Ec*Ej) - Ec, 'tam', np.diff(e)[:4], 'φzpf', (2*Ec/Ej)**.25, 'Φ0 cinsinden', (2*Ec/Ej)**.25/2/np.pi, 'Nzpf', .5/(2*Ec/Ej)**.25, 'T', h*5e9/kB)
    # tek uyarılmalı altuzay: kübit + M kip, Γ = 2π g² / δ
    M, B = 1201, 60.; w = np.linspace(-B/2, B/2, M); d = w[1] - w[0]; G = 1.; H = np.diag(np.r_[0, w]); H[0, 1:] = H[1:, 0] = np.sqrt(G*d/2/np.pi); E, V = np.linalg.eigh(H); c = V[0]**2
    P = lambda t: np.abs((c*np.exp(-1j*np.outer(t, E))).sum(1))**2
    t = np.linspace(0, 5, 400); p = P(t); print('üstelden fark', np.abs(p - np.exp(-t)).max(), 'P(1)', P([1.]), 'α', G*B/2/np.pi, 'kısa', 1 - P([.002, .004]), G*B/2/np.pi*np.array([.002, .004])**2, 'dirilme', 2*np.pi/d)
    fig, ax = plt.subplots(1, 2, figsize=(10.4, 4.1)); a = ax[0]; a.plot(t, p, color=COB, lw=2.6, label=T('1201 kip, tam çözüm', '1201 modes, exact')); a.plot(t[::16], np.exp(-t[::16]), 'o', color=ACC, ms=5, label=T('üstel', 'exponential')); a.set_xlabel(T(r'süre $\times\gamma$', r'time $\times\gamma$')); a.set_ylabel(T('uyarılmış kalma olasılığı', 'probability of staying excited')); a.legend(frameon=False); a.margins(x=0); a.set_ylim(0, 1.03)
    M2 = 13; w = np.linspace(-6, 6, M2); d = w[1] - w[0]; H = np.diag(np.r_[0, w]); H[0, 1:] = H[1:, 0] = np.sqrt(G*d/2/np.pi); E, V = np.linalg.eigh(H); c = V[0]**2; t = np.linspace(0, 16, 1200); b = ax[1]; b.plot(t, P(t), color=COB, lw=2.2, label=T('13 kip', '13 modes')); b.plot(t, np.exp(-t), color=ACC, lw=1.8, ls='--', label=T('üstel', 'exponential')); b.set_xlabel(T(r'süre $\times\gamma$', r'time $\times\gamma$')); b.legend(frameon=False); b.margins(x=0); b.set_ylim(0, 1.03); fmt(*ax); out(fig, 'q2-26-isima'); print('13 kip dirilme', 2*np.pi/d)
    print('Q', 2*np.pi*5e9*100e-6, 'salınım', 5e9*100e-6, '20 ns kapı', 1 - np.exp(-20e-9/100e-6), 'uyarılmış 50/100 mK', [1/(1 + np.exp(h*5e9/kB/T_)) for T_ in (.02, .05, .1, 1)])
