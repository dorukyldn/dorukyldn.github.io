"""T1-05 şekilleri: N-AlGaAs / p-GaAs bant çizimi, bant aralığı-örgü sabiti, geçişli eklem ve kritik kalınlık."""
from t1_04 import *
kT, q0, e0 = .02585, 1.602e-19, 8.854e-14


def brentq(f, a, b):
    """[a, b] içindeki kök (ikiye bölme)."""
    s = f(a) > 0
    for _ in range(80):
        m = (a + b)/2
        if (f(m) > 0) == s: a = m
        else: b = m
    return (a + b)/2


# (örgü sabiti Å, doğrudan aralık eV, dolaylı X aralığı eV), 300 K
UCLU = {'GaAs': (5.653, 1.424, 1.90), 'AlAs': (5.661, 3.0, 2.16), 'InAs': (6.058, .354, 1.37), 'InP': (5.869, 1.344, 2.3), 'GaP': (5.451, 2.78, 2.27)}
EGIK = {('GaAs', 'InAs'): .477, ('GaP', 'InP'): .65, ('AlAs', 'InAs'): .70, ('GaAs', 'AlAs'): .37}


def alasim(A, B, x):
    """A(1-x)B(x): örgü sabiti (doğrusal) ve bant aralığı (eğrilikli)."""
    a, b = UCLU[A], UCLU[B]; return a[0] + x*(b[0] - a[0]), np.minimum(a[1] + x*(b[1] - a[1]) - EGIK[A, B]*x*(1 - x), a[2] + x*(b[2] - a[2]))


def algaas(x): return 1.424 + 1.247*x, .65*1.247*x, .35*1.247*x       # Eg, dEc, dEv (x < 0,45)


def eklem(Nd, Na, x=.3, V=0.):
    """N-AlGaAs / p-GaAs: Vbi, tükenme genişlikleri (cm), gerilim payları, alanlar (V/cm)."""
    Eg, dc, dv = algaas(x); dn, dp = kT*np.log(6.5e17/Nd), kT*np.log(9e18/Na); Vb = 1.424 + dc - dn - dp; e1, e2 = (12.9 - 2.8*x)*e0, 12.9*e0
    V1 = (Vb - V)*e2*Na/(e2*Na + e1*Nd); V2 = Vb - V - V1; W1, W2 = np.sqrt(2*e1*V1/q0/Nd), np.sqrt(2*e2*V2/q0/Na)
    return dict(Vb=Vb, V1=V1, V2=V2, W1=W1, W2=W2, E1=q0*Nd*W1/e1, E2=q0*Na*W2/e2, dn=dn, dp=dp, Eg=Eg, dc=dc, dv=dv)


def hc(f, nu=.31, b=4.):
    """Matthews-Blakeslee kritik kalınlığı (nm)."""
    g = lambda h: h - b*(1 - nu/4)/(4*np.pi*f*(1 + nu)*.5)*(np.log(h/b) + 1); return brentq(g, 8, 1e5)/10


if __name__ == '__main__':
    r = eklem(1e17, 1e17); fig, ax = plt.subplots(1, 2, figsize=(9.6, 4.2)); a = ax[0]
    for s, Ec, Eg, l, F in ((0, 0, r['Eg'], 'N-AlGaAs', -r['dn']), (1.25, -r['dc'], 1.424, 'p-GaAs', -r['dc'] - 1.424 + r['dp'])):
        a.plot([s, s + 1], [Ec]*2, color=COB, lw=2.2); a.plot([s, s + 1], [Ec - Eg]*2, color=ACC, lw=2.2); a.plot([s, s + 1], [F]*2, color=GR, ls='--', lw=1.3); a.text(s + .5, .13, l, ha='center', fontsize=11); a.text(s + .5, Ec - Eg/2, dec(round(Eg, 2)) + ' eV', ha='center', va='center', fontsize=10.5)
    a.text(1.125, -r['dc']/2, 'ΔEc', ha='center', va='center', color=COB, fontsize=10.5); a.text(1.125, -(r['Eg'] + r['dc'] + 1.424)/2, 'ΔEv', ha='center', va='center', color=ACC, fontsize=10.5); a.set_ylim(-2.1, .35); a.set_xticks([]); a.set_title(T('Ayrıyken', 'Apart'), fontsize=11.5)
    a = ax[1]; W1, W2 = r['W1']*1e7, r['W2']*1e7; x1 = np.linspace(-200, 0, 400); x2 = np.linspace(0, 200, 400)
    c1 = r['dn'] + r['V1']*np.clip(1 + x1/W1, 0, 1)**2; c2 = c1[-1] - r['dc'] + r['V2']*(1 - np.clip(1 - x2/W2, 0, 1)**2)
    a.plot(np.r_[x1, x2], np.r_[c1, c2], color=COB, lw=2.2); a.plot(np.r_[x1, x2], np.r_[c1 - r['Eg'], c2 - 1.424], color=ACC, lw=2.2); a.axhline(0, color=GR, ls='--', lw=1.3); a.text(-195, .12, 'Ec', color=COB); a.text(-195, -1.62, 'Ev', color=ACC); a.text(120, .06, 'EF', color=GR); a.annotate(T('sivri uç', 'spike'), (0, c1[-1]), (-150, c1[-1] - .05), fontsize=10.5, arrowprops=dict(arrowstyle='-', color=GR)); a.set_xlabel(T('konum (nm)', 'position (nm)')); a.set_title(T('Birleşince (hesap)', 'Joined (calculated)'), fontsize=11.5); [z.set_ylabel(T('enerji (eV)', 'energy (eV)')) for z in ax]; fmt(*ax); ax[0].set_xticks([]); out(fig, 't1-05-bant')
    fig, a = plt.subplots(figsize=(8.6, 4.6)); x = np.linspace(0, 1, 200)
    for (A, B), c in zip(EGIK, (COB, ACC, MOR, GR)): k = alasim(A, B, x); a.plot(*k, color=c, lw=1.9)
    for n, (u, v, w) in UCLU.items(): v = min(v, w); a.plot([u], [v], 'o', color=BK, ms=6); a.text(u + (.012 if n != 'AlAs' else -.012), v + (.06 if n != 'InP' else -.14), n, fontsize=11, ha='left' if n != 'AlAs' else 'right')
    for u, l in ((5.653, T('GaAs taban', 'GaAs substrate')), (5.869, T('InP taban', 'InP substrate'))): a.axvline(u, color=GR, ls=':', lw=1.3); a.text(u + .006, .12, l, color=GR, fontsize=10)
    R = {}
    for A, B, t, n in (('GaAs', 'InAs', 5.869, 'InGaAs'), ('GaP', 'InP', 5.653, 'InGaP'), ('AlAs', 'InAs', 5.869, 'InAlAs')): z = brentq(lambda z: alasim(A, B, z)[0] - t, 0, 1); R[n] = (z, alasim(A, B, z)[1]); a.plot([t], [R[n][1]], 's', color=ACC, ms=7); a.text(t + (-.012 if n != 'InAlAs' else .012), R[n][1] + (-.05 if n != 'InAlAs' else .06), ha='right' if n != 'InAlAs' else 'left', s= f'{n}\n(In {dec(round(100*z))} %)' if LANG == 'en' else f'{n}\n(In %{round(100*z)})', color=ACC, fontsize=10, va='top' if n != 'InAlAs' else 'bottom')
    a.set_xlabel(T('örgü sabiti (Å)', 'lattice constant (Å)')); a.set_ylabel(T('bant aralığı (eV)', 'band gap (eV)')); a.set_ylim(0, 2.6); fmt(a); out(fig, 't1-05-kafes')
    fig, ax = plt.subplots(1, 2, figsize=(9.6, 4)); a = ax[0]; x = np.linspace(0, 100, 200); u = np.clip((x - 25)/50, 0, 1); a.plot(x, .1 - .1*u, color=COB, lw=2.3); a.plot(x, -1.4 + .06*u, color=ACC, lw=2.3)
    for y0, s, c, l in ((.2, 1, COB, T('elektron', 'electron')), (-1.52, 1, ACC, T('delik', 'hole'))): a.annotate('', (70, y0 - (.05 if y0 > 0 else -.02)), (32, y0), arrowprops=dict(arrowstyle='-|>', color=c, lw=1.6)); a.text(50, y0 + (.06 if y0 > 0 else -.14), l, ha='center', color=c)
    a.text(8, -.65, T('geniş\nbant', 'wide\ngap'), ha='center', color=GR); a.text(90, -.65, T('dar\nbant', 'narrow\ngap'), ha='center', color=GR); a.set_ylim(-1.85, .45); a.set_xlabel(T('konum (nm)', 'position (nm)')); a.set_ylabel(T('enerji (eV)', 'energy (eV)'))
    a = ax[1]; X = np.linspace(.04, .53, 100); f = X*(6.058 - 5.653)/5.653; H = [hc(z) for z in f]; a.semilogy(100*X, H, color=COB, lw=2.3); a.fill_between(100*X, 1, H, color=COB, alpha=.1, lw=0); a.text(17, 3, T('gerilmeli, kusursuz', 'strained, no defects'), color=COB, ha='center'); a.text(38, 40, T('gevşer, dislokasyon doğar', 'relaxes, dislocations form'), color=ACC, ha='center', fontsize=10); a.set_ylim(1, 100); a.set_xlabel(T('GaAs üstündeki InGaAs içinde indiyum (%)', 'indium in InGaAs on GaAs (%)')); a.set_ylabel(T('kritik kalınlık (nm)', 'critical thickness (nm)')); fmt(*ax); a.yaxis.set_major_formatter(FMT); out(fig, 't1-05-gerilme')
    print({k: float(np.format_float_positional(v, 4, fractional=False)) for k, v in r.items()}, R); print('hc', [(z, z*.405/5.653, hc(z*.405/5.653)) for z in (.1, .15, .2, .25, .3, .53)]); print('esit eklem p-n GaAs', eklem(1e17, 1e17, 0)['Vb'])
    for z in (.2, .3): e = algaas(z); print(z, e, 'ani', np.exp(e[2]/kT), 'gecisli', np.exp((e[0] - 1.424)/kT))
    print('0.4 eV', np.exp(.4/kT), 'alan 0.1 eV/50 nm kV/cm', .1/50e-7/1e3)
