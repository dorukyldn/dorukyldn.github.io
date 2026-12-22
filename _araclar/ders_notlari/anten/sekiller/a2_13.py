"""A2-13 şekilleri: halka antenin direnci (formüller ve moment yöntemi) ve örüntünün çevreyle dönmesi."""
from ortak import *
from mom import Tel, C0
F0 = 3e8; l = C0/F0


def halka(C, a=1e-4, n=40): R = C*l/2/np.pi; q = np.linspace(0, 2*np.pi, n + 1); t = Tel([(np.c_[R*np.cos(q), R*np.sin(q), 0*q], [1]*n, a*l)]); return t, t.dugum((R, 0, 0))


if __name__ == '__main__':
    fig = plt.figure(figsize=(10, 4)); b = fig.add_subplot(121); c = fig.add_subplot(122, projection='polar'); C = np.r_[.05, np.arange(.1, 2.01, .05)]; Z = np.array([(lambda t: t[0].Zg(F0, t[1]))(halka(q)) for q in C]); b.semilogy(C, Z.real, color=COB, lw=2.3, label=T('sayısal', 'numerical')); b.semilogy(C, 20*np.pi**2*C**4, color=GR, lw=1.5, ls='--', label=r'$20\pi^2(C/\lambda)^4$'); b.semilogy(C, 60*np.pi**2*C, color=ACC, lw=1.5, ls='--', label=r'$60\pi^2(C/\lambda)$')
    b.set_ylim(1e-3, 3e4); b.set_xlabel(T('çevre / λ', 'circumference / λ')); b.set_ylabel(T('giriş direnci (Ω)', 'input resistance (Ω)')); b.legend(frameon=False, fontsize=10, loc='lower right'); fmt(b); th = np.radians(np.arange(0, 361, 2.))
    for q, k in ((.1, COB), (.5, GR), (1, ACC)): t, i = halka(q); I = t.coz(F0, i); D, _ = t.yon(F0, I, np.where(th > np.pi, 2*np.pi - th, th), np.where(th > np.pi, np.pi, 0.)); D = 10*np.log10(D + 1e-9); print(q, 'eksen', D[0], 'düzlem', D[45]); c.plot(th, np.maximum(D, -15) + 15, color=k, lw=2, label=(f'{q:g}λ'.replace('.', ',') if LANG == 'tr' else f'{q:g}λ'))
    c.set_theta_zero_location('N'); c.set_theta_direction(-1); c.set_rlim(0, 20); c.set_rticks([5, 15]); c.set_yticklabels(['−10', '0 dB'], fontsize=8.5); c.tick_params(labelsize=9); c.set_xticks(np.radians(range(0, 360, 45))); c.legend(frameon=False, fontsize=9.5, title=T('çevre', 'circumference'), loc='center left', bbox_to_anchor=(1.1, .5)); out(fig, 'a2-13-halka')
