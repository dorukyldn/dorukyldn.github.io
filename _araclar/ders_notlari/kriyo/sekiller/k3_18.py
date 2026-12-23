"""K3-18 şekilleri: katkıya göre Fermi düzeyi, özdirenç/hareketlilik, metale geçiş."""
from k3_17 import *

if __name__ == '__main__':
    fig, ax = plt.subplots(1, 2, figsize=(9.8, 4.1)); N = np.geomspace(1e11, 1e19, 200); ni = np.exp(ln_ni(300)); v = k*300/q; a = ax[0]; a.semilogx(N, v*np.arcsinh(N/2/ni), color=ACC, lw=2.3, label=T('n tipi', 'n type')); a.semilogx(N, -v*np.arcsinh(N/2/ni), color=COB, lw=2.3, label=T('p tipi', 'p type')); a.axhline(0, color=GR, lw=1, ls='--'); [a.axhline(s*.56, color=BK, lw=1.2) for s in (1, -1)]; a.text(1.5e11, .585, '$E_C$'); a.text(1.5e11, -.65, '$E_V$'); a.set_ylim(-.7, .7); a.set_xlabel(T('katkı (cm$^{-3}$)', 'doping (cm$^{-3}$)')); a.set_ylabel('$E_F-E_{Fi}$ (eV)'); a.legend(frameon=False, loc='center left', bbox_to_anchor=(.6, .55)); fmt(a); a = ax[1]; N = np.geomspace(1e14, 1e20, 200)
    a.loglog(N, 1/(q*N*arora(N, 300)), color=ACC, lw=2.3, label=T('n tipi', 'n type')); a.loglog(N, 1/(q*N*arora(N, 300, 'p')), color=COB, lw=2.3, label=T('p tipi', 'p type')); a.set_xlabel(T('katkı (cm$^{-3}$)', 'doping (cm$^{-3}$)')); a.set_ylabel(T('özdirenç (Ω·cm)', 'resistivity (Ω·cm)')); a.legend(frameon=False); fmt(a); out(fig, 'k3-18-katki')
    fig, ax = plt.subplots(1, 3, figsize=(9.6, 3.5), sharey=True)
    for i, (a, l) in enumerate(zip(ax, (T('seyrek: tek tek düzeyler', 'sparse: separate levels'), T('sık: düzeyler bant olur', 'dense: levels form a band'), T('çok sık: bantlar birleşir', 'very dense: bands merge')))):
        a.fill_between([0, 10], 5, 7, color=ACC, alpha=.25, lw=0); a.plot([0, 10], [5, 5], color=ACC, lw=1.8); a.set_title(l, fontsize=11); a.axis('off'); a.text(9.9, 6.2, '$E_C$', ha='right')
        if i == 0: [a.plot([x, x + .8], [4, 4], color=COB, lw=2.5) for x in (1, 4.6, 8.2)]; a.text(5, 3.1, '$E_D$', color=COB, ha='center'); a.text(5, 1.6, T('soğukta donar', 'freezes in the cold'), ha='center', fontsize=10.5)
        if i == 1: a.fill_between([0, 10], 3.7, 4.3, color=COB, alpha=.45, lw=0); a.text(5, 1.6, T('zayıf iletim kalır', 'weak conduction remains'), ha='center', fontsize=10.5)
        if i == 2: a.fill_between([0, 10], 3.4, 5.3, color=COB, alpha=.4, lw=0); a.plot([0, 10], [5.3, 5.3], color=BK, lw=1.3, ls='--'); a.text(.2, 5.5, '$E_F$'); a.text(5, 1.6, T('donmaz: metal gibi', 'no freeze-out: like a metal'), ha='center', fontsize=10.5)
        a.set_ylim(1, 7.2)
    out(fig, 'k3-18-metal')
    print('EFi-orta meV', .75*v*np.log(.56/1.08)*1e3, 'a=', [(n, (n**(-1/3))*1e7) for n in (1e15, 1e17, 3.7e18, 1e20)], 'mu_p 1.25e16+..', arora(1.75e16, 300, 'p'), 'sigma', q*7.5e15*410, 'Nc 4.2', nler(4.2)[0], 'a_B nm', .25*(3.7e18)**(-1/3)*1e7, 'NC300', nler(300)[0]); print('rho 1e20 n', 1/(q*1e20*arora(1e20, 300)), 'ρ1e15', 1/(q*1e15*arora(1e15, 300)))
