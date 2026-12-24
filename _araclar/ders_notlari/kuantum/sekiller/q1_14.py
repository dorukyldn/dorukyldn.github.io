"""Q1-14 şekilleri: sıkıştırılmış durum faz düzleminde, faza göre gürültü, sayı dağılımı, kaybın etkisi. Yardımcı: sikistir()."""
from q1_13 import *


def sikistir(xi, N): a = yok(N); A = a.conj().T @ a.conj().T; return usm(.5*xi*A - .5*np.conj(xi)*(a @ a))


if __name__ == '__main__':
    r = np.log(10)/2; w = np.linspace(0, 2*np.pi, 300); fig, ax = plt.subplots(1, 2, figsize=(10, 4.2)); a = ax[0]; r1 = .7
    a.plot(np.cos(w), np.sin(w), color=GR, lw=1.8, ls='--'); a.fill(np.exp(r1)*np.cos(w), np.exp(-r1)*np.sin(w), fc=COB, alpha=.3, ec=COB, lw=1.8); a.axhline(0, color=GR, lw=.7); a.axvline(0, color=GR, lw=.7); a.text(-1.15, 1.05, T('boşluk', 'vacuum'), fontsize=11, color=BK); a.text(1.0, -.85, T('sıkıştırılmış', 'squeezed'), fontsize=11, color=COB); a.set_aspect('equal'); a.set_xlim(-2.4, 2.4); a.set_ylim(-1.7, 1.7); a.set_xlabel('X'); a.set_ylabel('Y')
    p = np.linspace(0, 180, 400); b = ax[1]; V = np.exp(2*r)*np.cos(np.deg2rad(p))**2 + np.exp(-2*r)*np.sin(np.deg2rad(p))**2; b.plot(p, 10*np.log10(V), color=COB, lw=2.5); b.axhline(0, color=GR, lw=1.8, ls='--'); b.set_xlabel(T('ölçüm fazı (derece)', 'measurement phase (degrees)')); b.set_ylabel(T('gürültü, boşluğa göre (dB)', 'noise relative to vacuum (dB)')); b.margins(x=0); fmt(*ax); b.set_xticks(range(0, 181, 30)); out(fig, 'q1-14-elips')
    print('boşluk altı faz aralığı', np.ptp(p[V < 1]), '1 derece hata dB', 10*np.log10(np.exp(2*r)*np.sin(np.deg2rad(1))**2 + np.exp(-2*r)*np.cos(np.deg2rad(1))**2), '5', 10*np.log10(10*np.sin(np.deg2rad(5))**2 + .1*np.cos(np.deg2rad(5))**2))
    N = 160; S = sikistir(1.0, N); v = S[:, 0]; A = yok(N); X, Y = A + A.conj().T, 1j*(A.conj().T - A); e = lambda O: (v.conj() @ O @ v).real; print('VarX,Y', e(X @ X), np.exp(2), e(Y @ Y), np.exp(-2), 'n', e(A.conj().T @ A), np.sinh(1)**2)
    x = .6*np.exp(.7j); S = sikistir(x, 80); A = yok(80); print('S†aS', abs((S.conj().T @ A @ S - A*np.cosh(.6) - A.conj().T*np.exp(.7j)*np.sinh(.6))[:20, :20]).max())
    fig, ax = plt.subplots(1, 2, figsize=(10, 3.8)); n = np.arange(0, 17); v = sikistir(r, 200)[:, 0]; ax[0].bar(n, abs(v[:17])**2, color=COB, width=.8); ax[0].set_xticks(range(0, 17, 2)); ax[0].set_xlabel(T('foton sayısı', 'photon number')); ax[0].set_ylabel(T('olasılık', 'probability')); print('10 dB: r', r, 'n', np.sinh(r)**2, 'P0', abs(v[0])**2, 1/np.cosh(r))
    k = np.linspace(0, 100, 300)
    for d, c in ((3, GR), (10, COB), (20, ACC)): y = -10*np.log10((1 - k/100)*10**(-d/10) + k/100); ax[1].plot(k, y, color=c, lw=2.4, label=f'{d} dB')
    ax[1].legend(frameon=False, title=T('kaynakta', 'at the source')); ax[1].set_xlabel(T('kayıp (%)', 'loss (%)')); ax[1].set_ylabel(T('kalan sıkıştırma (dB)', 'remaining squeezing (dB)')); ax[1].margins(x=0); ax[1].set_ylim(0, 21); fmt(*ax); ax[0].set_xticks(range(0, 17, 2)); out(fig, 'q1-14-kayip')
    for d in (10, 20): print(d, [round(-10*np.log10((1 - q)*10**(-d/10) + q), 2) for q in (.01, .1, .5)])
    print('1 dB hat kaybı', 1 - 10**-.1, -10*np.log10(10**-.1*.1 + 1 - 10**-.1))
