"""Q3-39 şekilleri: mekanik duyarlığın üç bölgesi ve merdiven basamaklarında ısıl dengeye gidiş."""
from q3_38 import *
if __name__ == '__main__':
    fig, ax = plt.subplots(1, 2, figsize=(10.4, 4.1)); a, b = ax; w = np.logspace(-1, 1, 4001); g = .02; X = lambda w: 1/np.abs(1 - w*w - 1j*g*w); a.loglog(w, X(w), color=COB, lw=2.6, label=T('tam', 'exact')); a.loglog(w, 1 + 0*w, color=GR, ls='--', lw=1.6, label=T('yay', 'spring')); a.loglog(w, 1/w**2, color=ACC, ls='--', lw=1.6, label=T('kütle', 'mass')); a.set_ylim(.008, 100); a.set_xlabel(T('frekans / titreşim frekansı', 'frequency / vibration frequency')); a.set_ylabel(T('yer değiştirme / kuvvet (göreli)', 'displacement / force (relative)')); a.legend(frameon=False); a.margins(x=0); [a.spines[s].set_visible(False) for s in ('top', 'right')]
    N, nb = 120, 2.; n = np.arange(N); up, dn = (n + 1)*nb, n*(nb + 1); up[-1] = 0; M = np.diag(-(up + dn)) + np.diag(up[:-1], -1) + np.diag(dn[1:], 1); t = np.linspace(0, 5, 501); d = t[1]; E, V = np.linalg.eig(M); Pt = (V@np.diag(np.exp(E*d))@np.linalg.inv(V)).real
    for n0, c in ((10, ACC), (0, COB)):
        P = np.eye(N)[n0]; y = []
        for _ in t: y.append(n@P); P = Pt@P
        b.plot(t, y, color=c, lw=4, alpha=.5, label=T('basamaklar, ', 'ladder, ') + r'$n_0=$' + str(n0)); f = nb + (n0 - nb)*np.exp(-t); b.plot(t, f, color=BK, lw=1.2, ls='--', label=T('formül', 'formula') if n0 == 0 else None); print(n0, np.abs(np.array(y) - f).max(), 'oran', P[1]/P[0], nb/(nb + 1), 'toplam', P.sum())
    b.set_xlabel(T(r'süre $\times\gamma$', r'time $\times\gamma$')); b.set_ylabel(T('ortalama fonon', 'mean phonon number')); b.legend(frameon=False); b.margins(x=0); b.set_ylim(0, 10.5); fmt(b); out(fig, 'q3-39-basamak')
    print('statik fm', 1e-12/k_*1e15, 'rezonans nm', 1e-12/k_*1e5*1e9, '10 MHz', 1e-12/k_/99*1e15)
    for r in (.0385, .5, .977): print('oran', r, 'n', r/(1 - r), 'T mK 10MHz', h*1e7/kB/np.log(1/r)*1e3, 'T mK 6GHz', h*6e9/kB/np.log(1/r)*1e3)
