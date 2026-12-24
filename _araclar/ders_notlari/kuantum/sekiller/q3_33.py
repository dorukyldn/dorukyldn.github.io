"""Q3-33 şekilleri: gecikmeli kuvvetin çizdiği ilmek ve ısıl titreşimin gürültü tayfı."""
from q3_32 import *


def rk(F, y, t):
    """Sabit adımlı dördüncü derece Runge-Kutta; bütün anları döndürür."""
    d = t[1] - t[0]; Y = [y]
    for s in t[:-1]: a = F(s, y); b = F(s + d/2, y + d/2*a); c = F(s + d/2, y + d/2*b); e = F(s + d, y + d*c); y = y + d/6*(a + 2*b + 2*c + e); Y.append(y)
    return np.array(Y)


if __name__ == '__main__':
    fig, ax = plt.subplots(1, 2, figsize=(10.4, 4.2)); a = ax[0]; x = np.linspace(-2.2, 2.2, 400); a.plot(x, 1/(1 + 4*x*x), color=GR, lw=1.4, ls='--'); t = np.linspace(0, 16*np.pi, 6401); O = .5  # κ = 1, konum yarı genişlik birimi değil, κ cinsinden kayma
    for m, c in ((-.6, COB), (.6, ACC)): X = lambda s: m + .45*np.sin(s); z = rk(lambda s, z: ((1j*X(s) - .5)*z + .5)/O, 0j, t); i = slice(-801, None); F = np.abs(z[i])**2; xx = X(t[i]); a.plot(xx, F, color=c, lw=2.4); W = np.sum((F[1:] + F[:-1])/2*np.diff(xx)); print('yan', m, 'iş', W); j = 100 if m < 0 else 500; [a.annotate('', xy=(xx[q + 12], F[q + 12]), xytext=(xx[q], F[q]), arrowprops=dict(arrowstyle='-|>', color=c, lw=1.6, mutation_scale=16)) for q in (60, 400)]; a.text(m*2.1, .72, T('soğutur', 'cools') if m < 0 else T('ısıtır', 'heats'), color=c, ha='center', fontsize=12)
    a.set_xlabel(T('ayna konumu (rezonans genişliği)', 'mirror position (resonance widths)')); a.set_ylabel(T('ışınım kuvveti (göreli)', 'radiation force (relative)')); a.margins(x=0); a.set_ylim(0, 1.04)
    rng = np.random.default_rng(5); g, d, n, K = .08, .05, 2**14, 60; M = np.array([[0, 1.], [-1, -g]]); E, V = np.linalg.eig(M); A = (V@np.diag(np.exp(E*d))@np.linalg.inv(V)).real; Q = np.eye(2) - A@A.T; ch = np.linalg.cholesky(Q); y = rng.normal(size=(2, K)); X = np.empty((n, K))
    for i in range(n): y = A@y + ch@rng.normal(size=(2, K)); X[i] = y[0]
    w = 2*np.pi*np.fft.fftfreq(n, d); P = np.abs(np.fft.fft(X, axis=0))**2*d/n; o = np.argsort(w); w = w[o]; P = P[o]; S = 2*g/((1 - w*w)**2 + (g*w)**2); b = ax[1]; b.plot(w, P[:, 0]/S.max(), color=GR, lw=.7, alpha=.8, label=T('tek ölçüm', 'single run')); b.plot(w, P.mean(1)/S.max(), color=COB, lw=2, label=T('60 ortalama', 'average of 60')); b.plot(w, S/S.max(), color=ACC, lw=1.5, ls='--', label=T('kuram', 'theory')); print('alan', P.mean(1).sum()*(w[1] - w[0])/2/np.pi, 'x²', (X**2).mean())
    b.set_xlim(-1.6, 1.6); b.set_ylim(0, 1.7); b.set_xlabel(T('frekans / titreşim frekansı', 'frequency / vibration frequency')); b.set_ylabel(T('gürültü tayfı (göreli)', 'noise spectrum (relative)')); b.legend(frameon=False, loc='upper center', fontsize=10); fmt(*ax); out(fig, 'q3-33-gurultu')
    G = 2*np.pi*10
    for T_ in (300, .01): print(T_, 'K: x pm', np.sqrt(kB*T_/k_)*1e12, 'fonon', kB*T_/h/f_, 'tepe fm/√Hz', np.sqrt(2*kB*T_/k_/G)*1e15)
    print('faz rad/pm', 4*c0/lam/.01*1e-12/1e6, 'κ τ', 1/(2*np.pi*1e6))
