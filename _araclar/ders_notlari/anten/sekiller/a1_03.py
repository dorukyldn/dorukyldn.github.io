"""A1-03 şekilleri: Yagi-Uda ile log-periyodik besleme farkı, parabol, köşe yansıtıcının yönlülüğü, log-periyodik eleman sayısı."""
from ortak import *


def kose(al, s, m=181, n=361):
    """al derecelik köşeye (180/al tam sayı) s·lambda uzaktaki yarım dalga dipolün görüntü yöntemiyle yönlülüğü."""
    N = round(180/al); th = np.linspace(1e-6, np.pi - 1e-6, m); ph = np.linspace(-np.radians(al)/2, np.radians(al)/2, n); TH, PH = np.meshgrid(th, ph, indexing='ij')
    F = np.cos(np.pi/2*np.cos(TH))/np.sin(TH); A = sum((-1)**k*np.exp(2j*np.pi*s*np.sin(TH)*np.cos(PH - np.pi*k/N)) for k in range(2*N)); U = abs(F*A)**2
    return 4*np.pi*U.max()/np.trapezoid(np.trapezoid(U*np.sin(TH), ph, axis=1), th), 4*np.pi*U[m//2, n//2]/np.trapezoid(np.trapezoid(U*np.sin(TH), ph, axis=1), th)


def eleman(B, tau): return 1 + np.log(B)/np.log(1/tau)


if __name__ == '__main__':
    fig, a = canvas(10.4, 4.6, 130, 57.5)
    txt(a, 25, 54, 'Yagi-Uda', fs=11.5); txt(a, 71, 54, T('log-periyodik', 'log-periodic'), fs=11.5); txt(a, 111, 54, T('parabolik yansıtıcı', 'parabolic reflector'), fs=11.5); y0 = 28
    a.plot([8, 44], [y0, y0], color=GR, lw=1); a.plot([8, 8], [y0 - 17, y0 + 17], color=BK, lw=3)
    for k, h in ((18, 15), ): a.plot([k, k], [y0 + 1.2, y0 + h], color=ACC, lw=3); a.plot([k, k], [y0 - h, y0 - 1.2], color=ACC, lw=3)
    for k, h in ((27, 13), (35, 12.6), (43, 12.2)): a.plot([k, k], [y0 - h, y0 + h], color=COB, lw=3)
    txt(a, 8, 7.5, T('yansıtıcı', 'reflector'), fs=9.5); txt(a, 19.5, 47, T('beslenen', 'driven'), ACC, 9.5); txt(a, 35, 7.5, T('yönlendiriciler', 'directors'), COB, 9.5); arr(a, (46, y0), (53, y0), c=GR)
    x, L = 90., 34.; tau = .8; xs = [x]; Ls = [L]; xa = 60.
    xs = [xa + 30*tau**k for k in range(6)]; Ls = [17*tau**k for k in range(6)]
    for k, (q, h) in enumerate(zip(xs, Ls)): s = (-1)**k; a.plot([q, q], [y0 + .9, y0 + h], color=ACC, lw=2.4); a.plot([q, q], [y0 - h, y0 - .9], color=ACC, lw=2.4)
    for k in range(5): a.plot([xs[k], xs[k + 1]], [y0 + .9, y0 - .9], color=BK, lw=1.1); a.plot([xs[k], xs[k + 1]], [y0 - .9, y0 + .9], color=BK, lw=1.1)
    a.plot([xa, xs[0] + 2], [y0, y0 + 17*(32/30)], color=GR, lw=1, ls='--'); a.plot([xa, xs[0] + 2], [y0, y0 - 17*(32/30)], color=GR, lw=1, ls='--'); arr(a, (62, y0), (55.5, y0), c=GR); txt(a, 74, 7.5, r'$L_{n+1}/L_n=R_{n+1}/R_n=1/\tau$', fs=10.5)
    u = np.linspace(-17, 17, 80); f = 14.; a.plot(100 + u**2/(4*f), y0 + u, color=BK, lw=3); a.plot([100 + f], [y0], 'o', color=ACC, ms=7); txt(a, 100 + f, y0 - 3.6, T('odak', 'focus'), ACC, 9.5)
    for h in (-14, -7, 7, 14): a.plot([100 + f, 100 + h*h/4/f], [y0, y0 + h], color=ACC, lw=1.2); arr(a, (100 + h*h/4/f, y0 + h), (128, y0 + h), c=COB, lw=1.2)
    txt(a, 113, 7.5, T('eşit yol, eşit faz', 'equal path, equal phase'), COB, 9.5); out(fig, 'a1-03-antenler', False)
    s = np.linspace(.1, .9, 50); fig, ax = plt.subplots(1, 2, figsize=(10, 3.9))
    for al, c, n in ((180, BK, T('düzlem', 'plane')), (90, COB, T('90° köşe', '90° corner')), (60, ACC, T('60° köşe', '60° corner'))): ax[0].plot(s, [10*np.log10(max(kose(al, v)[1], 1e-3)) for v in s], color=c, lw=2.1, label=n); print(al, [(v, round(float(10*np.log10(kose(al, v)[1])), 2)) for v in (.1, .25, .35, .5, .75)])
    ax[0].axhline(2.15, color=GR, ls='--', lw=1.2); ax[0].text(.9, 2.35, T('yalnız dipol 2,15 dB', 'dipole alone 2.15 dB'), fontsize=9, color=GR, ha='right'); ax[0].set_ylim(0, 17.5); ax[0].set_xlabel(T('dipolün uzaklığı / λ', 'dipole distance / λ')); ax[0].set_ylabel(T('eksendeki yönlülük (dB)', 'directivity on axis (dB)')); ax[0].legend(frameon=False, fontsize=9.5, ncol=3, loc='upper left')
    t = np.linspace(.75, .96, 100)
    for B, c in ((2, COB), (3, BK), (10, ACC)): ax[1].plot(t, eleman(B, t), color=c, lw=2.1, label=f'1:{B}'); print(B, [(v, round(float(eleman(B, v)), 1)) for v in (.8, .85, .9, .95)])
    ax[1].set_ylim(0, 50); ax[1].set_xlabel('τ'); ax[1].set_ylabel(T('en az eleman sayısı', 'minimum number of elements')); ax[1].legend(frameon=False, fontsize=9.5, title=T('bant oranı', 'bandwidth ratio')); fmt(*ax); out(fig, 'a1-03-hesap')
    l = .3/35; print('16x16', l*1e3, 'aralık/lambda', .1/16/l, 'D dB', 10*np.log10(4*np.pi*.01/l**2)); g = lambda D, l, e=.6: 10*np.log10(e*(np.pi*D/l)**2)
    print('0,6 m 12 GHz', g(.6, .025), '3 m', g(3, .025), '500 m 1,42 GHz', g(500, .2111)); print('25 dB 10 GHz çap cm', 100*.03/np.pi*(10**2.5/.6)**.5, 'GSM %', 70/925*100, 100/925*100, 'yama %', 95/1807.5*100)
