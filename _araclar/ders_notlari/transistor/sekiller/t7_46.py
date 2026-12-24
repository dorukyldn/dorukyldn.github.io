"""T7-46 şekilleri: kazanç–baz katkısı (BJT/HBT); kolektör katkısının üç sonucu."""
from t7_45 import *


def beta(NB, NE, dE, WB=50, WE=100, D=8.):
    """dE: emetör bandının baza göre fazlası (eV); D = DnB/DpE."""
    return D*NE*WE/NB/WB*np.exp(dE/VT)


if __name__ == '__main__':
    N = np.logspace(17, 20, 100); fig, a = plt.subplots(figsize=(7.8, 3.9)); print('exp', [(q, np.exp(q/VT)) for q in (.1, .2, .3, .37)])
    s = [(1e20, -.08, COB, T('Si BJT, emetör 10²⁰', 'Si BJT, emitter 10²⁰')), (5e17, .17, MOR, T('ani GaAs HBT, ΔEv 0,17 eV', 'abrupt GaAs HBT, ΔEv 0.17 eV')), (5e17, .37, ACC, T('eğimli GaAs HBT, ΔEg 0,37 eV', 'graded GaAs HBT, ΔEg 0.37 eV'))]
    for NE, d, c, t in s: b = beta(N, NE, d); a.loglog(N, b, color=c, lw=2.3, label=t); print(t, [(f'{q:.0e}', round(float(beta(q, NE, d)), 2)) for q in (1e18, 1e19, 4e19)])
    a.axhline(50, color=GR, ls='--'); a.set_ylim(.1, 1e10); a.set_yticks([1, 1e2, 1e4, 1e6, 1e8]); a.legend(frameon=False, fontsize=9, loc='upper right'); a.set_xlabel(T('baz katkısı (cm⁻³)', 'base doping (cm⁻³)')); a.set_ylabel(T('birleşmesiz kazanç', 'gain without recombination')); out(fig, 't7-46-beta')
    NC = np.logspace(16, 18, 100); f = lambda n: ES*4e5**2/2/Q/n; J = Q*1e7*NC/1e5; C = np.sqrt(Q*ES*NC/2/2.7)*1e15/1e8; fig, a = plt.subplots(figsize=(7.8, 3.9))
    a.loglog(NC, f(NC), color=COB, lw=2.3, label=T('delinme BVcbo (V)', 'breakdown BVcbo (V)')); a.loglog(NC, J, color=ACC, lw=2.3, label=T('Kirk akımı (mA/µm²)', 'Kirk current (mA/µm²)')); a.loglog(NC, C, color=MOR, lw=2.3, label=T('sığa (fF/µm²)', 'capacitance (fF/µm²)'))
    for n in (2e16, 1e17, 5e17): print(n, f(n), f(n)*100**-.25, Q*1e7*n/1e5, np.sqrt(Q*ES*n/2/2.7)*1e7)
    a.set_yticks([.1, 1, 10]); a.set_yticklabels([dec(q) for q in (.1, 1, 10)]); a.set_ylim(.1, 90); a.legend(frameon=False, loc='upper right', fontsize=9); a.set_xlabel(T('kolektör katkısı (cm⁻³)', 'collector doping (cm⁻³)')); a.set_ylabel(T('değer', 'value')); out(fig, 't7-46-kolektor')
    print('Rs 100nm 4e19 mu 60', 1/(Q*60*4e19*1e-5), 'Si 1e18', 1/(Q*150*1e18*1e-5))
