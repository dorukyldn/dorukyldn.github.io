"""Q2-24 şekilleri: transmonun kuyusu ve düzeyleri, yük duyarlılığı ile eşitsizliğin E_J/E_C'ye bağlılığı."""
from q2_23 import *

if __name__ == '__main__':
    Ec = .25; Ej = 6.25**2/8/Ec; e = cpb(Ec, Ej, 0, 15); f = np.diff(e); print('Ej', Ej, 'oran', Ej/Ec, 'f', f[:4], 'α MHz', (f[1] - f[0])*1e3, 'yaklaşık', np.sqrt(8*Ec*Ej) - Ec, 'C fF', qe**2/2/(Ec*1e9*h)*1e15, 'Ic nA', Ej*1e9*h*2*np.pi/F0_*1e9, 'LJ nH', F0_**2/4/np.pi**2/(Ej*1e9*h)*1e9, 'φzpf', (2*Ec/Ej)**.25, 'kaç düzey', (e < Ej).sum())
    e5 = cpb(Ec, Ej, .5, 15); print('yük duyarlığı kHz', [(np.diff(e5)[i] - f[i])*1e6 for i in range(3)])
    n = 1201; p = np.linspace(-np.pi, np.pi, n); d = p[1] - p[0]; H = np.diag(8*Ec/d/d - Ej*np.cos(p)) - 4*Ec/d/d*(np.eye(n, k=1) + np.eye(n, k=-1)); m = 401; s = slice(0, n, 3); w, v = np.linalg.eigh(np.diag(8*Ec/(3*d)**2 - Ej*np.cos(p[s])) - 4*Ec/(3*d)**2*(np.eye(m, k=1) + np.eye(m, k=-1))); print('ızgara f', np.diff(w[:4]))
    fig, ax = plt.subplots(1, 2, figsize=(10.4, 4.3)); a = ax[0]; a.plot(p/np.pi, -Ej*np.cos(p), color=BK, lw=2); a.plot(p/np.pi, Ej*(p*p/2 - 1), color=GR, lw=1.3, ls='--')
    for i, c in zip(range(4), (COB, ACC, GR, GR)): y = v[:, i]; y = y*np.sign(y[np.abs(y).argmax()])*18; k = Ej*(1 - np.cos(p[s])) - Ej < w[i] + 6; a.plot(p[s]/np.pi, w[i] + y*.9, color=c, lw=1.9); a.axhline(w[i], color=c, lw=.7, xmin=.12, xmax=.88)
    a.set_ylim(-21, 21); a.set_xlim(-1, 1); a.set_xlabel(r'$\varphi/\pi$'); a.set_ylabel(T('enerji (GHz)', 'energy (GHz)'))
    R = np.linspace(1, 100, 100); S, A = [], []
    for r in R: Ec_ = 1.; E1, E2 = cpb(1., r, 1e-6, 15), cpb(1., r, .5, 15); g1, g2 = np.diff(E1), np.diff(E2); S.append(abs(g2[0] - g1[0])/((g1[0] + g2[0])/2)); A.append(abs(g2[1] - g2[0])/g2[0])
    b = ax[1]; b.semilogy(R, S, color=COB, lw=2.6, label=T('yük duyarlığı', 'charge sensitivity')); b.semilogy(R, A, color=ACC, lw=2.6, label=T('eşitsizlik', 'anharmonicity')); b.set_xlabel(r'$E_J/E_C$'); b.set_ylabel(T('kübit frekansına oranı', 'ratio to qubit frequency')); b.legend(frameon=False, loc='upper right', fontsize=10); b.margins(x=0); b.set_ylim(1e-9, 3e1); fmt(*ax); out(fig, 'q2-24-transmon')
    for r in (1, 20, 50, 78): i = int(r) - 1; print('oran', R[i], 'yük', S[i], 'eşitsizlik', A[i])
    M = np.linalg.matrix_power((yok(30) + yok(30).T), 4); print('dörtlü köşegen', np.diag(M).real[:4], [6*q*q + 6*q + 3 for q in range(4)])
