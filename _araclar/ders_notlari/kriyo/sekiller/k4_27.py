"""K4-27 şekilleri: eksik iyonlaşmayla alan bağıntısı, toplam ve hareketli yük."""
from k4_26 import *


def yuk(ps, NA, T, tam=False, Ed=.045, g=4):
    """Yüzey potansiyeline göre (Q_toplam, Q_sabit, Q_hareketli), C/m²; tam=True tam iyonlaşma."""
    U = k*T/q; l = 0. if tam else lnfr(NA, T); f0 = np.exp(l); d = Ed - U*(np.log(nler(T)[1]/NA) - l)
    pt = pF(NA, T) + (pF(NA, T) if tam else pFs(NA, T)); a = np.log(g) + d/U
    F = ps if tam else U*(np.logaddexp(ps/U, a) - np.logaddexp(0, a)); P = f0*U*(1 - np.exp(-ps/U)); M = U*np.exp(np.clip((ps - pt)/U, -600, 60)); c = 2*q*eS*NA*1e6
    Qt = np.sqrt(np.maximum(c*(F - P + M), 1e-40)); Qf = np.sqrt(np.maximum(c*(F - P), 1e-40)); return Qt, Qf, c*M/(Qt + Qf)


if __name__ == '__main__':
    C = ((300, ACC), (77, MOR), (4.2, COB)); N = 1e18; fig, ax = plt.subplots(1, 2, figsize=(9.8, 4.2)); a = ax[0]
    for x, c in C:
        p = np.concatenate((np.linspace(1e-4, .06, 500), np.linspace(.06, 1.3, 900)))
        for tam in (True, False): Q = yuk(p, N, x, tam)[0]; m = Q < .1; a.semilogy(p[m], Q[m]*1e2, color=c, lw=1.3 if tam else 2.3, ls=':' if tam else '-', label=None if tam else dec(x) + ' K')
    a.set_ylim(1e-3, 10); a.set_xlim(0, 1.3); a.set_xlabel(T('yüzey potansiyeli $\\psi_S$ (V)', 'surface potential $\\psi_S$ (V)')); a.set_ylabel(T('toplam yük (µC/cm²)', 'total charge (µC/cm²)').replace('µC', '10⁻⁶ C')); a.legend(frameon=False, loc='lower right'); fmt(a); a = ax[1]
    for x, c in C:
        p = np.linspace(.7, 1.3, 3000); Q = yuk(p, N, x)[2]; m = Q < .05; a.semilogy(p[m], Q[m]*1e2, color=c, lw=2.3, label=dec(x) + ' K'); print(x, 'psi(1e-3 uC)', np.interp(-3, np.log10(Q*1e2), p), 'psi(1uC)', np.interp(0, np.log10(Q*1e2), p), 'Qf esik', yuk(np.array([pF(N, x) + pFs(N, x)]), N, x)[1]*1e2, 'tam/eksik Qf .5V', yuk(np.array([.5]), N, x, True)[1], yuk(np.array([.5]), N, x)[1])
    a.set_ylim(1e-5, 5); a.set_xlabel(T('yüzey potansiyeli $\\psi_S$ (V)', 'surface potential $\\psi_S$ (V)')); a.set_ylabel(T('hareketli yük (10⁻⁶ C/cm²)', 'mobile charge (10⁻⁶ C/cm²)')); fmt(a); out(fig, 'k4-27-yuk')
    fig, a = canvas(8.8, 3.7, 100, 42); a.add_patch(plt.Rectangle((6, 33), 88, 6, fc=GR, alpha=.45, lw=0)); a.add_patch(plt.Rectangle((6, 28), 88, 5, fc=MOR, alpha=.18, lw=0)); a.add_patch(plt.Rectangle((6, 2), 88, 26, fc=COB, alpha=.07, lw=0)); txt(a, 50, 36, T('kapı (+)', 'gate (+)')); txt(a, 50, 30.5, T('oksit', 'oxide'))
    for x in (14, 40, 66, 88): a.plot([x], [28], marker='x', color=ACC, ms=9, mew=2)
    for x in np.arange(10, 93, 5.5): txt(a, x, 25, '−', COB, 15)
    for x in np.arange(12, 92, 11):
        for y in (19, 13): a.add_patch(plt.Circle((x, y), 1.8, fc='none', ec=BK, lw=1.2)); txt(a, x, y, '−', BK, 11)
    a.plot([6, 94], [8, 8], color=GR, lw=1.2, ls='--'); txt(a, 50, 5, T('gövde: alan sıfır', 'body: field is zero'), GR); out(fig, 'k4-27-uc-yuk')
