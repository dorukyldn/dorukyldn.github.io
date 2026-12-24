"""T6-41 şekilleri: 20 yıla uzatma; geri sıçrama eğrisi; kapı parmağında sönüm."""
from t6_40 import *


def uc(l, Rk=1.5, L=.4, C=1e-15, f=2e9):
    """Uçtan beslenen l µm kapının açık ucundaki bağıl gerilim."""
    g = np.sqrt(1j*2*np.pi*f*Rk/L*C); return 1/np.abs(np.cosh(g*l))


if __name__ == '__main__':
    y = 20*365.25*86400; print('20 yil s', y); fig, ax = plt.subplots(1, 2, figsize=(9.8, 3.9)); a = ax[0]; t = np.logspace(1, 9.2, 100)
    lo = lambda q: 3*np.log10(q)/5; pw = lambda q: 3*(q/1e5)**.2
    m = np.logspace(1, 5, 9); a.semilogx(t, lo(t), color=COB, lw=2.3, label=T('logaritmik', 'logarithmic')); a.semilogx(t, pw(t), color=ACC, lw=2.3, label=T('üs yasası', 'power law')); a.plot(m, lo(m), 'o', color=COB, ms=5); a.axhline(10, color=GR, ls='--'); a.axvline(y, color=GR, ls=':'); txt(a, y*.6, .9, T('20 yıl', '20 years'), BK, 10, ha='right'); print('20y', lo(y), pw(y), 'carpan', pw(y)/3, 'izin', 10/(pw(y)/3))
    a.set_ylim(0, 20); a.legend(frameon=False, loc='upper left'); a.set_xlabel(T('zaman (s)', 'time (s)')); a.set_ylabel(T('akım kaybı (%)', 'current loss (%)'))
    a = ax[1]; BV, b, n = 65, 10, 4; V = np.linspace(0, 64.6, 300); I1 = 1e-3*(1/(1 - (V/BV)**n)); k = I1 < .05; a.plot(V[k], I1[k], color=COB, lw=2.3); Vt = V[k][-1]; Vh = BV*(1 - b/(b + 1))**(1/n); print('tut', Vh, 'tet', Vt, [(q, round(65*(1/(q + 1))**.25, 1)) for q in (2, 5, 10, 30)])
    s = np.linspace(0, 1, 60); a.plot(Vt + (Vh - Vt)*s, .05 + .25*s, color=ACC, lw=2.3, ls='--'); i = np.linspace(.3, 1, 30); a.plot(Vh + (i - .3)*12, i, color=ACC, lw=2.3); a.axvline(28, color=GR, ls=':'); txt(a, 26.5, .75, '28 V', BK, 10, ha='right'); a.set_xlim(0, 72); a.set_ylim(0, 1.05); a.set_xlabel(T('savak gerilimi (V)', 'drain voltage (V)')); a.set_ylabel(T('akım (bağıl)', 'current (relative)')); fmt(*ax); out(fig, 't6-41-guven')
    fig, a = plt.subplots(figsize=(7.8, 3.6)); x = np.linspace(0, 500, 600); g = lambda l, z: np.abs(np.cosh(np.sqrt(1j*2*np.pi*2e9*1.5/.4*1e-15)*(l - z))/np.cosh(np.sqrt(1j*2*np.pi*2e9*1.5/.4*1e-15)*l)); a.plot(x, g(500, x), color=COB, lw=2.3, label=T('tek uçtan', 'one end')); z = x % 100; a.plot(x, g(50, np.minimum(z, 100 - z)), color=ACC, lw=2.3, label=T('100 µm’de bir bağlantı', 'tap every 100 µm')); a.set_ylim(0, 1.15); a.legend(frameon=False, loc='center right'); a.set_xlabel(T('parmak boyunca yer (µm)', 'position along the finger (µm)')); a.set_ylabel(T('kapı gerilimi (bağıl)', 'gate voltage (relative)')); fmt(a); out(fig, 't6-41-kapi'); print('uc', uc(500), uc(250), uc(50))
    bl = lambda T1, T2, E: np.exp(E/8.617e-5*(1/(T1 + 273) - 1/(T2 + 273))); print('Black 150-200', bl(150, 200, .7), bl(150, 200, .9), '150->175', bl(150, 175, .9)); print('lambda/100 um', [(f, 3e8/f/1e9/3.4*1e4) for f in (1, 2, 3.5, 10)])
    for vs in (3, 5, 10): G = (vs - 1)/(vs + 1); print(vs, 'yansiyan %', G*G*100, 'tepe', 1 + G)
