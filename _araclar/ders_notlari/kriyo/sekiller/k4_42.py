"""K4-42 şekilleri: ısıl ve 1/f gürültü tayfı, aşma gerilimiyle göreli gürültü."""
from k4_41 import *


if __name__ == '__main__':
    gm, WL, cox, K = 50e-3, 100e-6*40e-9, 17.3e-3, 3e-25; fl = K/(WL*cox); f = np.geomspace(1e2, 1e11, 400); fig, a = plt.subplots(figsize=(8, 4.3))
    for x, c, te in ((300, ACC, 300), (4.2, COB, 4.2), (30, GR, 30)): th = 4*k*te*1/gm; a.loglog(f, np.sqrt(fl/f + th)*1e9, color=c, lw=2.3, label=dec(x) + ' K' + (T(' (öz ısınma)', ' (self-heating)') if x == 30 else '')); fc = fl/th; print(x, 'ısıl nV', np.sqrt(th)*1e9, 'köşe MHz', fc/1e6, '100 Hz oran', fl/100/th, '100Hz µV', np.sqrt(fl/100)*1e6); dot(a, fc, np.sqrt(2*th)*1e9)
    fmt(a); a.set_xticks([1e2, 1e4, 1e6, 1e8, 1e10]); a.set_xticklabels(['100 Hz', '10 kHz', '1 MHz', '100 MHz', '10 GHz']); a.set_yticks([.1, 1, 10, 100]); a.set_yticklabels([dec(v) for v in (.1, 1, 10, 100)]); a.set_ylabel(T('giriş gürültüsü (nV/√Hz)', 'input noise (nV/√Hz)')); a.legend(frameon=False); out(fig, 'k4-42-tayf')
    A, lam = 1e-6*.02e-6*3, 1e-10; C = 28e-3; fig, a = plt.subplots(figsize=(7.4, 4.1)); ov = np.geomspace(.08, 1, 200)
    for x, c, N in ((300, ACC, 3e17), (10, COB, 9e18)):
        S = q*q*k*x/q*lam*N*1e6/(A*C*C*100); y = 4*S/ov**2 if 0 else S/ov**2; a.loglog(ov, y, color=c, lw=2.6 if x == 300 else 2, ls='-' if x == 300 else '--', label=f'{x} K, $N_t=' + ('3\\times10^{17}' if x == 300 else '9\\times10^{18}') + '$'); print(x, 'Svfb', S, 'V²/Hz', y[0], y[-1])
    S = q*q*k*10/q*lam*3e17*1e6/(A*C*C*100); a.loglog(ov, S/ov**2, color=GR, lw=1.8, ls=':', label='10 K, $N_t=3\\times10^{17}$'); fmt(a); a.set_xticks([.1, .2, .5, 1]); a.set_xticklabels([dec(v) for v in (.1, .2, .5, 1)]); a.set_xlabel('$V_{GS}-V_T$ (V)'); a.set_ylabel(T('$S_{ID}/I_D^2$, 100 Hz (1/Hz)', '$S_{ID}/I_D^2$, 100 Hz (1/Hz)')); a.minorticks_off(); a.legend(frameon=False); out(fig, 'k4-42-asma')
