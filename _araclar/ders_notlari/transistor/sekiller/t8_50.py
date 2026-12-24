"""T8-50 şekilleri: çip üstü hattın yükü dönüştürmesi; hat boyunca duran dalga."""
from t7_49 import *
EGA = (12.9 + 1)/2


def zin(zl, bl, z0=50.):
    t = np.tan(bl); return z0*(zl + 1j*z0*t)/(z0 + 1j*zl*t)


def lam(f, e=EGA):
    """dalga boyu (µm)"""
    return 2.998e14/f/np.sqrt(e)


if __name__ == '__main__':
    f = np.linspace(1, 110, 300)*1e9; fig, a = plt.subplots(figsize=(7.8, 3.8)); z = zin(10, 2*np.pi*500/lam(f)); a.plot(f/1e9, z.real, color=COB, lw=2.3, label=T('direnç', 'resistance')); a.plot(f/1e9, z.imag, color=ACC, lw=2.3, label=T('reaktans', 'reactance')); a.axhline(10, color=GR, ls='--'); a.set_ylim(-140, 280); a.legend(frameon=False, loc='upper left'); a.set_xlabel(T('frekans (GHz)', 'frequency (GHz)')); a.set_ylabel(T('görülen empedans (Ω)', 'impedance seen (Ω)')); fmt(a); out(fig, 't8-50-hat')
    for q in (2, 5, 10, 28, 60): print(q, 'lambda um', lam(q*1e9), 'lambda/20', lam(q*1e9)/20, '500um derece', 360*500/lam(q*1e9), 'Z', np.round(zin(10, 2*np.pi*500/lam(q*1e9)), 1))
    x = np.linspace(-1, 0, 400); fig, a = plt.subplots(figsize=(7.8, 3.6))
    for G, c, l in ((0, BK, 'Γ = 0'), (1/3, MOR, 'Γ = 1/3'), (1, COB, 'Γ = 1'), (-1, ACC, 'Γ = −1')): a.plot(x, np.abs(1 + G*np.exp(4j*np.pi*x)), color=c, lw=2.2, label=l.replace('1/3', dec(.33)))
    a.set_ylim(0, 2.9); a.legend(frameon=False, ncol=4, loc='upper center'); a.set_xlabel(T('yüke uzaklık (dalga boyu)', 'distance to the load (wavelengths)')); a.set_ylabel(T('gerilim (bağıl)', 'voltage (relative)')); fmt(a); out(fig, 't8-50-duran'); print('10 ohm Gamma', (10 - 50)/(60), 'guc', 1 - (40/60)**2)
