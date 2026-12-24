"""T4-28 şekilleri: örgü aralığı - bant aralığı, bileşik kanal, dereceli tampon."""
from t4_27 import *

IK = {'GaAs': (5.6533, 1.424), 'InAs': (6.0583, .354), 'InP': (5.8687, 1.344), 'GaP': (5.4505, 2.26), 'AlAs': (5.6611, 2.16)}


def uclu(p, q, x, b, Eq=None):
    """p(1-x) q(x) alaşımı: örgü aralığı (Å), bant aralığı (eV)."""
    a = IK[p][0]*(1 - x) + IK[q][0]*x; return a, (Eq or IK[p][1])*(1 - x) + IK[q][1]*x - b*x*(1 - x)


def dalga(F, w=8e-9, d1=.5, d2=.25, m=.045):
    """Kuyu (InGaAs, w) + arka InP: F (V/m) kapıya çekiyorsa artı. z (nm), taban durumu olasılığı, InP payı."""
    z = np.linspace(-8e-9, 32e-9, 700); h = z[1] - z[0]; V = np.where(z < 0, d1, np.where(z < w, 0, np.where(z < w + 12e-9, d2, d1))) + F*np.clip(z, 0, None); t = (1.0546e-34)**2/(2*m*9.109e-31*h*h)/1.602e-19
    E, U = np.linalg.eigh(np.diag(V + 2*t) - np.diag(np.full(699, t), 1) - np.diag(np.full(699, t), -1)); p = U[:, 0]**2/h*1e-9; return z*1e9, p, float((U[z > w, 0]**2).sum()), V


if __name__ == '__main__':
    fig, a = plt.subplots(figsize=(8, 4.6)); x = np.linspace(0, 1, 100)
    A, E = uclu('GaAs', 'InAs', x, .477); a.plot(A, E, color=COB, lw=2.3); a.text(5.79, .72, 'InGaAs', color=COB, ha='right')
    A, E = uclu('AlAs', 'InAs', x, .70, 3.0); A2 = IK['AlAs'][0]*(1 - x) + IK['InAs'][0]*x; X = 2.16*(1 - x) + 1.37*x; a.plot(A2, np.minimum(E, X), color=MOR, lw=2.3); a.text(5.88, 1.62, 'InAlAs', color=MOR)
    A, E = uclu('GaP', 'InP', x, .65, 2.78); a.plot(A, np.minimum(E, 2.26*(1 - x) + 2.2*x), color=GR, lw=2); a.text(5.58, 1.95, 'InGaP', color=GR, ha='right')
    for n, (u, v) in IK.items(): a.plot(u, v, 'o', color=BK, ms=6); a.annotate(n, (u, v), xytext=(6, 7) if n != 'GaAs' else (-8, -14), textcoords='offset points', ha='left' if n != 'GaAs' else 'right', fontsize=11)
    for u in (5.6533, 5.8687): a.axvline(u, color=ACC, lw=1.2, ls=':')
    a.set_xlabel(T('örgü aralığı (Å)', 'lattice constant (Å)')); a.set_ylabel(T('bant aralığı (eV)', 'band gap (eV)')); a.set_ylim(0, 2.6); fmt(a); out(fig, 't4-28-orgu')
    s = lambda x, y=5.8687: (uclu('GaAs', 'InAs', x, .477)[0] - y)/y*100; print('InP eslesme x', (5.8687 - 5.6533)/(6.0583 - 5.6533), 'AlIn', (5.8687 - 5.6611)/(6.0583 - 5.6611)); print('uyumsuzluk', [(x, round(s(x), 2), round(s(x, 5.6533), 2)) for x in (.2, .4, .53, .7, .8)]); print('InP ustu hk', [(x, round(hkrit(x - .53), 1)) for x in (.6, .7, .8)])
    fig, ax = plt.subplots(1, 2, figsize=(9.8, 3.9), sharey=True)
    for a, F, t in zip(ax, (8e6, -1.6e7), (T('açık', 'on'), T('kısma yakını', 'near pinch-off'))):
        z, p, r, V = dalga(F); a.plot(z, V, color=BK, lw=1.8); a.fill_between(z, 0, p*2.2, color=COB, alpha=.35, lw=0); a.axvspan(8, 20, color=ACC, alpha=.07, lw=0); a.set_xlim(-6, 24); a.set_ylim(-.3, .8); a.set_xlabel(T('derinlik (nm)', 'depth (nm)')); a.set_title(f'{t}: InP ' + (f'%{100*r:.0f}' if T(1, 0) else f'{100*r:.0f} %'), fontsize=11.5); a.text(4, -.2, 'InGaAs', ha='center', color=COB, fontsize=10); a.text(14, -.2, 'InP', ha='center', color=ACC, fontsize=10)
    ax[0].set_ylabel(T('enerji (eV)', 'energy (eV)')); fmt(*ax); out(fig, 't4-28-bilesik'); print([(F/1e5, round(dalga(F)[2], 3)) for F in (1.2e7, 8e6, 0, -8e6, -1.2e7, -1.6e7, -2e7)])
    f = s(.4, 5.6533)/100; print('40% kayma', f, 'kusur araligi nm', .2/f, 'cizgi /cm', 1e7/(.2/f)); print('NF kiyas', 10**.12 - 1, 10**.2 - 1, 290*(10**.12 - 1), 290*(10**.2 - 1))
