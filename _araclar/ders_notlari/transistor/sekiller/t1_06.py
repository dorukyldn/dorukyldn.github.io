"""T1-06 şekilleri: kare ve üçgen kuantum kuyusu, GaN'da kutuplanma, alanın kalınlıkla azalması."""
from t1_05 import *
hb, m0, qe = 1.0546e-34, 9.109e-31, 1.602e-19
AIRY = (2.338, 4.088, 5.521)
# Eg (eV), a (Å), Psp (C/m2), bağıl dielektrik
NIT = {'GaN': (3.42, 3.189, -.029, 8.9), 'AlN': (6.1, 3.112, -.081, 8.5), 'InN': (.65, 3.545, -.032, 15.3)}


def kuyu(L, V0, m=.063, mb=.088, n=1201):
    """Sonlu kare kuyunun bağlı seviyeleri (eV) ve dalga işlevleri; L nm."""
    x = np.linspace(-L/2 - 12, L/2 + 12, n); h = (x[1] - x[0])*1e-9; V = np.where(abs(x) < L/2, 0, V0); M = np.where(abs(x) < L/2, m, mb)*m0
    k = hb**2/2/qe/h**2; im = 2/(M[1:] + M[:-1]); d = np.r_[1/M[0], im] + np.r_[im, 1/M[-1]]; w, v = np.linalg.eigh(np.diag(k*d + V) - np.diag(k*im, 1) - np.diag(k*im, -1)); i = w < V0; return x, V, w[i], v[:, i]


def ucgen(F, m=.063): return [(hb**2/2/(m*m0))**(1/3)*(qe*F*100)**(2/3)*z/qe for z in AIRY]     # F V/cm, enerji eV


def broglie(E, m): return 1.2264/np.sqrt(E*m)          # nm, E eV


if __name__ == '__main__':
    fig, ax = plt.subplots(1, 2, figsize=(9.6, 4)); a = ax[0]; x, V, w, v = kuyu(10, .243); a.plot(x, 1e3*V, color=BK, lw=2)
    for i, (e, c) in enumerate(zip(w, (COB, ACC, MOR))): p = v[:, i]*np.sign(v[len(x)//2 - 100, i]); a.plot(x, 1e3*e + 32*p/abs(p).max(), color=c, lw=1.8); a.plot([-5, 5], [1e3*e]*2, color=c, lw=1, ls='--'); a.text(17, 1e3*e + 10, f'E{i+1} = {round(1e3*e)} meV', color=c, va='center', ha='right', fontsize=10.5)
    a.set_xlabel(T('konum (nm)', 'position (nm)')); a.set_ylabel(T('iletim bandı (meV)', 'conduction band (meV)')); a.set_ylim(-20, 300); a.set_title(T('Kare kuyu, 10 nm GaAs', 'Square well, 10 nm GaAs'), fontsize=11.5)
    a = ax[1]; F = qe*1e12*1e4/(12.9*8.854e-12)/100; E = ucgen(F); z = np.linspace(0, 40, 300); U = 1e3*F*100*z*1e-9*(1 - z/90); a.plot([-15, 0, 0], [200, 243, 0], color=BK, lw=2); a.plot(z, U, color=BK, lw=2)
    for i, c in ((0, COB), (1, ACC)): a.plot([0, E[i]/(F*100)*1e9*1.15], [1e3*E[i]]*2, color=c, lw=1.6); a.text(E[i]/(F*100)*1e9*1.2 + 1, 1e3*E[i] - 9, f'E{i+1}', color=c, fontsize=10.5)
    ef = 1e3*(E[0] + 1e16*np.pi*hb**2/(.063*m0)/qe); a.axhline(ef, color=GR, ls='--', lw=1.3); a.text(39, ef + 5, 'EF', color=GR, ha='right'); a.set_xlabel(T('derinlik (nm)', 'depth (nm)')); a.set_ylim(-20, 300); a.set_title(T('Üçgen kuyu, 10¹² cm⁻²', 'Triangular well, 10¹² cm⁻²'), fontsize=11.5); fmt(*ax); out(fig, 't1-06-kuyu')
    print('kare', w, 'ucgen', E, 'F kV/cm', F/1e3, 'EF', ef, 'kT'); print('de Broglie kT:', {m: broglie(.02585, m) for m in (.063, .2)}, '3.7 meV', broglie(.0037, .063), 'GaAs/GaN 1 K-lik')
    for L in (5, 8, 10, 20, 30): e = kuyu(L, .243)[2]; print(L, len(e), 1e3*e[:2])
    fig, a = canvas(9.6, 3.7, 130, 50)
    n = [(20, 40), (6, 17), (20, 11), (34, 17)]
    for p in n: a.plot([20, p[0]], [25, p[1]], color=GR, lw=2)
    for p, l, c in ((( 20, 25), 'Ga', ACC),) + tuple((p, 'N', COB) for p in n): a.add_patch(plt.Circle(p, 4, fc='white', ec=c, lw=2, zorder=3)); txt(a, *p, l, c, 11, zorder=4)
    for x0, l, g in ((50, 'GaN', 0), (92, T('GaN üstünde AlGaN', 'AlGaN on GaN'), 1)):
        a.add_patch(plt.Rectangle((x0, 14), 28, 22, fc=COB, alpha=.12, ec=GR)); txt(a, x0 + 14, 45, l)
        for i in range(5): txt(a, x0 + 3 + 5.5*i, 33, '−', COB, 15); txt(a, x0 + 3 + 5.5*i, 17, '+', ACC, 14)
        arr(a, (x0 + 9, 29.5), (x0 + 9, 20.5), c=BK); txt(a, x0 + 12, 25, 'Psp', ha='left')
        if g: arr(a, (x0 + 21, 28), (x0 + 21, 22), c=MOR); txt(a, x0 + 23, 25, 'Ppz', MOR, ha='left'); arr(a, (x0 - 1, 25), (x0 - 7, 25), c=GR); arr(a, (x0 + 29, 25), (x0 + 35, 25), c=GR)
    txt(a, 64, 7, T('yüzeyde eksi, altta artı', 'negative on top, positive below'), GR); txt(a, 106, 7, T('çekme, etkiyi büyütür', 'tension adds to the effect'), GR); out(fig, 't1-06-kutup')
    fig, a = plt.subplots(figsize=(7.6, 3.9)); d = np.linspace(1, 60, 600)
    for (k, c) in (('GaN', COB), ('AlN', ACC)): Eg, _, P, e = NIT[k]; F0 = -P/(e*8.854e-12)/1e8; dc = Eg/(F0*100)*1e3; a.plot(d, np.minimum(F0, Eg/d*10), color=c, lw=2.3, label=k); a.plot([dc/10 if 0 else Eg/F0*10], [F0], 'o', color=c); print(k, 'yük', -P/qe/1e4, 'alan MV/cm', F0, 'd nm', Eg/F0*10)
    a.set_xlabel(T('katman kalınlığı (nm)', 'layer thickness (nm)')); a.set_ylabel(T('katman içindeki alan (MV/cm)', 'field in the layer (MV/cm)')); a.legend(frameon=False); fmt(a); out(fig, 't1-06-alan')
    for z in (.2, .25, .3): al = 3.189 + z*(3.112 - 3.189); print('AlGaN', z, al, 'gerilme %', 100*(3.189 - al)/al, 'Eg', 6.1*z + 3.42*(1 - z) - .8*z*(1 - z))
