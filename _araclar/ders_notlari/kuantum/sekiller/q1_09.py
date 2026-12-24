"""Q1-09 şekilleri: evre gürültüsüyle karışma, dolanıklıkta parçanın saflığı. Yardımcı: iz_kalan(), saflik()."""
from q1_08 import *


def iz_kalan(r, tut=0):
    """2x2 bileşik yoğunluk matrisinde (4x4) bir parçanın izini alır; kalan parça tut."""
    R = np.asarray(r).reshape(2, 2, 2, 2); return np.einsum('ikjk->ij', R) if tut == 0 else np.einsum('kikj->ij', R)


def saflik(r): return np.trace(r @ r).real


if __name__ == '__main__':
    h = 6.62607e-34; ph = np.linspace(0, 4*np.pi, 400); fig, ax = plt.subplots(1, 2, figsize=(10, 3.9)); a = ax[0]
    for s, c, n in ((0, COB, T('saf üst üste gelme', 'pure superposition')), (1, ACC, T('kısmen karışmış', 'partly mixed')), (9, GR, T('yarı yarıya karışım', 'even mixture'))): a.plot(ph/np.pi, .5 + .5*np.exp(-s*s/2)*np.cos(ph), color=c, lw=2.4, label=n)
    a.set_ylim(0, 1.42); a.legend(frameon=False, loc='upper center', fontsize=10); a.set_xlabel(T('ikinci darbenin fazı / π', 'phase of the second pulse / π')); a.set_ylabel(T('0 çıkma olasılığı', 'probability of 0')); a.margins(x=0); a.set_yticks([0, .25, .5, .75, 1])
    th = np.linspace(0, 90, 181); P, S = [], []
    for x in np.deg2rad(th): p = np.array([np.cos(x), 0, 0, np.sin(x)]); r = iz_kalan(np.outer(p, p)); w = np.linalg.eigvalsh(r); w = w[w > 1e-14]; P.append(saflik(r)); S.append(-(w*np.log2(w)).sum())
    b = ax[1]; b.plot(th, P, color=COB, lw=2.5, label=T('saflık', 'purity')); b.plot(th, S, color=ACC, lw=2.5, label=T('entropi (bit)', 'entropy (bits)')); b.set_ylim(0, 1.25); b.legend(frameon=False, ncol=2, loc='upper center'); b.set_xlabel(T('dolanıklık açısı (derece)', 'entanglement angle (degrees)')); b.margins(x=0); b.set_xticks(range(0, 91, 15)); fmt(*ax); b.set_xticks(range(0, 91, 15)); out(fig, 'q1-09-karisma'); print('45 derece', P[90], S[90])
    for T_ in (.02, .05, .1): x = h*5e9/kB/T_; pe_ = 1/(1 + np.exp(x)); r = np.diag([1 - pe_, pe_]); print('T', T_, 'pe', pe_, 'saflık', saflik(r), 'Bloch', 1 - 2*pe_)
    print('pe=%2 etkin sıcaklık mK', h*5e9/kB/np.log(.98/.02)*1e3)
    rs = np.random.default_rng(1); f = rs.normal(0, .5, 100000); print('0,5 rad gürültü', abs(np.exp(1j*f).mean()), np.exp(-.125), 'saflık', (1 + np.exp(-.25))/2)
    A = np.array([[1, 2 - 1j], [2 + 1j, -3]]); g = rs.normal(size=(2, 2)) + 1j*rs.normal(size=(2, 2)); g /= np.linalg.norm(g, axis=1)[:, None]; r = .3*np.outer(g[0], g[0].conj()) + .7*np.outer(g[1], g[1].conj()); print('Tr(rho A)', np.trace(r @ A).real, sum(q*(v.conj() @ A @ v).real for q, v in zip((.3, .7), g)))
