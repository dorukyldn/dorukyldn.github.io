"""T7-42 şekilleri: Gummel eğrisi ve kazanç; ortak baz ve ortak emetör çıkış eğrileri."""
from t6_41 import *
VT = .02585


def gummel(V, IS=1e-17, b=100, I2=2e-14, IK=5e-3, RE=5, RB=100):
    """Uç gerilimi V için (IC, IB); üretim-birleşme (n=2), yüksek enjeksiyon ve seri direnç."""
    lo, hi = 0., V
    for _ in range(70):
        m = (lo + hi)/2; I = IS*np.expm1(m/VT); C = I/(1 + np.sqrt(I/IK)); B = I/b + I2*np.expm1(m/2/VT); lo, hi = (m, hi) if m + (C + B)*RE + B*RB < V else (lo, m)
    return C, B


def em(vbe, vbc, IS=1e-16, aF=.99, aR=.5):
    """Ebers–Moll: (IE, IC) npn, IE dışarı."""
    F, R = IS*np.expm1(vbe/VT), IS*np.expm1(vbc/VT); return F/aF - R, F - R/aR


if __name__ == '__main__':
    V = np.linspace(.3, 1.05, 160); r = np.array([gummel(v) for v in V]); fig, ax = plt.subplots(1, 2, figsize=(9.8, 3.9)); a = ax[0]
    a.semilogy(V, r[:, 0], color=COB, lw=2.3, label='I_C'.replace('_C', 'c')); a.semilogy(V, r[:, 1], color=ACC, lw=2.3, label='Ib'); a.legend(frameon=False); a.set_ylim(1e-12, 1); a.set_xlabel(T('baz–emetör gerilimi (V)', 'base–emitter voltage (V)')); a.set_ylabel(T('akım (A)', 'current (A)'))
    b = r[:, 0]/r[:, 1]; ax[1].semilogx(r[:, 0], b, color=MOR, lw=2.3); ax[1].set_ylim(0, 110); ax[1].set_xlabel(T('kolektör akımı (A)', 'collector current (A)')); ax[1].set_ylabel(T('akım kazancı β', 'current gain β')); fmt(*ax); a.set_yticks([1e-12, 1e-9, 1e-6, 1e-3, 1]); out(fig, 't7-42-gummel')
    for q in (1e-9, 1e-7, 1e-5, 1e-3, 1e-2): print(q, 'beta', np.interp(q, r[:, 0], b))
    fig, ax = plt.subplots(1, 2, figsize=(9.8, 3.9)); a = ax[0]; W = np.linspace(-.9, 3, 500)
    for IE in (1, 2, 3, 4, 5):
        R = 1e-16*np.expm1(np.clip(-W, None, .9)/VT); IC = (IE*1e-3 + R)*.99 - R/.5; a.plot(W, IC*1e3, color=COB, lw=2); print('CB', IE, 'IC(0)', .99*IE, 'sifir VCB', -VT*np.log(IE*1e-3*.99/(1/.5 - .99)/1e-16))
    a.set_ylim(0, 5.6); a.axvline(0, color=GR, ls=':'); a.set_xlabel(T('kolektör–baz gerilimi (V)', 'collector–base voltage (V)')); a.set_ylabel(T('kolektör akımı (mA)', 'collector current (mA)')); a.set_title(T('ortak baz', 'common base'), fontsize=11)
    a = ax[1]; U = np.linspace(0, 3, 300)
    for IB in (10, 20, 30, 40, 50):
        y = []
        for u in U:
            s = brentq(lambda v: em(v, v - u)[0] - em(v, v - u)[1] - IB*1e-6, 0, 1); y.append(em(s, s - u)[1]*1e3*(1 + u/30))
        a.plot(U, y, color=ACC, lw=2)
    a.set_ylim(0, 5.6); a.set_xlabel(T('kolektör–emetör gerilimi (V)', 'collector–emitter voltage (V)')); a.set_title(T('ortak emetör', 'common emitter'), fontsize=11); fmt(*ax); out(fig, 't7-42-cikis')
    print('BVceo/BVcbo', [(q, round(q**-.25, 2), round(20*q**-.25, 1)) for q in (50, 100, 200, 300)], 'gm 1mA', 1/VT)
