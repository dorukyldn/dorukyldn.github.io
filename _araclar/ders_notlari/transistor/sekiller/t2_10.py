"""T2-10 şekilleri: hiperani eklem, hız doyması sınırı, heteroeklem engelli varaktör."""
from t2_09 import *


def vbr(Nd): return 60*(1.424/1.1)**1.5*(Nd/1e16)**-.75       # tek yanlı ani GaAs eklemi (V)


if __name__ == '__main__':
    fig, ax = plt.subplots(1, 2, figsize=(9.6, 3.9)); x = np.linspace(.12, 1, 200); v = np.logspace(-1, 1, 200)
    for m, c, l in ((1, GR, T('doğrusal geçişli', 'linearly graded')), (0, COB, T('ani', 'abrupt')), (-1, MOR, T('hiperani, s = 1', 'hyperabrupt, s = 1')), (-1.5, ACC, T('hiperani, s = 2', 'hyperabrupt, s = 2'))): s = 1/(m + 2); ax[0].semilogy(x, x**m, color=c, lw=2.1); ax[1].loglog(1 + v/.8, (1 + v/.8)**-s, color=c, lw=2.1, label=l); print(m, s, 'C(8V)/C0', 11**-s, 'f orani', 11**(s/2))
    ax[0].set_xlabel(T('derinlik (göreli)', 'depth (relative)')); ax[0].set_ylabel(T('katkı (göreli)', 'doping (relative)')); ax[1].set_xlabel('1 + V/Vbi'); ax[1].set_ylabel('C / C₀'); ax[1].legend(frameon=False, fontsize=10); fmt(*ax); ax[1].xaxis.set_major_formatter(FMT); ax[1].set_xticks([1, 2, 5, 10]); ax[1].xaxis.set_minor_formatter(plt.NullFormatter()); out(fig, 't2-10-hiperani')
    fig, a = plt.subplots(figsize=(7.8, 3.9)); f = np.logspace(1, 3, 200); A = 10e-8; Vp = 4; Cm = np.mean(cj(-4 + 4*np.cos(np.linspace(0, 2*np.pi, 500))))
    a.loglog(f, 2*np.pi*f*1e9*Cm*Vp*1e3, color=COB, lw=2.3, label=T('gereken yer değiştirme akımı', 'displacement current needed'))
    for N, c in ((1e17, ACC), (3e17, MOR)): I = 1.602e-19*N*1e7*A*1e3; a.axhline(I, color=c, lw=1.6, ls='--'); a.text(11, I*1.12, T('taşınabilen en çok, ', 'most that can be carried, ') + ('10¹⁷' if N == 1e17 else '3·10¹⁷') + ' cm⁻³', color=c, fontsize=10.5); print(N, 'Imax mA', I, 'f sınır GHz', I*1e-3/(2*np.pi*Cm*Vp)/1e9, 'Vbr', vbr(N))
    a.set_xlabel(T('frekans (GHz)', 'frequency (GHz)')); a.set_ylabel(T('akım (mA)', 'current (mA)')); a.legend(frameon=False, loc='lower right'); fmt(a); a.xaxis.set_major_formatter(FMT); a.yaxis.set_major_formatter(FMT); out(fig, 't2-10-doyma'); print('Cort fF', Cm*1e15)
    fig, ax = plt.subplots(1, 2, figsize=(9.6, 3.9), gridspec_kw=dict(width_ratios=(1.1, 1))); a = ax[0]
    for V, c, dy in ((0, COB, 0), (1., ACC, 0)): z = np.array([-300, -10, -10, 10, 10, 60, 300]); W = 60; xs = np.linspace(-300, 310, 600); u = np.where(xs < -5, 0, np.where(xs < 5, .55 - V*(xs + 5)/40, 0)); u = np.where(xs >= 5, -V*(.25 + .75*(1 - np.clip(1 - (xs - 5)/140, 0, 1)**2)), u); a.plot(xs, u, color=c, lw=2, label=f'V = {V:g}')
    a.set_xlabel(T('konum (nm)', 'position (nm)')); a.set_ylabel(T('iletim bandı (eV)', 'conduction band (eV)')); a.legend(frameon=False); a = ax[1]; V = np.linspace(-6, 6, 400); e = 12.9*8.854e-14; W = np.sqrt(2*e*(abs(V) + .05)/1.602e-19/1e17); a.plot(V, 1e-7*e/(20e-7 + W)*1e15, color=COB, lw=2.3); a.set_ylim(0); a.set_xlabel(T('gerilim (V)', 'voltage (V)')); a.set_ylabel(T('sığa (fF)', 'capacitance (fF)')); fmt(*ax); out(fig, 't2-10-simetrik')
    S1, S0 = 1/cj(-8), 1/cj(.6); print('S', S0/1e12, S1/1e12, 'fcd THz (5 ohm)', (S1 - S0)/(2*np.pi*5)/1e12, 'Vbr', [(N, vbr(N)) for N in (5e16, 1e17, 3e17, 5e17)])
