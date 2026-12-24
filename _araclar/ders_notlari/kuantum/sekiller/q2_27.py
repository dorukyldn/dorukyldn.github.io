"""Q2-27 şekilleri: Lindblad denklemiyle foton sayısının kaybı ve ısıl dengeye gidiş."""
from q2_26 import *


def lind(H, Ls, r, t, n=400):
    """dρ/dt = -i[H,ρ] + ΣD[L]ρ, dördüncü derece Runge-Kutta; Ls çarpanları içerir."""
    K = sum(l.conj().T@l for l in Ls)/2; F = lambda r: -1j*(H@r - r@H) + sum(l@r@l.conj().T for l in Ls) - K@r - r@K
    d = t/n; Y = [r]
    for _ in range(n): a = F(r); b = F(r + d/2*a); c = F(r + d/2*b); e = F(r + d*c); r = r + d/6*(a + 2*b + 2*c + e); Y.append(r)
    return np.linspace(0, t, n + 1), np.array(Y)


if __name__ == '__main__':
    N = 16; a_ = yok(N).astype(complex); nn = a_.conj().T@a_; I5 = np.zeros((N, N), complex); I5[5, 5] = 1
    t, Y = lind(0*nn, [a_], I5, 4); P = np.real(np.einsum('tii->ti', Y)); m = P@np.arange(N); print('ortalama fark', np.abs(m - 5*np.exp(-t)).max(), 'iz', np.abs(P.sum(1) - 1).max(), 'P5(0.2)', np.interp(.2, t, P[:, 5]), np.exp(-1))
    rng = np.random.default_rng(3); fig, ax = plt.subplots(1, 2, figsize=(10.4, 4.1)); A = ax[0]
    for i in range(4): tt = np.r_[0, np.cumsum([rng.exponential(1/k) for k in range(5, 0, -1)]), 9]; A.step(tt, [5, 4, 3, 2, 1, 0, 0], where='post', color=GR, lw=1.3, label=T('tek tek denemeler', 'single runs') if i == 0 else None)
    A.plot(t, m, color=COB, lw=2.8, label=T('ortalama', 'average')); A.set_xlim(0, 4); A.set_ylim(0, 5.3); A.set_xlabel(T(r'süre $\times\gamma$', r'time $\times\gamma$')); A.set_ylabel(T('foton sayısı', 'photon number')); A.legend(frameon=False)
    B = ax[1]; nt = 1.
    N = 40; b_ = yok(N).astype(complex); k = np.arange(N)
    for s, c in ((0, COB), (4, ACC)): r = np.zeros((N, N), complex); r[s, s] = 1; t, Y = lind(0*b_, [np.sqrt(1 + nt)*b_, np.sqrt(nt)*b_.conj().T], r, 5, 3000); y = np.real(np.einsum('tii->ti', Y))@k; B.plot(t, y, color=c, lw=2.6, label=T(f'{s} fotondan', f'from {s} photons')); print('ısıl', s, np.abs(y - nt - (s - nt)*np.exp(-t)).max()); p = np.real(np.diag(Y[-1])); print(p[1]/p[0], nt/(1 + nt))
    B.axhline(1, color=GR, ls='--', lw=1.3); B.set_xlabel(T(r'süre $\times\gamma$', r'time $\times\gamma$')); B.legend(frameon=False); B.margins(x=0); B.set_ylim(0, 4.2); fmt(*ax); out(fig, 'q2-27-lindblad')
    s = np.array([[0, 1], [0, 0]], complex); g1, g2 = 1., .3; t, Y = lind(0*s, [np.sqrt(g1)*s, np.sqrt(g2)*s.T], np.full((2, 2), .5, complex), 3); print('eşevre oranı', -np.log(abs(Y[-1][0, 1])/.5)/3, (g1 + g2)/2)
    print('n_th', [(T_, 1/(np.exp(h*6e9/kB/T_) - 1)) for T_ in (.01, .02, .05, .1, 4)], 'κ=2MHz ömür ns', 1e9/(2*np.pi*2e6))
