"""A5-32 şekilleri: saplama boyuna göre frekans (alan modeli, formül, ders değerleri); varaktör sığasına göre ayar."""
from ortak import *
from oyuk import *
from a5_29 import harita
import yama as Ym
ER, H = 2.55, .00159


def saplama(l, w=.004, L0=.03, W0=.04, d=.0016, n=3):
    """Işıyan kenarın ortasına eklenmiş l × w saplama; uzantılar saçaklanma dahil. → (X, Y, M, V'ler, f'ler)."""
    dl = Ym.dLb(ER, W0, H); L, W = L0 + 2*dl, W0 + 2*dl; ek = l; X, Y = izgara(L + ek + d, W, d); x0 = X.min() - d/2; M = X < x0 + L
    if l: M |= (X < x0 + L + ek) & (abs(Y) < (w + 2*dl*.5)/2)
    k, V = coz(M, np.zeros(M.shape, bool), d, n); return X, Y, M, V, k*C0/2/np.pi/np.sqrt(Ym.ee(ER, W0, H))


if __name__ == '__main__':
    ls = np.arange(13)*.0016; F = []; dl = Ym.dLb(ER, .04, H); f0_ = C0/2/(.03 + 2*dl)/np.sqrt(Ym.ee(ER, .04, H))
    for l in ls:
        X, Y, M, V, f = saplama(l); s = []
        for v, q in zip(V, f):  # y'ye göre bakışımlı kipler
            v0 = np.nan_to_num(v); s += [q] if abs(v0 + v0[::-1]).max() > 1. else []
        F.append((s + [np.nan]*2)[:2])
    F = np.array(F); c = 2.975/(F[0, 0]/1e9); print('f0', f0_/1e9, F[0]/1e9, 'ölçek', c); [print(round(l*1e3, 1), np.round(a/1e9*c, 3)) for l, a in zip(ls, F)]
    fo = lambda l, w: 2.975*(.03 + 2*dl)/(.03 + 2*dl + (l + dl)*(w + 2*dl)/(.04 + 2*dl)*(l > 0)); print('formül .5/.4', fo(.005, .004), '1/.4', fo(.01, .004), '1/.2', fo(.01, .002))
    fig, ax = plt.subplots(1, 2, figsize=(10.4, 3.7)); a = ax[0]; a.plot(ls*100, F[:, 0]/1e9*c, color=COB, lw=2.4, label=T('alan modeli', 'field model')); m = F[:, 1]/1e9*c < 3.9; a.plot(ls[m]*100, F[m, 1]/1e9*c, color=COB, lw=2.4); a.plot(ls[ls <= .0129]*100, [fo(l, .004) if l else 2.975 for l in ls[ls <= .0129]], color=BK, lw=1.6, ls='--', label=T('alan kuralı', 'area rule')); a.plot([0, .5, 1], [2.975, 2.898, 2.74], 'o', color=ACC, ms=7, label=T('ders', 'lecture')); a.set_xlabel(T('saplama boyu (cm)', 'stub length (cm)')); a.set_ylabel('f (GHz)'); a.set_ylim(2.2, 3.9); a.legend(frameon=False, fontsize=10, loc='lower left')
    b = ax[1]; Cp = lambda L, W: E0*ER*L*W/2/H*1e12; cp = Cp(.05, .04); C = np.linspace(0, 8, 100); print('Cp', cp, 'gereken toplam C oranı', (1.81/1.4)**2)
    for q, k, n in ((.03, GR, '3 GHz'), (.05, COB, '1.8 GHz')): r = Cp(q, q); b.plot(C, 100/np.sqrt(1 + C/r), color=k, lw=2.3, label=(n.replace('.', ',') if LANG == 'tr' else n) + T(' yama', ' patch')); print(n, 'Cp', r, 'C=0.5..5 aralık', 1/np.sqrt(1 + .5/r), 1/np.sqrt(1 + 5/r), 'merkez %', 200*(1/np.sqrt(1 + .5/r) - 1/np.sqrt(1 + 5/r))/(1/np.sqrt(1 + .5/r) + 1/np.sqrt(1 + 5/r)))
    b.set_xlabel(T('kenardaki toplam sığa (pF)', 'total capacitance at the edge (pF)')); b.set_ylabel(T('f / f₀ (%)', 'f / f₀ (%)')); b.legend(frameon=False, fontsize=10); fmt(*ax); fig.subplots_adjust(wspace=.25); out(fig, 'a5-32-ayar')
