"""K4-29 şekli: sıcaklık ve bükülmeye göre iyonlaşma haritası."""
from k4_28 import *


if __name__ == '__main__':
    N = 1e18; t = np.linspace(5, 300, 240); p = np.linspace(0, .15, 240); Z = np.array([fbuk(p, N, x) for x in t]).T; fig, a = plt.subplots(figsize=(8.4, 4.3)); m = a.contourf(t, p*1e3, 100*Z, levels=np.arange(0, 101, 10), cmap='Blues', alpha=.85); c = a.contour(t, p*1e3, 100*Z, levels=[20, 50, 90, 99], colors=[ACC, MOR, GR, BK], linewidths=1.6); a.clabel(c, fmt=lambda v: f'%{v:.0f}' if LANG == 'tr' else f'{v:.0f}%', fontsize=9); a.set_xlabel(T('sıcaklık (K)', 'temperature (K)')); a.set_ylabel(T('bant bükülmesi $\\psi_S-\\psi_B$ (mV)', 'band bending $\\psi_S-\\psi_B$ (mV)')); fmt(a); out(fig, 'k4-29-harita')
    for M, x, g in ((1e16, 50, 2), (1e16, 50, 4)): print('n tipi iyonlaşma', M, x, g, iyon(M, x, g=g, tip='n'))
    for x in (30, 300, 4.2): print('dphiF 5e15', x, (pF(5e15, x) - pFs(5e15, x))*1e3)
    print('kT/q 30K', k*30/q*1e3, 'dVT toplam 30K', (sum(vt_kriyo(5e15, 30)) - sum(vt_kriyo(5e15, 300)))*1e3)
