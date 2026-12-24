"""Q3-35 şekilleri: optik sönüm ve yay etkisi; sonlu bir ortamdan çıkan Langevin davranışı."""
from q3_34 import *
if __name__ == '__main__':
    D = np.linspace(-3, 3, 1201); fig, ax = plt.subplots(1, 2, figsize=(10.4, 4.1))
    for K_, c in ((.4, COB), (4., ACC)):
        s, k = yayi(D, K_); ax[0].plot(D, s/np.abs(s).max(), color=c, lw=2.5, label=r'$\kappa/\Omega=$' + dec(K_)); ax[1].plot(D, k/np.abs(k).max(), color=c, lw=2.5); f = K_*(1/((1 + D)**2 + K_**2/4) - 1/((1 - D)**2 + K_**2/4)); print(K_, 'formül farkı', np.abs(s - f).max(), 'en iyi Δ', D[s.argmax()], 'orada kayma/sönüm', k[s.argmax()]/s.max(), 'Δ=-1', yayi(-1, K_))
    for a in ax: a.axhline(0, color=BK, lw=.7); a.margins(x=0); a.set_xlabel(T('uyumsuzluk / titreşim frekansı', 'detuning / vibration frequency')); a.set_ylim(-1.1, 1.1)
    ax[0].set_ylabel(T('optik sönüm (göreli)', 'optical damping (relative)')); ax[1].set_ylabel(T('frekans kayması (göreli)', 'frequency shift (relative)')); ax[0].legend(frameon=False, fontsize=10); fmt(*ax); out(fig, 'q3-35-sonum')
    N, B, g = 600, 6., .1; w = (np.arange(N) + .5)*B/N; c = np.sqrt(2/np.pi*g*B/N)*w; H = np.diag(np.r_[1 + (c*c/w/w).sum(), w*w]); H[0, 1:] = H[1:, 0] = -c; l, V = np.linalg.eigh(H); W = np.sqrt(l); t = np.linspace(0, 120, 2400); rng = np.random.default_rng(4)
    def yol(q0, p0): a, b = V.T@q0, V.T@p0; return (V[0]*(np.cos(np.outer(t, W))*a + np.sin(np.outer(t, W))/W*b)).sum(1)
    z = np.zeros(N + 1); q0 = z.copy(); q0[0] = 4; q0[1:] = 4*c/w/w; x0 = yol(q0, z); print('soğuk ortam farkı', np.abs(x0 - 4*np.exp(-g*t/2)*np.cos(np.sqrt(1 - g*g/4)*t)).max()); q1 = q0.copy(); q1[1:] += rng.normal(size=N)*.6/w; x1 = yol(q1, np.r_[0, rng.normal(size=N)*.6])
    fig, a = plt.subplots(figsize=(8.6, 3.5)); a.plot(t, x1, color=COB, lw=1.5, label=T('ılık ortam', 'warm environment')); a.plot(t, x0, color=ACC, lw=1.5, label=T('soğuk ortam', 'cold environment')); a.margins(x=0); a.set_xlabel(T(r'süre $\times\Omega$', r'time $\times\Omega$')); a.set_ylabel(T('konum', 'position')); a.legend(frameon=False); fmt(a); out(fig, 'q3-35-langevin'); print('geç titreşim rms', x1[t > 80].std(), x0[t > 80].std(), 'dönüş', 2*np.pi*N/B)
    ka, O, g0, gm, n = 2*np.pi*.5e6, 2*np.pi*10e6, 2*np.pi*246, 2*np.pi*50, 1e5; gg = g0*np.sqrt(n); s = gg**2*yayi(-1, ka/O)[0]/O; print('g kHz', gg/2/np.pi/1e3, 'Γ kHz', s/2/np.pi/1e3, 'çarpan', s/gm, 'güç W', n*h*6e9*(O**2 + ka**2/4)/ka, 'fonon 20 mK', kB*.02/h/10e6, 'yay Hz', gg**2*yayi(-1, ka/O)[1]/O/2/np.pi)
