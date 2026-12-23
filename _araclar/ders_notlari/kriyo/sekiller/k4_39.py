"""K4-39 şekilleri: sabit oksit yükü, arayüz tuzakları ve sıcaklığın C-V eğrisine etkisi."""
from k4_38 import *


if __name__ == '__main__':
    NA, tox = 1e17, 5e-9; cox = eoxs/tox; ps = tara(NA, 300); vh, ch, _ = cv(NA, tox, 300, ps, True); f = pF(NA, 300); fig, ax = plt.subplots(1, 2, figsize=(9.8, 4.1), sharey=True); a = ax[0]
    for N, c in ((0, BK), (5e11, COB), (1e12, ACC)): d = -q*N*1e4/cox; a.plot(vh + d, ch/cox, color=c, lw=2.2, label='$N_f=0$' if N == 0 else '$N_f=' + ('5\\times10^{11}' if N < 1e12 else '10^{12}') + '$ cm⁻²'); print('Nf', N, 'dV', d)
    a.set_title(T('sabit oksit yükü', 'fixed oxide charge'), fontsize=11.5); a.set_ylabel('$C/C_{ox}$'); a = ax[1]; D = 3e12; a.plot(vh, ch/cox, color=BK, lw=2.2, label=T('tuzaksız', 'no traps')); s = np.clip(ps, -.12, 2*f + .15); dv = q*D*1e4*(s - f)/cox; a.plot(vh + dv, ch/cox, color=ACC, lw=2.2, ls='--', label='$D_{it}=3\\times10^{12}$'); i = np.abs(ps - f).argmin(); dot(a, vh[i], ch[i]/cox); a.annotate(T('band ortası', 'mid-gap'), (vh[i], ch[i]/cox), (vh[i] + .5, .8), fontsize=10, arrowprops=dict(arrowstyle='->', color=BK, lw=.9)); print('Dit: midgap V', vh[i], 'esik kaymasi', q*D*1e4*f/cox, 'FB', -q*D*1e4*f/cox); a.set_title(T('arayüz tuzakları', 'interface traps'), fontsize=11.5)
    for a in ax: a.set_xlim(-2, 2.2); a.set_ylim(0, 1.1); a.set_xlabel('$V_G-V_{FB,0}$ (V)'); a.legend(frameon=False, loc='lower left', fontsize=9.5); fmt(a)
    out(fig, 'k4-39-yuk')
    fig, a = plt.subplots(figsize=(8.2, 4.2))
    for x, c in ((300, ACC), (77, GR), (10, COB)):
        p = tara(NA, x); v, cc, _ = cv(NA, tox, x, p); m = np.isfinite(cc); a.plot(v[m], cc[m]/cox, color=c, lw=2.2, label=f'{x} K'); i = cc[m][v[m] > .1].argmin(); f = pF(NA, x); print(x, 'phiF', f, 'Vt', 2*f + np.sqrt(4*eS*q*1e23*f)/cox, 'Cmin', cc[m][v[m] > .1][i]/cox, 'gecis genisligi', np.ptp(v[m][(v[m] > .5) & (cc[m]/cox > .3*1) & (cc[m]/cox < .8)]) if x else 0, 'CFB', np.interp(0, v, cc)/cox)
    a.set_xlim(-1, 2.2); a.set_ylim(0, 1.1); a.set_xlabel('$V_G-V_{FB}$ (V)'); a.set_ylabel(T('$C/C_{ox}$ (alçak frekans)', '$C/C_{ox}$ (low frequency)')); a.legend(frameon=False, loc='lower left'); fmt(a); out(fig, 'k4-39-soguk')
