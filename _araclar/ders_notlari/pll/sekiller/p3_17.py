"""P3-17 şekilleri: faz hatasının sıfır geçişleriyle tanımı; mikser PD eğrisi, kazancı ve yanlış yöne iten bölgeler."""
from ortak import *
if __name__ == '__main__':
    t = np.linspace(0, 2.3, 1400); d = .16; s = lambda x: np.sin(2*np.pi*x); q = lambda x: np.where((x % 1) < .5, 1., -1.)
    fig, ax = plt.subplots(3, 1, figsize=(8.4, 5.8), sharex=True)
    for a, f, g, n in zip(ax, (s, s, q), (s, q, q), (T('sinüs / sinüs', 'sine / sine'), T('sinüs / kare', 'sine / square'), T('kare / kare', 'square / square'))):
        a.plot(t, f(t), color=COB, lw=2); a.plot(t, g(t - d), color=ACC, lw=2); a.axhline(0, color=GR, lw=.7)
        for k in (0, 1, 2): a.axvspan(k, k + d, color=GR, alpha=.25)
        a.text(1 + d/2, 1.12, r'$\Delta t$', ha='center', va='bottom', fontsize=12); a.set_yticks([]); a.set_ylim(-1.2, 1.65); a.set_title(n, loc='left', fontsize=11); fmt(a); a.spines['left'].set_visible(False)
    ax[2].set_xlabel(T('zaman / periyot', 'time / period')); fig.tight_layout(); out(fig, 'p3-17-tanim')
    x = np.linspace(-270, 270, 800); r = np.radians(x); fig, a = plt.subplots(figsize=(8.2, 4)); a.axvspan(-90, 90, color=COB, alpha=.1); a.plot(x, .5*np.sin(r), color=COB, lw=2.4, label=T(r'ortalama çıkış (V)', 'average output (V)')); a.plot(x, .5*np.cos(r), color=ACC, lw=2, ls='--', label=r'$K_{PD}$ (V/rad)'); a.axhline(0, color=BK, lw=.8)
    a.set_xticks(range(-270, 271, 90)); a.set_xlabel(r'$\phi_e$ (°)'); a.set_ylim(-.6, .78); a.legend(frameon=False, loc='upper center', ncol=2); fmt(a); out(fig, 'p3-17-egri')
    for V, A, f in ((10e-3, .5, 100e6),): dt = V/A/2/np.pi/f; print('kayma ps', dt*1e12, 'derece', 360*dt*f)
    for x in (.2, .5, .8): p = np.degrees(np.arcsin(x)); p2 = np.degrees(np.arcsin(x/.9)); print(x, p, p2, p2 - p, 'ps@50MHz', (p2 - p)/360/50e6*1e12)
