"""R1-07 şekilleri: kütle-yay benzerliği, faz uzayı, kuantum düzeyleri, Josephson eklemiyle eşit olmayan aralık."""
from r1_06 import *
hbar, PHI0 = hP/(2*np.pi), hP/(2*qe)
PZ, QZ = np.sqrt(hbar*Z0/2), np.sqrt(hbar/(2*Z0))


def eklem(EJ, EC, n=25, ng=0.):
    """Josephson eklemi + kondansatör: enerji düzeyleri (GHz), yük tabanında köşegenleştirme."""
    N = np.arange(-n, n + 1); H = np.diag(4*EC*(N - ng)**2) - EJ/2*(np.eye(2*n + 1, k=1) + np.eye(2*n + 1, k=-1))
    return np.linalg.eigvalsh(H)


if __name__ == '__main__':
    # 1) kütle-yay ve LC
    fig, a = canvas(9.2, 3.1, 100, 33)
    a.plot([4, 4], [9, 25], color=BK, lw=3); u = np.linspace(4, 25, 400); a.plot(u, 17 + 2.4*np.sin((u - 4)/21*2*np.pi*7)*((u > 6) & (u < 23)), color=COB, lw=1.7); box(a, 32, 17, 14, 13, 'm', ACC, 14); a.plot([4, 46], [10.3, 10.3], color=GR, lw=1.2)
    txt(a, 14, 22.5, 'k', COB, 13); arr(a, (32, 27), (42, 27)); txt(a, 45, 27, 'x', fs=13); txt(a, 25, 4.5, T('yay: konum enerjisi, kütle: hareket enerjisi', 'spring: potential, mass: kinetic energy'), GR, 9.5)
    a.plot([62, 90], [26, 26], color=BK, lw=1.6); a.plot([62, 90], [9, 9], color=BK, lw=1.6); bobin(a, 62, 17.5, 11, COB, True); kap(a, 90, 17.5, 11, ACC, True)
    for x in (62, 90):
        for y in ((9, 12), (23, 26)): a.plot([x, x], y, color=BK, lw=1.6)
    txt(a, 56, 17.5, '1/L', COB, 13); txt(a, 97, 17.5, 'C', ACC, 13); arr(a, (70, 29), (80, 29)); txt(a, 84, 29, 'Φ', fs=13); txt(a, 76, 4.5, T('bobin: konum gibi, kondansatör: hareket gibi', 'inductor: potential-like, capacitor: kinetic-like'), GR, 9.5); out(fig, 'r1-07-benzerlik')

    # 2) faz uzayı
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.2, 4)); w = np.linspace(0, 2*np.pi, 300)
    for E, c in ((1, GR), (2.5, COB), (4.5, ACC)): r = np.sqrt(2*E); a.plot(r*np.cos(w), -r*np.sin(w), color=c, lw=2, label=f'{dec(E)} $hf_0$'); a.annotate('', (r*np.cos(.75), -r*np.sin(.75)), (r*np.cos(.65), -r*np.sin(.65)), arrowprops=dict(arrowstyle='-|>', color=c, lw=2))
    a.set_aspect('equal'); a.set_xlim(-3.9, 3.9); a.set_ylim(-3.9, 3.9); a.axhline(0, color=GR, lw=.6); a.axvline(0, color=GR, lw=.6); a.set_xlabel(T('akı $Φ$ (ölçekli)', 'flux $Φ$ (scaled)')); a.set_ylabel(T('yük $Q$ (ölçekli)', 'charge $Q$ (scaled)')); a.legend(frameon=False, fontsize=9, loc='upper left', bbox_to_anchor=(1.0, 1)); a.set_title(T('klasik yörüngeler', 'classical orbits'), fontsize=11.5)
    x = np.linspace(-5, 5, 500); b.plot(x*PZ/PHI0*np.sqrt(2)*1e3, x*x/2, color=GR, lw=2); s = PZ/PHI0*np.sqrt(2)*1e3
    psi = [np.pi**-.25*np.exp(-x*x/2)]; psi.append(np.sqrt(2)*x*psi[0])
    for n in range(1, 3): psi.append(np.sqrt(2/(n + 1))*x*psi[n] - np.sqrt(n/(n + 1))*psi[n - 1])
    for n in range(4): b.fill_between(x*s, n + .5, n + .5 + 1.5*psi[n]**2, color=COB, alpha=.35, lw=0); r = np.sqrt(2*n + 1); b.plot([-r*s, r*s], [n + .5]*2, color=ACC, lw=1.6)
    b.set_ylim(0, 5.2); b.set_xlim(-3.9*s, 3.9*s); b.set_xlabel(T('akı ($10^{-3}\\,Φ_0$)', 'flux ($10^{-3}\\,Φ_0$)')); b.set_ylabel(T('enerji ($hf_0$)', 'energy ($hf_0$)')); b.set_title(T('kuantum: akının olasılık dağılımı', 'quantum: probability of the flux'), fontsize=11.5); fmt(a, b); out(fig, 'r1-07-faz')

    # 3) doğrusal bobin ve Josephson eklemi
    EJ, EC = 15., .3; e = eklem(EJ, EC); f = np.diff(e); print('fij', f[:4]); f0 = np.sqrt(8*EJ*EC)
    fig, ax = plt.subplots(1, 2, figsize=(9.2, 4), sharey=True); p = np.linspace(-np.pi, np.pi, 400)
    for a, U, lv, t in ((ax[0], EJ*p*p/2, f0*(np.arange(4) + .5), T('bobin: eşit aralık', 'inductor: equal spacing')), (ax[1], EJ*(1 - np.cos(p)), e[:4] + EJ, T('Josephson eklemi: daralan aralık', 'Josephson junction: shrinking spacing'))):
        a.plot(p/np.pi, U, color=GR, lw=2); a.set_ylim(0, 31); a.set_title(t, fontsize=11.5); a.set_xlabel(T('faz (π)', 'phase (π)')); a.margins(x=0)
        for i, l in enumerate(lv):
            ic = U <= l; a.plot(p[ic][[0, -1]]/np.pi, [l, l], color=ACC, lw=2)
            if i: a.text(0, (lv[i] + lv[i - 1])/2, dec(round(lv[i] - lv[i - 1], 2)) + ' GHz', ha='center', va='center', fontsize=10)
    ax[0].set_ylabel(T('enerji / h (GHz)', 'energy / h (GHz)')); fmt(*ax); out(fig, 'r1-07-eklem')
    print('PhiZ', PZ, PZ/PHI0, 'QZ/e', QZ/qe, 'Vz uV', QZ/C*1e6, 'Iz nA', PZ/L*1e9, PZ*QZ/hbar)
