"""Q3-34 şekilleri: ışıkla değişen mekanik yanıt ve doğrusal olmayan denklemlerle sınanması."""
from q3_33 import *


def yayi(D, K_, O=1.):
    """Optik sönüm ve frekans kayması, g² = 1 için."""
    X = lambda w: 1/(-1j*w - 1j*D + K_/2); q = X(O) - np.conj(X(-O)); return 2*q.real, q.imag


if __name__ == '__main__':
    K_, G, D = .3, .004, -1.; w = np.linspace(.94, 1.06, 1500); X = lambda w: 1/(-1j*w - 1j*D + K_/2); fig, ax = plt.subplots(1, 2, figsize=(10.4, 4.1)); a = ax[0]
    for g, c in ((0, GR), (.02, ACC), (.05, COB)): R = 1/(1 - w*w - 1j*w*G - 2j*g*g*(X(w) - np.conj(X(-w)))); a.semilogy(w, np.abs(R), color=c, lw=2.4, label=r'$g/\Omega=$' + dec(g)); s, k = yayi(D, K_); print(g, 'sönüm', G + g*g*s, 'kayma', g*g*k, 'tepe', np.abs(R).max(), 1/(G + g*g*s))
    a.set_xlabel(T('frekans / titreşim frekansı', 'frequency / vibration frequency')); a.set_ylabel(T('mekanik yanıt (göreli)', 'mechanical response (relative)')); a.legend(frameon=False, fontsize=10); a.margins(x=0)
    # tam denklemler: x (birim xzpf*√2 benzeri ölçek), ẍ = -x - Gẋ + 2 g0² |α|², α̇ = i(D + x)α - K/2 α + s
    g = .03; b_ = 1.; e2 = g*g; b = ax[1]; t = np.linspace(0, 500, 25001)
    al = 1.; xb = 2*e2; D0 = D - xb; s = (-(1j*(D0 + xb)) + K_/2)*al
    F = lambda _, y: np.array([y[1], -y[0] - G*y[1] + 2*e2*abs(y[2])**2, (1j*(D0 + y[0]) - K_/2)*y[2] + s]); y = rk(F, np.array([xb + .05, 0, al], complex), t); x = (y[:, 0].real - xb)/.05
    q = G + g*g*yayi(D, K_)[0]; b.plot(t, x, color=COB, lw=.8, label=T('tam denklemler', 'full equations')); b.plot(t, np.exp(-q*t/2), color=ACC, lw=2.2, label=T('doğrusal kuram', 'linear theory')); b.plot(t, np.exp(-G*t/2), color=GR, lw=1.8, ls='--', label=T('ışık yok', 'no light')); b.set_ylim(-1.05, 1.5); b.margins(x=0); b.set_xlabel(T(r'süre $\times\Omega$', r'time $\times\Omega$')); b.set_ylabel(T('titreşim (göreli)', 'vibration (relative)')); b.legend(frameon=False, loc='upper right', fontsize=10, ncol=2); fmt(*ax); out(fig, 'q3-34-dogrusal')
    m = [np.abs(x[(t > u) & (t < u + 7)]).max() for u in (20, 250)]; print('ölçülen sönüm', -2*np.log(m[1]/m[0])/230, 'kuram', q)
