"""T8-56 şekilleri: MIM kapasitör ve bobin Q'su; bağlantı teli dizisinin endüktansı."""
from t8_55 import *


def dizi(N, l=1e-3, r=12.5e-6, s=150e-6, h=150e-6):
    """N paralel telin endüktansı (H), toprak görüntüsüyle; akım eşit gerilimden çözülür"""
    x = np.arange(N)*s; D = np.abs(x[:, None] - x[None, :]); M = 1e-7*l*np.log(1 + (2*h)**2/np.where(D > 0, D, 1)**2); M[np.diag_indices(N)] = 2e-7*l*np.log(2*h/r); return 1/np.linalg.solve(M, np.ones(N)).sum()


if __name__ == '__main__':
    f = np.logspace(0, 2, 200); R, Lp = .25, 20e-12; w = 2*np.pi*f*1e9; fig, a = plt.subplots(figsize=(7.8, 3.8))
    for c, col in ((.2, MOR), (1, COB), (5, ACC)): cc = c*1e-12; q = (1/w/cc - w*Lp)/R; a.loglog(f, np.where(q > .5, q, np.nan), color=col, lw=2.3, label=f'{dec(c)} pF'); print(c, [(F, (1/(2e9*np.pi*F*cc) - 2e9*np.pi*F*Lp)/R) for F in (2, 5, 10, 28, 60)], 'srf', 1/2/np.pi/np.sqrt(Lp*cc)/1e9)
    q = np.array([bobin(F*1e9, 1.5, silis=False)[0] for F in f]); a.loglog(f, np.where(q > .5, q, np.nan), color=BK, lw=2, ls='--', label=T('0,55 nH bobin', '0.55 nH coil')); a.set_ylim(1, 1000); a.legend(frameon=False); a.set_xlabel(T('frekans (GHz)', 'frequency (GHz)')); a.set_ylabel('Q'); a.set_xticks([1, 10, 100]); a.set_xticklabels(['1', '10', '100']); a.set_yticks([1, 10, 100, 1000]); a.set_yticklabels(['1', '10', '100', '1000']); a.spines[['top', 'right']].set_visible(False); out(fig, 't8-56-q')
    N = np.arange(1, 13); L = np.array([dizi(n) for n in N])*1e9; fig, a = plt.subplots(figsize=(7.8, 3.7)); a.plot(N, L, 'o-', color=COB, lw=2.2, label=T('karşılıklı endüktansla', 'with mutual inductance')); a.plot(N, L[0]/N, 's--', color=ACC, lw=1.8, label=T('yok sayılırsa', 'ignoring it')); a.set_ylim(0); a.legend(frameon=False); a.set_xlabel(T('tel sayısı', 'number of wires')); a.set_ylabel(T('endüktans (nH/mm)', 'inductance (nH/mm)')); fmt(a); out(fig, 't8-56-tel')
    print([(n, round(q, 3), round(L[0]/n, 3)) for n, q in zip(N, L)], '1 tel 1mm X', [(F, 2*np.pi*F*L[0]) for F in (2, 5, 10, 28)], 'flip 30pH 28', 2*np.pi*28*.03)
    print('MIM fF/um2', 7.5*8.854e-12/.2e-6*1e15/1e12, 'SiO2', 3.9*8.854e-12/.2e-6*1e3, '1pF kenar', np.sqrt(1e-12/(7.5*8.854e-12/.2e-6))*1e6, 'gerilim 200nm 5MV/cm', 5e8*.2e-6); print('ped 50x50, 5um SiO2 fF', 3.9*8.854e-12*2.5e-9/5e-6*1e15, 'Xc 28', 1/(2*np.pi*28e9*17.3e-15))
