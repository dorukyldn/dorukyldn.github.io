"""A6-44 şekli: küçük daire toprakta normal kip heliks; toprak yarıçapı ve tel kalınlığına göre yansıma (moment yöntemi)."""
from ortak import *
from heliks import *
C = .0333*np.pi; S = C*np.tan(np.radians(14.6)); x = np.arange(.6, 1.13, .01)


def tara(Rg, a, x=x):
    T_, g = kucuk(7, C, S, Rg, a); Z = np.array([1/T_.coz(q*C0, g)[g] for q in x]); return Z, 20*np.log10(abs((Z - 50)/(Z + 50)))


if __name__ == '__main__':
    fig, ax = plt.subplots(1, 2, figsize=(10.4, 3.7), sharey=True)
    for A, L in ((ax[0], [(1/30, .006, COB, 'λ/30'), (1/20, .006, BK, 'λ/20'), (1/10, .006, ACC, 'λ/10')]), (ax[1], [(1/30, .008, COB, 'λ/125'), (1/30, .006, BK, 'λ/167'), (1/30, .003, ACC, 'λ/333')])):
        for Rg, a, c, ad in L:
            Z, G = tara(Rg, a); i = G.argmin(); X = np.linspace(x[max(i - 10, 0)], x[min(i + 10, len(x) - 1)], 400); g = np.interp(X, x, G); m = X[g < -10]; print(ad, 'a', a, 'min', G[i].round(1), 'f', x[i].round(2), 'Z', Z[i].round(0), 'bant %', round((m.max() - m.min())/x[i]*100, 1) if len(m) else 0, 'tel', round(7*np.hypot(C, S)*x[i], 3), 'yük', round(7*S*x[i], 3)); A.plot(x, G, color=c, lw=2.2, label=ad)
        A.axhline(-10, color=GR, lw=1, ls='--'); A.set_ylim(-25, 0); A.set_xlabel(T('bağıl frekans', 'relative frequency')); A.legend(frameon=False, fontsize=10, title=T('toprak yarıçapı', 'ground radius') if A is ax[0] else T('tel yarıçapı', 'wire radius'), title_fontsize=10, loc='lower left')
    ax[0].set_ylabel('|Γ| (dB)'); fmt(*ax); fig.subplots_adjust(wspace=.12); out(fig, 'a6-44-toprak')
