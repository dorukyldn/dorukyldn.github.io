"""Q2-21 şekli: eş eksenli hattın empedansı ve iletken kaybı."""
from q2_20 import *
mu0 = 4e-7*np.pi; e0_ = 8.8541878e-12

if __name__ == '__main__':
    r = np.linspace(1.15, 12, 600); fig, ax = plt.subplots(1, 2, figsize=(10, 3.9)); Z = np.sqrt(mu0/e0_)/2/np.pi*np.log(r); a = ax[0]
    for er, c, n in ((1, COB, T('boşluk', 'vacuum')), (2.1, ACC, 'PTFE')): a.plot(r, Z/np.sqrt(er), color=c, lw=2.6, label=n); x = np.exp(50*np.sqrt(er)*2*np.pi/np.sqrt(mu0/e0_)); print(n, '50 ohm D/d', x, 'c pF/m', 2*np.pi*e0_*er/np.log(x)*1e12, 'l uH/m', mu0/2/np.pi*np.log(x)*1e6, 'v/c', 1/np.sqrt(er))
    a.axhline(50, color=GR, lw=1.2, ls='--'); a.legend(frameon=False); a.set_xlabel('D/d'); a.set_ylabel(T('empedans (Ω)', 'impedance (Ω)')); a.set_ylim(0, 150)
    k = (1 + r)/np.log(r); i = k.argmin(); ax[1].plot(r, k/k.min(), color=COB, lw=2.6); ax[1].plot(r[i], 1, 'o', color=ACC, ms=8); ax[1].set_xlabel('D/d'); ax[1].set_ylabel(T('iletken kaybı (bağıl)', 'conductor loss (relative)')); ax[1].set_ylim(.9, 2.2); fmt(*ax); out(fig, 'q2-21-koaks'); print('en az kayıp D/d', r[i], 'Z hava', Z[i], 'PTFE', Z[i]/np.sqrt(2.1), '50 ohm PTFE kayıp', np.interp(3.35, r, k)/k.min())
    for D, d in ((.66e-3, .2e-3), (2.98e-3, .92e-3)): print(D, 'TE11 GHz', c0/np.sqrt(2.1)/np.pi/((D + d)/2)/1e9)
    b = .5; x = np.linspace(0, 1, 5); print('duran dalga V/I', 50/np.tan(np.pi*np.array([.05, .125, .25, .45])))
