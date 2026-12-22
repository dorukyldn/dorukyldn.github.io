"""P2-16 şekilleri: saat çarpıcı blok şeması ve N'nin döngü bandına, çıkış fazına etkisi (Tip I, K/2pi = 1 MHz)."""
from ortak import *
if __name__ == '__main__':
    fig, a = canvas(9.4, 3.3, 118, 40); summ(a, 18, 28, t='x'); arr(a, (3, 28), (15.6, 28)); txt(a, 6, 32, r'$\omega_{in}$', fs=12, c=ACC); arr(a, (20.4, 28), (34, 28)); txt(a, 27, 31.5, '$V_e$'); box(a, 43, 28, 18, 11, T('süzgeç', 'filter')); arr(a, (52, 28), (66, 28)); txt(a, 59, 31.5, '$V_c$'); box(a, 74, 28, 16, 11, 'VCO'); arr(a, (82, 28), (112, 28)); txt(a, 103, 32, r'$\omega_{out}=N\omega_{in}$', fs=12, c=ACC)
    dot(a, 93, 28); arr(a, (93, 28), (93, 9), (69, 9)); box(a, 59, 9, 20, 11, r'$\div N$', c=COB, fs=14); arr(a, (49, 9), (18, 9), (18, 25.6)); txt(a, 32, 12.5, r'$\omega_{out}/N$', fs=12, c=COB); out(fig, 'p2-16-blok')
    t = np.linspace(0, 8, 600); fig, ax = plt.subplots(1, 2, figsize=(10, 3.8)); f = np.logspace(-2, 2, 400)
    for N, c in ((1, GR), (4, COB), (16, ACC)): ax[0].plot(t, N*(1 - np.exp(-2*np.pi*t/N)), color=c, lw=2.2, label=f'$N={N}$'); ax[1].semilogx(f, 20*np.log10(N/np.abs(1 + 1j*f*N)), color=c, lw=2.2); print(N, 'tau µs', N/2/np.pi, 'dB', 20*np.log10(N))
    ax[0].set_xlabel(T('zaman (µs)', 'time (µs)')); ax[0].set_ylabel(T('çıkış fazı (°)', 'output phase (°)')); ax[0].legend(frameon=False); ax[1].set_xlabel(T('frekans (MHz)', 'frequency (MHz)')); ax[1].set_ylabel(r'$|\phi_{out}/\phi_{in}|$ (dB)'); ax[1].set_yticks([-40, -20, 0, 12, 24]); fmt(*ax); out(fig, 'p2-16-n')
