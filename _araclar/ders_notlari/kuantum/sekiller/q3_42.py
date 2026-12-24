"""Q3-42 şekilleri: yan bant soğutmasının kuantum sınırı ve gerçek bir zarın fonon sayısı."""
from q3_41 import *


def nson(D, K_, O=1.):
    """Yalnız ışığın belirlediği fonon sayısı: n/(n+1) = yukarı/aşağı."""
    u = 1/((O - D)**2 + K_**2/4); d = 1/((O + D)**2 + K_**2/4); return u/(d - u)


def denge(g, K_, G, nt, D=-1., O=1.):
    """Doğrusal optomekaniğin durağan fonon sayısı (Lyapunov denklemi, tam bağlaşım)."""
    A = np.array([[-K_/2, -D, 0, 0], [D, -K_/2, 2*g, 0], [0, 0, 0, O], [2*g, 0, -O, -G]]); Q = np.diag([K_/2, K_/2, 0, G*(2*nt + 1)]); I = np.eye(4)
    V = np.linalg.solve(np.kron(A, I) + np.kron(I, A), -Q.ravel()).reshape(4, 4); return (V[2, 2] + V[3, 3] - 1)/2, np.linalg.eigvals(A).real.max()


if __name__ == '__main__':
    fig, ax = plt.subplots(1, 2, figsize=(10.4, 4.1)); a, b = ax; D = np.linspace(-4, -.02, 800)
    for K_, c in ((.2, COB), (1., ACC), (4., GR)): y = nson(D, K_); a.semilogy(-D, y, color=c, lw=2.5, label=r'$\kappa/\Omega=$' + dec(K_)); print(K_, 'en az', y.min(), 'Δ', D[y.argmin()], 'formül', (np.sqrt(1 + K_**2/4) - 1)/2, (K_/4)**2, 'Δ=-1', nson(-1, K_))
    a.set_ylim(1e-3, 100); a.margins(x=0); a.set_xticks([0, 1, 2, 3, 4]); a.set_xlabel(T('kırmızı ayar / titreşim frekansı', 'red detuning / vibration frequency')); a.set_ylabel(T('en az fonon', 'minimum phonons')); a.legend(frameon=False)
    K_, G, nt, g0 = .05, 5e-6, 41.2, 246/1e7; n = np.logspace(1, 9.3, 160); y = []; s = []; gg = g0*np.sqrt(n)
    for g in gg: v, l = denge(g, K_, G, nt); y.append(v if l < 0 else np.nan)
    y = np.array(y); go = np.array([g*g*yayi(-1, K_)[0] for g in gg]); s = (go*nson(-1, K_) + G*nt)/(go + G); b.loglog(n, y, color=COB, lw=2.8, label=T('tam hesap', 'full result')); b.loglog(n, s, color=ACC, lw=2, ls='--', label=T('basit formül', 'simple formula')); b.axhline(1, color=GR, lw=1, ls=':'); b.set_xlabel(T('oyuktaki foton', 'photons in cavity')); b.set_ylabel(T('zardaki fonon', 'phonons in membrane')); b.legend(frameon=False); b.set_xlim(10, 2e9); b.set_ylim(1e-4, 100); [q.spines[z].set_visible(False) for q in ax for z in ('top', 'right')]; out(fig, 'q3-42-sogutma')
    for k in (1e2, 1e3, 1e4, 1e5, 1e6, 1e7, 1e8): g = g0*np.sqrt(k); print('%.0e' % k, 'g kHz', g*1e4, 'tam', denge(g, K_, G, nt), 'basit', np.interp(k, n, s)); 
    print('en az', np.nanmin(y), n[np.nanargmin(y)], 'γn/κ', G*nt/K_, 'güç 1e3', 1e3*h*6e9*(1 + K_**2/4)*(2*np.pi*1e7)**2/(2*np.pi*5e5))
