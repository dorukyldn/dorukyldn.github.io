"""K1-03 şekilleri: basamak potansiyeli, sonsuz kuyuda olasılık, hidrojen düzeyleri, ışınsal olasılık."""
from k1_02 import *
aB = 0.0529177
RY = 13.605693


def basamak(E, V, x):
    """x<0'da 0, x>0'da V (eV) potansiyeline soldan gelen birim dalga; x nm. Dönen: psi, R."""
    k1 = np.sqrt(2*m0*E*q)/hb*1e-9; k2 = np.sqrt(2*m0*(E - V)*q + 0j)/hb*1e-9
    r = (k1 - k2)/(k1 + k2); return np.where(x < 0, np.exp(1j*k1*x) + r*np.exp(-1j*k1*x), (1 + r)*np.exp(1j*k2*x)), abs(r)**2


if __name__ == '__main__':
    # 1) basamak
    x = np.linspace(-2, 2, 2000); fig, ax = plt.subplots(1, 3, figsize=(10.4, 3.7), width_ratios=[1, 1, .95])
    for a, E, c in zip(ax, (.7, 1.3), (ACC, COB)):
        y, R = basamak(E, 1, x); y = y*(np.exp(-1j*np.angle(y[1000]))); a.plot([-2, 0, 0, 2], [0, 0, 1, 1], color=GR, lw=1.8); a.axhline(E, color=c, lw=.8, ls=':'); a.plot(x, E + .16*y.real, color=c, lw=1.9)
        a.set_ylim(-.05, 1.85); a.set_title(f'$E$ = {dec(E)} $V_0$', fontsize=11.5); a.set_xlabel(T('konum (nm)', 'position (nm)')); print('R', E, R, 'sönme nm', 1/(np.sqrt(2*m0*abs(1 - E)*q)/hb)*1e9)
    ax[0].set_ylabel(T('enerji / $V_0$', 'energy / $V_0$')); e = np.linspace(.02, 3, 600); a = ax[2]; a.plot(e, [basamak(z, 1, x[:1])[1] for z in e], color=BK, lw=2); a.set_xlabel('$E/V_0$'); a.set_title(T('yansıma olasılığı', 'reflection probability'), fontsize=11.5); a.set_ylim(0, 1.08); a.set_xlim(0, 3)
    for z in (1.1, 1.2, 2): print('R', z, basamak(z, 1, x[:1])[1])
    fmt(*ax); out(fig, 'k1-03-basamak')
    # 2) sonsuz kuyuda olasılık
    fig, a = plt.subplots(figsize=(7.6, 4.8)); z = np.linspace(0, 1, 500); C = (ACC, COB, '#7a4dff', GR); a.axvline(.5, color=GR, lw=.9, ls='--')
    for n, c in zip((1, 2, 3, 4), C): b = (n - 1)*1.25; a.fill_between(z, b, b + np.sin(n*np.pi*z)**2, color=c, alpha=.25, lw=0); a.plot(z, b + np.sin(n*np.pi*z)**2, color=c, lw=2); a.text(1.03, b + .3, f'n = {n}\n$E$ = {n*n}$E_1$' if n > 1 else 'n = 1\n$E_1$', fontsize=11, color=c)
    a.set_xlim(0, 1.2); a.set_yticks([]); a.set_xticks([0, .25, .5, .75, 1]); a.set_xticklabels(['0', 'a/4', 'a/2', '3a/4', 'a']); a.set_xlabel(T('konum', 'position')); a.set_ylabel(r'$|\psi_n|^2$'); [a.spines[s].set_visible(False) for s in ('top', 'right')]; out(fig, 'k1-03-olasilik')
    # 3) hidrojen
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.8, 4.3), width_ratios=[1, 1.35]); print('H', [-RY/n**2 for n in (1, 2, 3, 4)], '1->2 nm', h*2.99792458e8/(RY*.75*q)*1e9)
    for n in range(1, 7): a.plot([0, 1], [-RY/n**2]*2, color=C[min(n, 4) - 1], lw=2 if n < 5 else 1)
    for n, dy in ((1, .35), (2, -1.0), (3, .35)): a.text(1.04, -RY/n**2 - .25 + (0 if n == 1 else (-.35 if n == 2 else -.1)), f'n = {n}:  {dec(round(-RY/n**2, 2))} eV', fontsize=10.5, color=C[n - 1])
    a.axhline(0, color=GR, lw=1, ls='--'); a.text(.02, .35, T('serbest elektron', 'free electron'), fontsize=10, color=GR); a.set_ylim(-14.8, 1.6); a.set_xlim(0, 1.95); a.set_xticks([]); a.set_ylabel(T('enerji (eV)', 'energy (eV)')); fmt(a); a.spines['bottom'].set_visible(False)
    r = np.linspace(0, 14, 1400); P1 = 4*r**2*np.exp(-2*r); P2 = r**2*(2 - r)**2*np.exp(-r)/8; dr = r[1]; print('normlar', P1.sum()*dr, P2.sum()*dr, 'tepeler', r[P1.argmax()], r[P2.argmax()], 'r<2a0 1s', P1[r < 2].sum()*dr)
    b.plot(r, P1, color=ACC, lw=2, label='n = 1'); b.plot(r, P2, color=COB, lw=2, label='n = 2 (l = 0)'); b.set_xlabel(T('çekirdekten uzaklık $r/a_0$', 'distance from the nucleus $r/a_0$')); b.set_ylabel(T('ışınsal olasılık yoğunluğu', 'radial probability density')); b.legend(frameon=False); b.set_ylim(0, .6); b.set_xlim(0, 14); fmt(b); out(fig, 'k1-03-hidrojen')
    # 4) silisyumda katkı atomu
    Ed = RY*.26/11.7**2*1e3; rd = aB*11.7/.26; print('verici meV', Ed, 'yarıçap nm', rd, [(z, k*z/q*1e3, 45/(k*z/q*1e3)) for z in (300, 77, 4.2)])
