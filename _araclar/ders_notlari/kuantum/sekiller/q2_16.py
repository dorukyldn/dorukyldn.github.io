"""Q2-16 şekilleri: enerji aralığı ve kritik alan, yük parabolleri, yükleme enerjisi ve sıcaklık."""
from q1_15 import *
h = 6.62607e-34; F0_ = h/2/qe


def aralik(t): return np.tanh(1.74*np.sqrt(np.maximum(1/np.maximum(t, 1e-9) - 1, 0)))


if __name__ == '__main__':
    fig, ax = plt.subplots(1, 2, figsize=(10, 3.7)); t = np.linspace(1e-3, 1, 400); ax[0].plot(t, aralik(t), color=COB, lw=2.5); ax[0].set_ylabel(r'$\Delta(T)/\Delta(0)$'); ax[1].plot(t, 1 - t*t, color=ACC, lw=2.5); ax[1].fill_between(t, 0, 1 - t*t, color=ACC, alpha=.12, lw=0); ax[1].text(.3, .4, T('süperiletken', 'superconducting'), fontsize=12); ax[1].text(.72, .82, T('normal', 'normal'), fontsize=12); ax[1].set_ylabel(r'$B_c(T)/B_c(0)$')
    for a in ax: a.set_xlabel(r'$T/T_c$'); a.set_xlim(0, 1.02); a.set_ylim(0, 1.08)
    fmt(*ax); out(fig, 'q2-16-aralik')
    fig, a = plt.subplots(figsize=(8.8, 4.1)); g = np.linspace(-2, 2, 801); E = np.array([(n - g)**2 for n in range(-3, 4)])
    for n, y in zip(range(-3, 4), E): a.plot(g, y, color=GR, lw=1.2, ls='--'); a.text(n, -.13, f'N = {n}'.replace('-', '−'), ha='center', fontsize=11) if abs(n) < 2 else None
    a.plot(g, np.sort(E, 0)[0], color=COB, lw=2.8); a.plot([-1.5, -.5, .5, 1.5], [.25]*4, 'o', color=ACC, ms=8); a.set_ylim(-.22, 1.3); a.margins(x=0); a.set_xlabel(T('kapı yükü, $N_g$', 'gate charge, $N_g$')); a.set_ylabel(r'$E/4E_C$'); fmt(a); out(fig, 'q2-16-parabol')
    fig, a = plt.subplots(figsize=(8.8, 3.9)); c = np.logspace(-16, -12, 200); Ec = qe**2/2/c/h/1e9; a.loglog(c*1e15, Ec, color=COB, lw=2.6)
    for T_, n in ((4, '4 K'), (.3, T('0,3 K', '0.3 K')), (.015, '15 mK')): y = kB*T_/h/1e9; a.axhline(y, color=GR, lw=1.3, ls='--'); a.text(780, y*1.2, n, fontsize=11, ha='right'); print(n, 'GHz', y)
    a.set_xlim(.1, 1000); a.set_xlabel(T('toplam sığa (fF)', 'total capacitance (fF)')); a.set_ylabel(T('$E_C/h$ (GHz)', '$E_C/h$ (GHz)')); fmt(a); out(fig, 'q2-16-yukleme')
    for q in (1e-15, 1e-14, 1e-13): print('C', q, 'Ec GHz', qe**2/2/q/h/1e9, 'K', qe**2/2/q/kB)
    for n, Tc in (('Al', 1.2), ('Nb', 9.2)): G = 3.53*kB*Tc; print(n, '2D ueV', G/qe*1e6, 'GHz', G/h/1e9, 'D/kT 20 mK', G/2/kB/.02)
    print('Vg, Cg=10 aF', qe/1e-17*1e3, 'mV'); print('Q=1e6 6 GHz ömür us', 1e6/W0*1e6, 'yol km', 1e6/W0*3e5)
