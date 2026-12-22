"""P8-61 şekilleri: sayısal süzgeç ve küçük işaret modeli; sürekli yaklaşım ile örneklenmiş döngünün faz payı."""
from ortak import *
Ts = 25e-9


def L_s(f, a, z): s = 2j*np.pi*f; return a*(s + z)/s**2
def L_z(f, a, z, g=1): Z = np.exp(2j*np.pi*f*Ts); d = 1 - 1/Z; return (a*Ts + a*z*Ts*Ts/d)*Z**-g/d


def pay(oran, g=1, L=None):
    a = 2*np.pi/Ts/oran; f = np.linspace(1e3, .499/Ts, 200000); v = L_z(f, a, a/10, g) if L is None else L(f, a, a/10); i = np.where(abs(v) > 1)[0][-1]; return np.degrees(np.angle(v[i])) % 360 - 180


if __name__ == '__main__':
    fig, a = canvas(9.4, 4.2, 122, 54); A = lambda *p, c=BK, ok=True: arr(a, *p, c=c, ok=ok); A((2, 32), (9.6, 32)); txt(a, 4, 35, r'$\varphi_R$'); summ(a, 12, 32); A((14.4, 32), (20, 32)); box(a, 27, 32, 14, 9, '$K_{TDC}$'); A((34, 32), (44, 32), ok=False); txt(a, 38.6, 35, '$D_{TDC}$'); dot(a, 44, 32)
    A((44, 32), (44, 43), (49, 43)); A((44, 32), (44, 23), (47, 23)); box(a, 60, 43, 22, 8, '$K_P$', COB); box(a, 60, 23, 26, 9, r'$K_I\,/\,(1-z^{-1})$', COB); A((71, 43), (80, 43), (80, 34.4)); A((73, 23), (80, 23), (80, 29.6)); summ(a, 80, 32); A((82.4, 32), (90, 32)); txt(a, 86, 35, '$D_F$'); box(a, 99, 32, 18, 9, '$K_{DCO}\\,/\\,s$'); A((108, 32), (120, 32)); txt(a, 115, 35, r'$\varphi_{%s}$' % T('çıkış', 'out')); dot(a, 113, 32); A((113, 32), (113, 8), (70, 8)); box(a, 62, 8, 16, 8, '1 / N'); A((54, 8), (12, 8), (12, 29.6)); txt(a, 15.5, 27, '−'); out(fig, 'p8-61-model', False)
    r = np.linspace(8, 100, 47); fig, ax = plt.subplots(figsize=(7.4, 3.8))
    for v, c, n in (([pay(x, L=L_s) for x in r], GR, T('sürekli yaklaşım', 'continuous approximation')), ([pay(x) for x in r], COB, T('örneklenmiş döngü', 'sampled loop')), ([pay(x, 2) for x in r], ACC, T('bir çevrim ek gecikmeyle', 'with one extra cycle of delay'))): ax.plot(r, v, color=c, lw=2.2, label=n)
    ax.set_xlabel('$f_R/f_u$'); ax.set_ylabel(T('faz payı (°)', 'phase margin (°)')); ax.set_ylim(0, 95); ax.legend(frameon=False, fontsize=9.5); fmt(ax); out(fig, 'p8-61-pay')
    KT = Ts/2/np.pi/20e-12; KD = 2*np.pi*1e5; wu = 2*np.pi*1e6; KP = wu*32/KT/KD; print('KTDC', KT, 'KP', KP, 'KI', KP*wu/10*Ts, [(x, round(pay(x), 1), round(pay(x, 2), 1)) for x in (100, 40, 20, 10)])
