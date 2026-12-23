"""Q1-01 şekilleri: tekrarlı ölçüm, üst üste gelmenin zamanla değişimi, taban değiştirme, LC devresinde belirsizlik."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "pll/sekiller"))
import ortak
from ortak import *
ortak.IMG = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/kuantum/img"
hbar, kB, qe = 1.054572e-34, 1.380649e-23, 1.602177e-19
F0, Z0 = 6e9, 50.0; W0 = 2*np.pi*F0; L, C = Z0/W0, 1/(W0*Z0)   # ortak LC örneği (rezonatör serisiyle aynı)

if __name__ == '__main__':
    # 1) tekrarlı ölçüm
    rs = np.random.default_rng(8); p = .36; fig, ax = plt.subplots(1, 3, figsize=(10, 3.4), sharey=True)
    for a, n in zip(ax, (10, 100, 10000)):
        k = rs.binomial(n, p)/n; a.bar([0, 1], [k, 1 - k], width=.55, color=[COB, ACC]); a.plot([-.38, .38], [p, p], color=BK, lw=1.8, ls='--'); a.plot([.62, 1.38], [1 - p]*2, color=BK, lw=1.8, ls='--'); a.set_xticks([0, 1]); a.set_xticklabels([r'$|0\rangle$', r'$|1\rangle$'], fontsize=13); a.set_title(T(f'{n} ölçüm', f'{n} measurements'), fontsize=11.5); a.set_ylim(0, 1); print(n, k, 'hata', np.sqrt(p*(1 - p)/n))
    ax[0].set_ylabel(T('görülme oranı', 'observed fraction')); fmt(ax[0]); [a.spines[['top', 'right']].set_visible(False) for a in ax]; ax[0].set_xticks([0, 1]); [a.set_xticklabels([r'$|0\rangle$', r'$|1\rangle$'], fontsize=13) for a in ax]; out(fig, 'q1-01-olcum')

    # 2) zamanla değişim
    fig, a = plt.subplots(figsize=(8.6, 3.7)); t = np.linspace(0, .6, 600); f = 5e9
    a.plot(t, .5 + 0*t, color=GR, lw=2.2, label=T(r'$|0\rangle$ çıkma olasılığı', r'probability of $|0\rangle$')); a.plot(t, np.cos(np.pi*f*t*1e-9)**2, color=COB, lw=2.4, label=T(r'$|+\rangle$ çıkma olasılığı', r'probability of $|+\rangle$'))
    a.set_ylim(0, 1.25); a.margins(x=0); a.set_xlabel(T('zaman (ns)', 'time (ns)')); a.set_ylabel(T('olasılık', 'probability')); a.legend(frameon=False, ncol=2, loc='upper center'); fmt(a); out(fig, 'q1-01-zaman')

    # 3) taban değiştirme
    fig, ax = plt.subplots(1, 2, figsize=(9, 4.1)); th = np.deg2rad(30); v = np.array([.6, .8]); E0 = np.eye(2); E1 = np.array([[np.cos(th), np.sin(th)], [-np.sin(th), np.cos(th)]])
    for a, E, c, n in zip(ax, (E0, E1), (GR, ACC), ((r'$|\varphi_1\rangle$', r'$|\varphi_2\rangle$'), (r"$|\varphi_1'\rangle$", r"$|\varphi_2'\rangle$"))):
        a.set_aspect('equal'); a.axis('off'); a.set_xlim(-.75, 1.25); a.set_ylim(-.22, 1.25)
        for e, m in zip(E, n): arr(a, (0, 0), tuple(e*1.05), c=c, lw=1.8); k = e @ v; a.plot([k*e[0], v[0]], [k*e[1], v[1]], color=c, lw=1, ls='--'); a.plot([0, k*e[0]], [0, k*e[1]], color=c, lw=5, alpha=.35); txt(a, *(e*1.17), m, c, 13)
        arr(a, (0, 0), tuple(v), c=COB, lw=2.6); txt(a, v[0] + .1, v[1] + .07, r'$|\psi\rangle$', COB, 14); q = E @ v; txt(a, .25, -.17, f'{dec(round(q[0]**2, 2))} + {dec(round(q[1]**2, 2))} = 1', BK, 12); print(q, q**2)
    out(fig, 'q1-01-taban')

    # 4) LC devresinin taban durumunda belirsizlik
    Vz, Iz = np.sqrt(hbar*W0/2/C), np.sqrt(hbar*W0/2/L); print('V uV', Vz*1e6, 'I nA', Iz*1e9, 'Q/e', C*Vz/qe, 'Phi/Phi0', L*Iz/2.067834e-15, 'çarpım/(hbar/2)', C*Vz*L*Iz/(hbar/2), 'hf/k', hbar*W0/kB)
    fig, ax = plt.subplots(1, 2, figsize=(9.6, 3.6)); g = lambda x, s: np.exp(-x*x/2/s/s)
    for a, s, c, l in ((ax[0], Vz*1e6, COB, T('kondansatör gerilimi (µV)', 'capacitor voltage (µV)')), (ax[1], Iz*1e9, ACC, T('bobin akımı (nA)', 'inductor current (nA)'))): x = np.linspace(-4*s, 4*s, 400); a.plot(x, g(x, s), color=c, lw=2.4); m = abs(x) < s; a.fill_between(x[m], g(x[m], s), color=c, alpha=.18, lw=0); a.set_ylim(0, 1.15); a.set_yticks([]); a.margins(x=0); a.set_xlabel(l)
    ax[0].set_ylabel(T('olasılık yoğunluğu', 'probability density')); fmt(*ax); out(fig, 'q1-01-belirsizlik')
    H = np.array([[1, 1], [1, -1]])/np.sqrt(2); print(H @ H.T, H @ [.6, .8], (H @ [.6, .8])**2)
