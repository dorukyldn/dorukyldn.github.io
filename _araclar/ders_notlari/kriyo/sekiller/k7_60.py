from k6_59 import *
q0 = 1.602176634e-19


def ut(T_): return kb*np.sqrt(T_**2 + 0)/q0


def ss_etkin(T_, ts=95.): return 1.05*np.log(10)*kb*(T_**4 + ts**4)**.25/q0*1e3   # mV/ondalık; bant kuyruğu tabanı


def idv(vg, vt, ss, k, th): n = ss/1e3/np.log(10); v = 2*n*np.log1p(np.exp((vg - vt)/(2*n))); return k*v**2/(1 + th*v) + 1e-13


if __name__ == '__main__':
    vg = np.linspace(-.2, 1, 500); fig, a = plt.subplots(figsize=(8, 4.3)); cur = {}
    for l, vt, tt, k, th, c, ls in (('300 K', .30, 300, 2.6e-3, 1.6, ACC, '-'), (T('5,5 K', '5.5 K'), .42, 5.5, 5.2e-3, 2.9, COB, '-'), (T('5,5 K, arka kapı +1,5 V', '5.5 K, back gate +1.5 V'), .30, 5.5, 5.2e-3, 2.9, MOR, '--')): y = idv(vg, vt, ss_etkin(tt), k, th); cur[l] = y; a.semilogy(vg, y*1e3, color=c, ls=ls, lw=2.4, label=l); print(l, 'SS', ss_etkin(tt), 'Ioff', np.interp(0, vg, y), 'Ion(1V)', y[-1], 'Vt+0.5', np.interp(vt + .5, vg, y))
    fmt(a); a.set_ylim(1e-9, 3); a.set_yticks([1e-8, 1e-6, 1e-4, 1e-2, 1]); a.set_yticklabels(['10⁻⁸', '10⁻⁶', '10⁻⁴', '10⁻²', '1']); a.set_xlabel(T('kapı gerilimi (V)', 'gate voltage (V)')); a.set_ylabel(T('akım (mA/µm)', 'current (mA/µm)')); a.legend(frameon=False, fontsize=10.5, loc='lower right'); out(fig, 'k7-60-egri')
    t = np.linspace(4, 300, 300); fig, a = plt.subplots(figsize=(8, 3.9)); a.plot(t, ss_etkin(t), color=COB, lw=2.4, label=T('tuzak ve bant kuyruğu ile', 'with traps and band tails')); a.plot(t, np.log(10)*kb*t/q0*1e3, color=GR, lw=1.5, ls='--', label=T('ideal: $\\ln10\\,kT/q$', 'ideal: $\\ln10\\,kT/q$')); fmt(a); a.set_ylim(0, 70); a.set_xlabel(T('sıcaklık (K)', 'temperature (K)')); a.set_ylabel(T('eşik altı eğim (mV/ondalık)', 'subthreshold slope (mV/decade)')); a.legend(frameon=False, fontsize=10.5); out(fig, 'k7-60-egim'); print('ideal 5.5', np.log(10)*kb*5.5/q0*1e3)
