"""T8-51 şekilleri: mikroşerit ve eş düzlemli hattın empedansı; iki kapıda dalgalar."""
from t8_50 import *


def agm(a, b):
    for _ in range(30): a, b = (a + b)/2, np.sqrt(a*b)
    return a


def KK(k):
    """K(k)/K(k')"""
    return agm(1., k)/agm(1., np.sqrt(1 - k*k))


def cpw(W, G, er):
    k = W/(W + 2*G); e = (er + 1)/2; return 30*np.pi/np.sqrt(e)/KK(k), e


def mikro(W, h, er):
    """Hammerstad; W/h için (Z0, eeff)"""
    u = W/h; e = (er + 1)/2 + (er - 1)/2*((1 + 12/u)**-.5 + (.04*(1 - u)**2 if u < 1 else 0)); return (60/np.sqrt(e)*np.log(8/u + u/4) if u < 1 else 120*np.pi/np.sqrt(e)/(u + 1.393 + .667*np.log(u + 1.444))), e


if __name__ == '__main__':
    fig, ax = plt.subplots(1, 2, figsize=(9.8, 3.8)); u = np.linspace(.1, 4, 100); k = np.linspace(.1, .9, 100)
    for er, c, n in ((3.9, MOR, 'SiO₂'), (9.7, COB, 'SiC'), (12.9, ACC, 'GaAs')):
        ax[0].plot(u, [mikro(q, 1, er)[0] for q in u], color=c, lw=2.3, label=n); w = brentq(lambda q: mikro(q, 1, er)[0] - 50, .05, 5); print(n, 'mikroserit 50 W/h', w, mikro(w, 1, er)[1])
        if er > 5: ax[1].plot(k, [cpw(q, (1 - q)/2, er)[0] for q in k], color=c, lw=2.3, label=n); q = brentq(lambda q: cpw(q, (1 - q)/2, er)[0] - 50, .05, .95); print(n, 'cpw 50 k', q, 'W=50 icin G', 50*(1/q - 1)/2)
    for a in ax: a.axhline(50, color=GR, ls='--'); a.set_ylim(0, 160); a.legend(frameon=False)
    ax[0].set_title(T('mikroşerit', 'microstrip'), fontsize=11); ax[1].set_title(T('eş düzlemli hat', 'coplanar line'), fontsize=11); ax[0].set_xlabel(T('en / yükseklik', 'width / height')); ax[1].set_xlabel(T('en / (en + iki boşluk)', 'width / (width + both gaps)')); ax[0].set_ylabel('Z₀ (Ω)'); fmt(*ax); out(fig, 't8-51-empedans')
    print('yuzey dalgasi siniri GHz', [(h, 3e8/(4*h*1e-6*np.sqrt(11.9))/1e9) for h in (50, 100, 500)])
    fig, a = canvas(9, 3.2, 100, 36); a.add_patch(plt.Rectangle((34, 6), 32, 24, fc='#ffffff', ec=BK, lw=1.8)); txt(a, 50, 18, T('transistör', 'transistor'), BK, 12)
    for x, y, d, t, c in ((14, 25, 16, 'a₁', COB), (30, 11, -16, 'b₁', ACC), (86, 25, -16, 'a₂', COB), (70, 11, 16, 'b₂', ACC)): a.annotate('', (x + d, y), (x, y), arrowprops=dict(arrowstyle='-|>', color=c, lw=2)); txt(a, x + d/2, y + 5, t, c, 13)
    txt(a, 7, 18, T('kapı 1', 'port 1'), BK, 11); txt(a, 94, 18, T('kapı 2', 'port 2'), BK, 11); out(fig, 't8-51-dalga')
    gm, Cgs, Rg, Ro, Cd = .05, 1e-13, 5, 400, 3e-14
    for F in (5, 28): w = 2*np.pi*F*1e9; Zi = Rg + 1/(1j*w*Cgs); Yo = 1/Ro + 1j*w*Cd; S11 = (Zi - 50)/(Zi + 50); S22 = (1/50 - Yo)/(1/50 + Yo); v = 2/(Zi + 50)/(1j*w*Cgs); S21 = -gm*v/(Yo + 1/50); print(F, 'S11', abs(S11), np.degrees(np.angle(S11)), 'S22', abs(S22), 'S21 dB', 20*np.log10(abs(S21)), 'Gmax', 20*np.log10(abs(S21)) - 10*np.log10((1 - abs(S11)**2)*(1 - abs(S22)**2)))
