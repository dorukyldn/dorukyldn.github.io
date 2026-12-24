"""Q1-15 şekilleri: kesik uzayda komütatör, foton çiftlenmesi (g2)."""
from q1_14 import *

if __name__ == '__main__':
    N = 10; A = yok(N); D = np.diag(A @ A.conj().T - A.conj().T @ A).real; fig, ax = plt.subplots(1, 2, figsize=(10, 3.9), gridspec_kw=dict(width_ratios=(1, 1.2))); ax[0].bar(range(N), D, color=[COB]*(N - 1) + [ACC], width=.8); ax[0].axhline(0, color=GR, lw=.8); ax[0].set_xlabel('n'); ax[0].set_ylabel(r'$[\hat a, \hat a^\dagger]_{nn}$'); print(D)
    m = np.linspace(.2, 6, 300); b = ax[1]; b.plot(m, 3 + 1/m, color=ACC, lw=2.4, label=T('sıkıştırılmış boşluk', 'squeezed vacuum')); b.axhline(2, color=GR, lw=2.4, label=T('ısıl', 'thermal')); b.axhline(1, color=COB, lw=2.4, label=T('eşevreli', 'coherent')); k = np.arange(1, 7); b.plot(k, 1 - 1/k, 'o', color=BK, ms=7, label=T('sayı durumu', 'number state')); b.set_ylim(0, 8.5); b.set_xlim(0, 6.2); b.set_xlabel(T('ortalama foton sayısı', 'mean photon number')); b.set_ylabel(r'$g^{(2)}(0)$'); b.legend(frameon=False, fontsize=10); fmt(*ax); out(fig, 'q1-15-ciftlenme')
    N = 40; A = yok(N); C = A.conj().T; n = 5; e = np.eye(N)[n]; P = np.linalg.matrix_power; print('a†3a4a†', (e @ P(C, 3) @ P(A, 4) @ C @ e).real, (n+1)*n*(n-1)*(n-2), 'a3a†4a', (e @ P(A, 3) @ P(C, 4) @ A @ e).real, (n+3)*(n+2)*(n+1)*n)
    B = .3*C; print('[a,e^bC]', abs((A @ usm(B) - usm(B) @ A - .3*usm(B))[:20, :20]).max()); G = lambda p: ((p*np.arange(len(p))*(np.arange(len(p)) - 1)).sum()/(p*np.arange(len(p))).sum()**2)
    v = abs(sikistir(.8, 160)[:, 0])**2; print('g2 sıkışık', G(v), 3 + 1/np.sinh(.8)**2); m = 2.; q = np.arange(400); print('ısıl', G((m/(1 + m))**q/(1 + m)), 'sayı', G(np.eye(9)[4]))
