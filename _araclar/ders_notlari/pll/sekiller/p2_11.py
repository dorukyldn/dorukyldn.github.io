"""P2-11 şekilleri: birinci derece döngünün faz düzlemi (dphi/dt - phi), kararlı/kararsız sıfırlar, başlangıç fazına göre kilitlenme ve sınırın hemen üstü."""
from ortak import *
KF = 50.                      # K/2pi, MHz; zaman µs


def go(d, p0, T_=.3, n=6000):
    """dphi/dt = 2pi (d - KF sin phi); başlangıçlar vektör, radyan."""
    h = T_/n; p = np.array(p0, float); Y = np.zeros((n, len(p))); f = lambda p: 2*np.pi*(d - KF*np.sin(p))
    for i in range(n): Y[i] = p; a = f(p); b = f(p + h/2*a); c = f(p + h/2*b); e = f(p + h*c); p = p + h/6*(a + 2*b + 2*c + e)
    return np.arange(n)*h, Y


if __name__ == '__main__':
    x = np.linspace(-np.pi, 3*np.pi, 800); X = np.degrees(x); fig, a = plt.subplots(figsize=(8.6, 4.2))
    for r, c in ((.5, ACC), (1.02, GR)): a.plot(X, r - np.sin(x), color=c, lw=2.2, label=r'$\Delta\omega_0/K=$' + dec(r))
    a.axhline(0, color=BK, lw=.9)
    for k in (0, 360): a.plot(30 + k, 0, 'o', color=COB, ms=10, zorder=5); a.plot(150 + k, 0, 'o', mfc='none', mec=COB, mew=2, ms=10, zorder=5); a.text(30 + k, -.33, r'$N_1$', ha='center', fontsize=12); a.text(150 + k, -.33, r'$N_2$', ha='center', fontsize=12)
    for s, e in ((-150, -80), (-20, 14), (125, 60), (180, 240), (330, 374), (485, 420)): a.annotate('', (e, 0), (s, 0), arrowprops=dict(arrowstyle='-|>', color=COB, lw=2.2))
    a.set_xticks(range(-180, 541, 90)); a.set_xlabel(r'$\phi_e$ (°)'); a.set_ylabel(r'$\dot\phi_e/K$'); a.legend(frameon=False, loc='upper right', ncol=2, bbox_to_anchor=(1, 1.13)); fmt(a); out(fig, 'p2-11-duzlem')
    S = [-150, -60, 0, 90, 149, 151, 200, 300]; t, Y = go(25, np.radians(S)); Y = np.degrees(Y); fig, a = plt.subplots(figsize=(8, 4.3))
    for i, s in enumerate(S): q = Y[-1, i]; a.plot(t*1e3, Y[:, i], color=ACC if s in (149, 151) else COB, lw=2); print('bas', s, 'son', q, 'sure ns', t[np.argmax(abs(Y[:, i] - q) < 1)]*1e3)
    for y in (30, 390): a.axhline(y, color=GR, lw=.9, ls='--')
    a.set_xlim(0, 60); a.set_yticks([-180, -90, 30, 150, 270, 390]); a.set_xlabel(T('zaman (ns)', 'time (ns)')); a.set_ylabel(r'$\phi_e$ (°)'); fmt(a); out(fig, 'p2-11-baslangic')
    t, _ = go(49, [0]); fig, a = plt.subplots(figsize=(8, 3.6))
    for d, c in ((49, COB), (51, ACC)): t, Y = go(d, [0], .35); a.plot(t*1e3, .5*np.sin(Y[:, 0]), color=c, lw=2, label=f'{d} MHz'); print(d, 'son', Y[-1, 0]/2/np.pi)
    a.set_xlabel(T('zaman (ns)', 'time (ns)')); a.set_ylabel(r'$V_c$ (V)'); a.legend(frameon=False, loc='lower left'); fmt(a); out(fig, 'p2-11-sinir'); w = np.sqrt(51**2 - 50**2); print('kayma MHz', w, 'periyot ns', 1e3/w, 'ort sapma', 51 - w)
    for d in (50.1, 51, 55, 60, 100): w = np.sqrt(d*d - 2500); print(d, w, d - w)
