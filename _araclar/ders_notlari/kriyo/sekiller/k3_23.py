"""K3-23 şekilleri: Fermi düzeyinin yolu (donmalı/donmasız), delta phi_F."""
from k3_22 import *

if __name__ == '__main__':
    t = np.linspace(4.2, 300, 400); fig, ax = plt.subplots(1, 2, figsize=(9.8, 4.1)); a = ax[0]
    for N, c, l in ((1e15, GR, '10^{15}'), (1e16, MOR, '10^{16}'), (1e17, COB, '10^{17}')): a.plot(t, [pF(N, x) for x in t], color=c, lw=1.3, ls='--'); a.plot(t, [pFs(N, x) for x in t], color=c, lw=2.3, label=f'$N_A={l}$')
    a.plot(t, [aralik(x)/2 for x in t], color=BK, lw=1, ls=':'); a.text(150, .59, '$E_G/2$', fontsize=10.5); a.set_xlabel(T('sıcaklık (K)', 'temperature (K)')); a.set_ylabel(T('$\\phi_F$ (kesikli), $\\phi_F^*$ (düz), V', '$\\phi_F$ (dashed), $\\phi_F^*$ (solid), V')); a.legend(frameon=False, loc='lower left'); a.set_ylim(.25, .62); fmt(a); a = ax[1]
    for N, c, l in ((1e15, GR, '10^{15}'), (1e16, MOR, '10^{16}'), (1e17, COB, '10^{17}'), (1e18, ACC, '10^{18}')): a.plot(t, [(pF(N, x) - pFs(N, x))*1e3 for x in t], color=c, lw=2.2, label=f'${l}$'); print(N, [(x, round((pF(N, x) - pFs(N, x))*1e3, 2), round(pF(N, x), 4), round(pFs(N, x), 4)) for x in (300, 77, 30, 4.2)], 'Eg/2', aralik(4.2)/2)
    a.axhline(22.5, color=GR, lw=.9, ls=':'); a.set_xlabel(T('sıcaklık (K)', 'temperature (K)')); a.set_ylabel(r'$\Delta\phi_F$ (mV)'); a.legend(frameon=False, title='$N_A$ (cm$^{-3}$)', fontsize=10); fmt(a); out(fig, 'k3-23-fermi')
    fig, ax = plt.subplots(1, 3, figsize=(9.8, 3.7))
    for a, l, lv, ef, c in zip(ax, (T('n tipi, 0 K', 'n type, 0 K'), T('p tipi, 0 K', 'p type, 0 K'), T('dejenere n tipi', 'degenerate n type')), (8, 2, None), (8.5, 1.5, 9.6), (ACC, COB, ACC)):
        a.plot([0, 10], [9, 9], color=ACC, lw=2.3); a.plot([0, 10], [1, 1], color=COB, lw=2.3); a.text(10.2, 8.95, '$E_C$', va='center'); a.text(10.2, .95, '$E_V$', va='center'); a.set_xlim(0, 11.6); a.set_ylim(0, 10.6); a.axis('off'); a.set_title(l, fontsize=11.5); a.plot([0, 10], [ef, ef], color=BK, lw=1.4, ls='--')
        if lv: [a.plot([x, x + .7], [lv, lv], color=MOR, lw=3) for x in (.8, 3, 5.2, 7.4)]; a.text(4.5, lv - 1. if lv > 5 else lv + .7, '$E_D$' if lv > 5 else '$E_A$', color=MOR, ha='center'); a.text(10.2, ef + (-.35 if lv > 5 else .45), '$E_F$', va='center')
        else: a.fill_between([0, 10], 9, 9.6, color=ACC, alpha=.4, lw=0); a.text(5, 9.8, '$E_F$', ha='center'); a.text(5, 7.7, T('dolu durumlar', 'filled states'), ha='center', fontsize=10.5)
    out(fig, 'k3-23-duzey'); print('3kT meV 4.2', 3*k*4.2/q*1e3)
