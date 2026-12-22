"""P6-37 şekilleri: diferansiyel gecikme hücresi, eşlenik kutuplama ve frekans-salınım ilişkisi. Hücre: Ib 200 uA, R 2 kohm, C 20 fF, VDD 1,8 V."""
from ortak import *
from p4_24 import gnd, res, cap, src
from p6_36 import nmos, pmos, frek


def cift(v, Ib, b):
    """Karesel MOS çifti: diferansiyel çıkış akımı (A)."""
    vm = np.sqrt(2*Ib/b); w = np.clip(v, -vm, vm); return b/2*w*np.sqrt(4*Ib/b - w*w)


def halka(Ib, R, C, b, n=3, per=40):
    tau = R*C; dt = tau/150; x = np.zeros(n); x[0] = .02; m = int(per*tau/dt*3.6/1.7); X = np.zeros(m)
    for i in range(m): x = x + dt/C*(-cift(np.roll(x, 1), Ib, b) - x/R); X[i] = x[0]
    t = np.arange(m)*dt; return frek(t, X), X[m//2:].max()


if __name__ == '__main__':
    fig, a = canvas(9, 4.6, 100, 51); L = lambda *p: arr(a, *p, ok=False)
    # hücre
    for x, s in ((56, 1), (80, -1)):
        L((x, 48), (x, 44)); pmos(a, x, 40, s=s, g=7); L((x, 36), (x, 24)); dot(a, x, 30); L((x, 20 - 4), (x, 13))
    nmos(a, 56, 20); a.plot([80, 80, 82], [24, 21.8, 21.8], color=BK, lw=1.6); arr(a, (82, 18.2), (80, 18.2), lw=1.3); a.plot([80, 80], [18.2, 16], color=BK, lw=1.6); a.plot([82, 82], [17.4, 22.6], color=BK, lw=2); a.plot([82.9]*2, [17.8, 22.2], color=BK, lw=2); L((82.9, 20), (85, 20))
    L((50, 48), (86, 48)); txt(a, 68, 50.3, '$V_{DD}$'); L((56, 13), (80, 13)); L((68, 13), (68, 12)); nmos(a, 68, 8); L((68, 4), (68, 3)); gnd(a, 68, 3); txt(a, 62, 8, '$V_b$', ha='right'); txt(a, 71, 8, '$I_b$', ha='left'); txt(a, 50, 20, '$I_p$', ha='right'); txt(a, 86, 20, '$I_n$', ha='left'); txt(a, 58, 30, '$V_{on}$', COB, ha='left'); txt(a, 78, 30, '$V_{op}$', COB, ha='right')
    # eşlenik
    x = 26; L((20, 48), (32, 48)); L((x, 48), (x, 44)); pmos(a, x, 40, g=9); L((x, 36), (x, 24)); nmos(a, x, 20); L((x, 16), (x, 12)); nmos(a, x, 8); L((x, 4), (x, 3)); gnd(a, x, 3); txt(a, 20, 20, '$V_{DD}$', ha='right'); txt(a, 20, 8, '$V_b$', ha='right'); txt(a, 26, 50.3, '$V_{DD}$')
    a.plot([12, 12, 5, 12], [35, 25, 30, 35], color=BK, lw=1.6); L((26, 27.5), (12, 27.5)); dot(a, 26, 27.5); txt(a, 10.8, 27.6, '+', fs=9); txt(a, 10.8, 32.4, '−', fs=9); L((12, 32.5), (15, 32.5)); txt(a, 15.8, 32.7, '$V_{ref}$', ha='left', fs=10); L((5, 30), (3, 30), (3, 40), (17, 40)); L((15, 40), (15, 46), (45, 46), (45, 40), (49, 40)); dot(a, 15, 40, ACC); txt(a, 38, 43.4, '$V_x$', ACC); txt(a, 90, 40, '$V_x$', ACC); L((85, 40), (88, 40)); out(fig, 'p6-37-hucre', False)
    b = 200e-6/.2**2; C = 20e-15; print('Vov', .2, 'gmR', np.sqrt(b*200e-6)*2e3, 'kucuk isaret GHz', np.sqrt(3)/2/np.pi/2e3/C/1e9)
    for Vo in (.25, .2, .15, .1): b1 = 200e-6/Vo**2; print('Vov', Vo, 'kazanc', .4/Vo, [round(v, 4) for v in np.array(halka(200e-6, 2e3, C, b1))*[1e-9, 1]] if Vo <= .2 else '-')
    b = 200e-6/.15**2; k = np.linspace(.5, 2, 13); A = np.array([halka(200e-6, 2e3/v, C, b) if .4/v/.15 > 2.02 else (np.nan, 0) for v in k]); B = np.array([halka(200e-6*v, 2e3/v, C, b) if .4/.15/np.sqrt(v) > 2.02 else (np.nan, 0) for v in k])
    for v, p, q in zip(k, A, B): print(round(v, 3), 'Ib sabit', p[0]/1e9, p[1], '| Ib R sabit', q[0]/1e9, q[1])
    fig, ax = plt.subplots(1, 2, figsize=(9.2, 3.7))
    for D, c, l in ((A, GR, T('$I_b$ sabit', '$I_b$ fixed')), (B, COB, T('$I_bR$ sabit (eşlenik)', '$I_bR$ fixed (replica)'))): ax[0].plot(k, D[:, 0]/1e9, 'o-', color=c, lw=2, ms=4, label=l); ax[1].plot(k, D[:, 1]*1e3, 'o-', color=c, lw=2, ms=4)
    ax[0].set_ylabel(T('frekans (GHz)', 'frequency (GHz)')); ax[1].set_ylabel(T('diferansiyel genlik (mV)', 'differential amplitude (mV)')); ax[0].legend(frameon=False); [q.set_xlabel(T('1/R (2 kΩ değerine göre)', '1/R (relative to 2 kΩ)')) for q in ax]; ax[1].set_ylim(0, 500); fmt(*ax); out(fig, 'p6-37-salinim')
