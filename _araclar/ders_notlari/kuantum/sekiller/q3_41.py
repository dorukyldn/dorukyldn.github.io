"""Q3-41 şekilleri: foton sayısına göre kayan mekanik potansiyel ve tek fotonun aynayla dolanması."""
from q3_40 import *
if __name__ == '__main__':
    N = 60; b = yok(N); x = b + b.T; G = .5; m = b.T@b
    for n in range(4): E = np.linalg.eigvalsh(m - G*n*x)[:3]; print(n, E, 'beklenen', -G*G*n*n)
    fig, ax = plt.subplots(1, 2, figsize=(10.4, 4.1)); a, c = ax; q = np.linspace(-3.4, 6.4, 500)
    for n, k in ((0, GR), (1, COB), (2, ACC)):
        U = q*q/4 - n*q; a.plot(q, U, color=k, lw=2.2); a.plot([2*n - 1.41, 2*n + 1.41], [-n*n + .5]*2, color=k, lw=1.6); a.plot(2*n, -n*n, 'o', color=k, ms=5); a.text(2*n - 1.7*(n == 0), -n*n - .75, str(n) + T(' foton', ' photons' if n != 1 else ' photon'), color=k, ha='center', fontsize=11)
    a.set_ylim(-5.4, 3.5); a.set_xlabel(T('konum (sıfır noktası salınımı)', 'position (zero-point units)')); a.set_ylabel(T(r'enerji / $\hbar\Omega$', r'energy / $\hbar\Omega$'))
    t = np.linspace(0, 2.5, 501)
    for g, k in ((.2, GR), (.5, COB), (1., ACC)):
        E, V = np.linalg.eigh(m - g*x); y = np.array([abs(V[0]@(np.exp(-2j*np.pi*E*s)*V[0])) for s in t]); f = np.exp(-g*g*(1 - np.cos(2*np.pi*t))); c.plot(t, y, color=k, lw=2.5, label=r'$g_0/\Omega=$' + dec(g)); print(g, 'fark', np.abs(y - f).max(), 'en az', y.min())
    c.set_ylim(0, 1.45); c.set_yticks([0, .25, .5, .75, 1]); c.margins(x=0); c.set_xlabel(T('süre (titreşim periyodu)', 'time (vibration periods)')); c.set_ylabel(T('foton eşevresi', 'photon coherence')); c.legend(frameon=False, ncol=3, fontsize=9.5, loc='upper center'); fmt(*ax); out(fig, 'q3-41-kerr')
    for ad, g, O, ka in (('zar', 246, 1e7, 5e5), ('ayna', 87, 1e6, 1e6)): print(ad, 'Kerr Hz', g*g/O, 'κ oranı', g*g/O/ka, 'foton (kayma=κ/2)', ka/2/(2*g*g/O))
