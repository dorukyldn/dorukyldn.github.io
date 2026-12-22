"""A6-43 şekli: sonsuz toprakta normal kip heliksin rezonansında tel boyu ve yükseklik; eksen oranının çevreye bağlılığı."""
from ortak import *
from heliks import *


def rez(al, C=.04, a=.0005, tel=.35, m=12, x=None):
    """Hatve açısı al (°); tel boyu yaklaşık `tel` seçilir, frekans rezonansa çekilir. → (tel boyu, yükseklik, R) (λ, λ, Ω)."""
    S = C*np.tan(np.radians(al)); L = np.hypot(C, S); n = max(1, round(tel/L*4)/4); T_, g = sonsuz(n, C, S, min(a, S/5), m, z0=C/m); f = lambda q: 1/T_.coz(q*C0, g)[g]/2; q0 = np.linspace(.6, 1.5, 12); Z = np.array([f(q) for q in q0]); i = np.where((Z.imag[:-1] < 0) & (Z.imag[1:] >= 0))[0][0]; l, h = q0[i], q0[i + 1]
    for _ in range(9): q = (l + h)/2; z = f(q); l, h = (q, h) if z.imag < 0 else (l, q)
    return (n*L + C/m)*q, (n*S + C/m)*q, z.real, C*q, S*q


if __name__ == '__main__':
    A = np.array([4, 6, 8, 11, 14, 20, 28, 38, 50]); R = np.array([rez(q) for q in A]); print(np.c_[A, R].round(3)); print('tek tel', .25)
    for C in (.02, .06): print('C', C, [np.round(rez(q, C, a=.0005*C/.04), 3)[:3] for q in (8, 14, 28)])
    fig, ax = plt.subplots(1, 2, figsize=(10.4, 3.7)); a = ax[0]; a.plot(A, R[:, 0], 'o-', color=COB, lw=2.3, ms=5, label=T('tel boyu', 'wire length')); a.plot(A, R[:, 1], 'o-', color=ACC, lw=2.3, ms=5, label=T('yükseklik', 'height')); a.axhline(.25, color=GR, lw=1.2, ls='--'); txt(a, 13, .228, T('ders kitabı: λ/4', 'textbook: λ/4'), GR, fs=10); a.set_ylim(0, .5); a.set_xlabel(T('hatve açısı (°)', 'pitch angle (°)')); a.set_ylabel(T('rezonansta boy (λ)', 'length at resonance (λ)')); a.legend(frameon=False, fontsize=10, loc='upper right', ncol=2)
    b = ax[1]; C = np.linspace(.03, .3, 200)
    for S, c in ((.01, COB), (.02, ACC)): r = 2*S/C**2; b.plot(C, abs(20*np.log10(r)), color=c, lw=2.3, label=f'S = {dec(S, 2)} λ'); print('S', S, 'AR=1', np.sqrt(2*S), 'örnek .04', 20*np.log10(2*S/.0016))
    b.axhline(3, color=GR, lw=1, ls='--'); b.set_ylim(0, 25); b.set_xlabel('C / λ'); b.set_ylabel(T('eksen oranı (dB)', 'axial ratio (dB)')); b.legend(frameon=False, fontsize=10); fmt(*ax); fig.subplots_adjust(wspace=.25); out(fig, 'a6-43-normal')
    for h, i in ((.06, .5), (.06, 2/np.pi)): print('Rr', 395*h*h*i*i)
