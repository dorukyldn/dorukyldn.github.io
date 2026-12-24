"""Q3-43 şekilleri: kaçınılmış kesişme ve optik bilginin mekanik kipe aktarılması."""
from q3_42 import *


def kip(D, g, O=1.): s = np.sqrt((D*D - O*O)**2 + 16*g*g*O*D); return np.sqrt((D*D + O*O + s)/2), np.sqrt((D*D + O*O - s)/2 + 0j).real


if __name__ == '__main__':
    fig, ax = plt.subplots(1, 2, figsize=(10.4, 4.1)); a, b = ax; D = np.linspace(.4, 1.6, 400); p, q = kip(D, .1); a.plot(D, p, color=COB, lw=2.7); a.plot(D, q, color=ACC, lw=2.7); a.plot(D, D, color=GR, ls='--', lw=1.2); a.axhline(1, color=GR, ls='--', lw=1.2); a.text(.47, 1.03, T('mekanik', 'mechanical'), fontsize=10.5); a.text(1.36, 1.27, T('optik', 'optical'), fontsize=10.5); a.set_xlabel(T('kırmızı ayar / titreşim frekansı', 'red detuning / vibration frequency')); a.set_ylabel(T('kip frekansı', 'mode frequency')); a.margins(x=0); P, Q = kip(1., .1); a.annotate('', (1, P), (1, Q), arrowprops=dict(arrowstyle='<->', color=BK, lw=1.3)); a.text(1.03, .985, r'$2g$', va='top')
    H = lambda D, g: np.array([[0, D, 0, 0], [-D, 0, 2*g, 0], [0, 0, 0, 1], [2*g, 0, -1, 0]]); print('ayrık', P, Q, P - Q, 'özdeğer', np.sort(np.abs(np.linalg.eigvals(H(1., .1)).imag))[::2], 'kararsızlık g', .5, kip(1., .5))
    t = np.linspace(0, 6, 601)
    for K_, c in ((0, GR), (.2, COB), (2., ACC), (6., BK)):
        M = np.array([[-K_/2, 1j], [1j, 0]]); E, V = np.linalg.eig(M); y = np.array([abs((V@(np.exp(E*s)*np.linalg.solve(V, [1, 0])))[1])**2 for s in t]); b.plot(t, y, color=c, lw=2.3, label=r'$\kappa/g=$' + dec(K_)); print(K_, 'en çok aktarma', y.max(), 'an', t[y.argmax()], 'özdeğer', E)
    b.set_xlabel(T(r'süre $\times g$', r'time $\times g$')); b.set_ylabel(T('mekanik kipteki enerji', 'energy in mechanical mode')); b.set_ylim(0, 1.45); b.set_yticks([0, .25, .5, .75, 1]); b.margins(x=0); b.legend(frameon=False, ncol=2, fontsize=10, loc='upper center'); fmt(*ax); out(fig, 'q3-43-kipler')
    for n in (1e5, 1e6, 1e7): g = 246*np.sqrt(n); print('%.0e' % n, 'g kHz', g/1e3, '4g/κ', 4*g/5e5, 'takas µs', 1/(4*g)*1e6)
    print('eşik foton', (5e5/4/246)**2)
