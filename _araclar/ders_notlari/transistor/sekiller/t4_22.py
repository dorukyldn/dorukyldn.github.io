"""T4-22 şekilleri: delta katkılı HEMT'in bant çizgesi, kaldıraç kuralı, yük denetimi."""
from t4_21 import *


def ns2(VG, Nd=3.5e12, db=30., sp=3., dD=8., dEc=.18, phi=.8, eps=12.9):
    """Delta katkılı HEMT'te kanal yoğunluğu (cm⁻²) ve eşik (V). Uzunluklar nm."""
    e = eps*8.854e-14/1.602e-19; D = (db + dD)*1e-7; dd = (db - sp)*1e-7; Vt = phi - dEc - Nd*dd/e; return np.clip(e*(np.asarray(VG, float) - Vt)/D, 0, None), Vt


def nust(sp=3., dEc=.18, m=.067, eps=12.9):
    """Yan kanal açılmadan önceki en büyük yoğunluk (cm⁻²)."""
    e = eps*8.854e-14/1.602e-19; return dEc/(sp*1e-7/e + np.pi*1.0546e-34**2/(m*9.109e-31)/1.602e-19*1e4)


if __name__ == '__main__':
    n0, Vt = ns2(0.); n0 = float(n0); e = 12.9*8.854e-14/1.602e-19; print('ns0', n0, 'Vt', Vt, 'ust', nust(), 'dd', [(s, float(ns2(0., sp=s)[0]), float(ns2(.62, sp=s)[0])/3.5e12) for s in (3, 10, 15, 25)])
    fig, ax = plt.subplots(1, 2, figsize=(9.8, 4.1)); a = ax[0]
    for V, c, l in ((0., COB, '0 V'), (-.7, GR, dec(-.7).replace('-', '−') + ' V')):
        n = float(ns2(V)[0]); F1 = (3.5e12 - n)/e; F2 = n/e; al = 3.57e-14*n; V2 = al - .18; Vd = -al + .18 - F2*3e-7; x = np.array([0, 27, 30]); y = np.array([.8 - V, Vd, -al + .18]); z = np.linspace(0, 40, 200); E0 = F2; k = 8. ; yk = -al + max(E0, 1e4)*12e-7*(1 - np.exp(-z/12.))*1.0; a.plot(np.r_[x, 30 + z], np.r_[y, yk], color=c, lw=2.3, label='$V_G$ = ' + l)
    a.axhline(0, color=ACC, lw=1.3, ls=':'); a.text(68, .03, '$E_F$', color=ACC, ha='right'); a.axvline(30, color=BK, lw=.8, ls=':'); a.text(3, 1.55, T('kapı', 'gate'), color=BK); a.text(15, -.27, 'AlGaAs', ha='center', color=GR); a.text(50, -.27, 'GaAs', ha='center', color=GR); a.set_ylim(-.35, 1.7); a.legend(frameon=False); a.set_xlabel(T('derinlik (nm)', 'depth (nm)')); a.set_ylabel(T('iletim bandı (eV)', 'conduction band (eV)'))
    a = ax[1]; g = np.linspace(-1.2, .8, 200); n = ns2(g)[0]; m = np.minimum(n, nust()); a.plot(g, m/1e12, color=COB, lw=2.5, label=T('kanal', 'channel')); a.plot(g, (n - m)/1e12, color=ACC, lw=2.5, label=T('AlGaAs içi (yan kanal)', 'inside AlGaAs (parasitic)')); a.legend(frameon=False, fontsize=10); a.set_ylim(0, 3.4); a.set_xlabel('$V_G$ (V)'); a.set_ylabel('$n_s$ (10¹² cm⁻²)'); fmt(*ax); out(fig, 't4-22-bant')
    fig, a = canvas(8.6, 3.0, 114, 39); a.plot([10, 100], [18, 18], color=BK, lw=3); a.fill([78, 74, 82], [18, 9, 9], color=ACC, lw=0); txt(a, 78, 5, T('delta katkı', 'delta doping'), ACC)
    for x, h, l, c in ((10, 5, T('kapı metali', 'gate metal'), GR), (100, 14, T('elektron gazı', 'electron gas'), COB)): kat(a, x - 7, x + 7, 18.6, 18.6 + h, c, .8); txt(a, x, 18.6 + h + 2.6, l, c)
    for x0, x1, l in ((10, 78, '$d_\\delta$'), (78, 100, '$D - d_\\delta$')): a.annotate('', (x0, 14.5), (x1, 14.5), arrowprops=dict(arrowstyle='<|-|>', color=GR, lw=1)); txt(a, (x0 + x1)/2 + (4 if x0 > 50 else -8), 11.6, l, GR)
    a.set_xlim(0, 114); out(fig, 't4-22-kaldirac'); print('C fF/um2', 12.9*8.854e-14/38e-7*1e7)
