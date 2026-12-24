"""Q2-20 şekilleri: Jaynes–Cummings düzeyleri, döner dalga yaklaşımının sınırı. Yardımcı: jc(), rabi()."""
from q2_19 import *


def jc(w, wa, g, N=12, tam=False):
    A = yok(N); I = np.eye(N); sp = np.array([[0, 1], [0, 0]]); X = np.kron(sp, A); H = np.kron(np.eye(2), w*A.T @ A) + np.kron(np.diag([wa, 0]), I) + g*(X + X.T)
    if tam: Y = np.kron(sp, A.T); H = H + g*(Y + Y.T)
    return H


if __name__ == '__main__':
    fig, a = plt.subplots(figsize=(8.8, 4.6)); a.axis('off'); a.set_xlim(-.3, 9.6); a.set_ylim(-.6, 3.6); g = .17
    for n in range(4):
        a.plot([.5, 2], [n, n], color=COB, lw=3); a.text(1.25, n - .3, rf'$|g,{n}\rangle$', ha='center', fontsize=13)
        if n:
            a.plot([7, 8.5], [n, n], color=ACC, lw=3); a.text(7.75, n - .3, rf'$|e,{n-1}\rangle$', ha='center', fontsize=13)
            for s in (-1, 1): y = n + s*g*np.sqrt(n); a.plot([3.7, 5.3], [y, y], color=BK, lw=3); a.plot([2, 3.7], [n, y], color=GR, lw=1, ls='--'); a.plot([5.3, 7], [y, n], color=GR, lw=1, ls='--')
            a.text(5.45, n + .02, (r'$2g$', r'$2\sqrt{2}\,g$', r'$2\sqrt{3}\,g$')[n - 1], fontsize=12, va='center')
    a.text(1.25, 3.4, T('kübit tabanda', 'qubit in ground'), ha='center', fontsize=12); a.text(7.75, 3.4, T('kübit uyarılmış', 'qubit excited'), ha='center', fontsize=12); a.text(4.5, 3.4 + .12, T('bağlaşık', 'coupled'), ha='center', fontsize=12); out(fig, 'q2-20-merdiven')
    fig, ax = plt.subplots(1, 2, figsize=(10.2, 4)); D = np.linspace(-1, 1, 201); E = np.array([np.linalg.eigvalsh(jc(6, 6 + d, .1))[:3] for d in D]); b = ax[0]; b.plot(D, 0*D + 6, color=GR, lw=1.2, ls='--'); b.plot(D, 6 + D, color=GR, lw=1.2, ls='--'); b.plot(D, E[:, 1] - E[:, 0], color=COB, lw=2.6); b.plot(D, E[:, 2] - E[:, 0], color=ACC, lw=2.6); b.set_xlim(-.6, .6); b.set_ylim(5.4, 6.6); b.set_xlabel(T('uyumsuzluk (GHz)', 'detuning (GHz)')); b.set_ylabel(T('geçiş frekansı (GHz)', 'transition frequency (GHz)'))
    G = np.linspace(0, .6, 61); J = np.array([np.linalg.eigvalsh(jc(1, 1, q, 40))[:4] for q in G]); R = np.array([np.linalg.eigvalsh(jc(1, 1, q, 40, True))[:4] for q in G]); c = ax[1]
    for i in range(3): c.plot(G, J[:, i], color=GR, lw=1.6, ls='--', label=T('yaklaşık', 'approximate') if i == 0 else None); c.plot(G, R[:, i], color=COB, lw=2.4, label=T('bütün terimler', 'all terms') if i == 0 else None)
    c.set_xlabel(r'$g/\omega$'); c.set_ylabel(r'$E/\hbar\omega$'); c.legend(frameon=False, loc='lower left', bbox_to_anchor=(0, .19)); c.margins(x=0); fmt(*ax); out(fig, 'q2-20-sinir')
    for g_ in (.1, .3, .6, 3.): e, r = np.linalg.eigvalsh(jc(6, 6, g_, 40)), np.linalg.eigh(jc(6, 6, g_, 40, True)); v = r[1][:, 0]; print('g', g_, 'JC f', (e[1:3] - e[0]), 'tam f', r[0][1:3] - r[0][0], 'taban kayması MHz', r[0][0]*1e3, 'tabanda foton', v @ np.kron(np.eye(2), np.diag(range(40))) @ v)
    print('n=1,2 yarılma', [2*.1*np.sqrt(n)*1e3 for n in (1, 2, 3)]); vv = np.sqrt(hbar*2*np.pi*6e9/ch/.01); print('eV/h MHz', qe*vv/h/1e6, 'beta .3', .3*qe*vv/h/1e6)
    for d in (.0, .2, 1.): print('D', d, [d/2 + s*np.hypot(.1, d/2) for s in (1, -1)], 'karışım', .5*(1 - d/2/np.hypot(.1, d/2)))
