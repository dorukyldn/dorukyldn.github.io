"""Q1-11 şekilleri: izinli kipler (periyodik kutu, aynalı kovuk), boşluk alanının kip hacmiyle değişimi."""
from q1_10 import *
e0, c0 = 8.8541878e-12, 2.99792458e8


def Evac(f, V, k=2): return np.sqrt(hbar*2*np.pi*f/(k*e0*V))


if __name__ == '__main__':
    fig, ax = plt.subplots(1, 2, figsize=(10, 3.9), sharey=True); k = np.linspace(-6, 6, 200)
    for a, m, s, c in ((ax[0], np.array([-6, -4, -2, 2, 4, 6]), T('periyodik kutu: ilerleyen dalga', 'periodic box: travelling waves'), COB), (ax[1], np.arange(1, 7), T('aynalı kovuk: duran dalga', 'mirrored cavity: standing waves'), ACC)): a.plot(k, abs(k), color=GR, lw=1.3); a.plot(m, abs(m), 'o', color=c, ms=8); a.set_title(s, fontsize=12); a.set_xlabel(r'$kL/\pi$'); a.set_xlim(-6.4, 6.4); a.set_xticks(range(-6, 7, 2))
    ax[0].set_ylabel(r'$\omega L/\pi c$'); ax[0].set_ylim(0, 6.5); fmt(*ax); out(fig, 'q1-11-kipler')
    fig, a = plt.subplots(figsize=(8.8, 4.1)); V = np.logspace(-19, -2, 300)
    for f, c, n in ((6e9, COB, '6 GHz'), (5e14, ACC, '500 THz')): a.loglog(V, Evac(f, V), color=c, lw=2.5, label=n)
    P = ((6e9, .05**3, T('boş kovuk', 'hollow cavity')), (6e9, 1e-5*1e-5*1e-2, T('çip üstü hat', 'on-chip line')), (5e14, 1e-18, '1 µm³'))
    for f, v, n in P: y = Evac(f, v); a.plot([v], [y], 'o', color=BK, ms=7); a.annotate(n, (v, y), xytext=(8, 7), textcoords='offset points', fontsize=11); print(n, v, y, 'V/m')
    a.set_xlabel(T('kip hacmi (m³)', 'mode volume (m³)')); a.set_ylabel(T('boşluk alanı (V/m)', 'vacuum field (V/m)')); a.legend(frameon=False); fmt(a); out(fig, 'q1-11-bosluk')
    h = 6.62607e-34; print('1 pW 6 GHz foton/s', 1e-12/h/6e9, '1 mW 500 THz', 1e-3/h/5e14, 'çip hattı gerilim 10 um uV', Evac(6e9, 1e-12)*1e-5*1e6); print('çip hattı, d=2e*100um: g/2pi MHz', 2*qe*1e-4*Evac(6e9, 1e-12)/h/1e6)
    # periyodik koşul sağlaması
    y = np.linspace(0, 1, 100001)[:-1]
    for kl in (2*np.pi, np.pi, 3*np.pi): print('kL/pi', kl/np.pi, 'uç farkı', np.cos(.4) - np.cos(kl + .4), 'cos2 ort', (np.cos(kl*y)**2).mean())
