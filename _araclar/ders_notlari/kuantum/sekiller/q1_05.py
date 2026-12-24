"""Q1-05 şekilleri: laboratuvar çerçevesinde sarmal, döner çerçeve, dönen dalga yaklaşımının hatası. Yardımcı: suruculu()."""
from q1_04 import *


def suruculu(w0, Om, w, T_, n=8000, psi=(0, 1), faz=0.):
    """H = w0/2 sz + Om cos(wt+faz) sx (yaklaşımsız, birim: rad/s, hbar=1); küçük adımlarda üstel çarpım."""
    t = np.linspace(0, T_, n + 1); h = t[1]; p = np.array(psi, complex); o = [p]
    for k in range(n):
        x = Om*np.cos(w*(t[k] + h/2) + faz); e = np.hypot(w0/2, x); c, s = np.cos(e*h), np.sin(e*h)/e; p = np.array([(c - 1j*s*w0/2)*p[0] - 1j*s*x*p[1], -1j*s*x*p[0] + (c + 1j*s*w0/2)*p[1]]); o.append(p)
    return t, np.array(o)


if __name__ == '__main__':
    w0 = 2*np.pi; fig, ax = plt.subplots(1, 2, figsize=(9.6, 4.6)); Om = w0/12; t, p = suruculu(w0, Om, w0, np.pi/Om, 4000)
    q = p*np.stack([np.exp(1j*w0*t/2), np.exp(-1j*w0*t/2)], -1); q = np.c_[-1j*np.sin(Om*t/2), np.cos(Om*t/2)]; P = q*np.stack([np.exp(-1j*w0*t/2), np.exp(1j*w0*t/2)], -1)
    for a, r, l in zip(ax, (bloch(q), bloch(P)), (T('döner çerçeve', 'rotating frame'), T('laboratuvar çerçevesi', 'laboratory frame'))): kure(a); yol(a, r, color=COB, lw=2 if a is ax[1] else 2.8); X, Y, _ = pr(np.array([r[0], r[-1]])); a.plot(X, Y, 'o', color=ACC, ms=7); a.set_title(l, fontsize=12.5)
    ok(ax[0], np.array([1., 0, 0]), ACC); X, Y, _ = pr(np.array([1.0, -.42, 0])); txt(ax[0], X, Y, r'$\Omega$', ACC, 15); out(fig, 'q1-05-sarmal')
    fig, ax = plt.subplots(1, 2, figsize=(10, 3.8), sharey=True)
    for a, o in zip(ax, (.02, .25)):
        Om = o*w0; t, p = suruculu(w0, Om, w0, 4*np.pi/Om, 20000); e = abs(p[:, 0])**2; y = np.sin(Om*t/2)**2; x = Om*t/np.pi; a.plot(x, e, color=COB, lw=1.7, label=T('tam çözüm', 'full solution')); a.plot(x, y, color=ACC, lw=1.6, ls='--', label=T('yaklaşık', 'approximate')); a.set_title(rf'$\Omega/\omega_0$ = {dec(o)}', fontsize=12); a.margins(x=0); a.set_xlabel(r'$\Omega t/\pi$'); print(o, 'en büyük fark', abs(e - y).max(), 'pi anında', e[np.argmin(abs(x - 1))])
    ax[0].set_ylim(0, 1.22); ax[0].legend(frameon=False, ncol=2, loc='upper center', fontsize=10.5); ax[0].set_ylabel(T('uyarılmış durum olasılığı', 'excited-state probability')); fmt(*ax); out(fig, 'q1-05-yaklasim')
    for f0, tp in ((5e9, 20e-9), (5e9, 5e-9), (5e9, 1e-9)): O = .5/tp; print(f'pi {tp*1e9} ns: Omega/2pi {O/1e6} MHz, tur {f0*tp}, Bloch-Siegert {O**2/4/f0/1e3} kHz')
    print('%1 genlik hatası', np.sin(np.pi*.01/2)**2, '%5', np.sin(np.pi*.05/2)**2, '1 dB', 1-np.sin(np.pi/2*10**(.05))**2,'0.1 dB',1-np.sin(np.pi/2*10**(.005))**2)
