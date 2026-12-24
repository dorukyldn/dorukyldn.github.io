"""Q2-25 şekilleri: giydirilmiş durum açısı ve foton sayısıyla ayrışan kübit tayfı."""
from q2_24 import *


def qr(w, g, a, N, K):
    """K düzeyli kübit ile N fotonluk rezonatör; dönen dalga yaklaşımı yok sayılmadan değil, RWA ile. w = (kübit, rezonatör) GHz."""
    b, c = yok(K), yok(N); nb = b.T@b; I = np.eye
    H = np.kron(w[0]*nb + a/2*nb@(nb - I(K)), I(N)) + np.kron(I(K), w[1]*c.T@c) + g*(np.kron(b.T, c) + np.kron(b, c.T))
    e, v = np.linalg.eigh(H); E = {}
    for i in np.argsort(-np.abs(v).max(0)): k = np.abs(v[:, i]).argmax(); E.setdefault((k//N, k % N), e[i])
    return E


if __name__ == '__main__':
    g, D = .1, 1.
    E = qr((7., 6.), g, 0, 14, 2); f = [E[1, n] - E[0, n] for n in range(9)]; print('iki düzeyli kübit f', np.round(f, 4), 'adım MHz', np.round(np.diff(f)*1e3, 2), 'Lamb MHz', (f[0] - 7)*1e3)
    E3 = qr((7., 6.), g, -.278, 14, 5); r = [E3[q, 1] - E3[q, 0] for q in (0, 1)]; print('transmon rezonatör', r, 'χ MHz', (r[1] - r[0])/2*1e3, 'formül', g*g*-.278/(D*(D - .278))*1e3)
    x = np.linspace(-1, 1, 401); th = .5*np.arctan2(2*g, x); fig, ax = plt.subplots(1, 2, figsize=(10.4, 4.1)); a = ax[0]
    a.plot(x, np.sin(th)**2, color=COB, lw=2.6, label=T('foton payı', 'photon share')); a.plot(x, np.cos(th)**2, color=ACC, lw=2.6, label=T('kübit payı', 'qubit share')); a.set_xlabel(T('uyumsuzluk (GHz)', 'detuning (GHz)')); a.set_ylabel(T('üst giydirilmiş durumdaki pay', 'share in the upper dressed state')); a.legend(frameon=False, loc='center right', fontsize=10); a.margins(x=0); a.set_ylim(0, 1.04)
    for d in (0, .2, 1): t = .5*np.arctan2(2*g, d); print('Δ', d, 'açı', np.degrees(t), 'foton payı', np.sin(t)**2)
    b = ax[1]; y = np.linspace(6.99, 7.13, 1500); S = 0
    for n in range(9): p = np.exp(-2)*2.**n/float(np.prod(range(1, n + 1))); s = p/(1 + ((y - f[n])/.0015)**2); S = S + s; n < 5 and b.text(f[n], p + .012, str(n), ha='center', fontsize=11, color=ACC)
    b.plot(y, S, color=COB, lw=2); b.set_xlabel(T('kübit frekansı (GHz)', 'qubit frequency (GHz)')); b.set_ylabel(T('soğurma (göreli)', 'absorption (relative)')); b.margins(x=0); b.set_ylim(0, .33); fmt(*ax); out(fig, 'q2-25-giydirilmis')
