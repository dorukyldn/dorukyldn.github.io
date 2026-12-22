"""P3-23 şekilleri: çift döngü, sayıcılı frekans algılayıcı, ölçüm hatası, FLL yardımlı yakalama. fR = 10 MHz, N = 100, fn = 20 kHz, zeta = 1."""
from ortak import *
FR, N, WN = 10e6, 100, 2*np.pi*20e3


def tri(p): return np.arcsin(np.sin(p))


def olc(r, N1, faz): """Sayım tabanlı fV/fR kestirimi, N1 bitlik pencere."""; w = 2**N1; return (np.floor(faz + r*w) - np.floor(faz))/w


def kilit(df0, band, T_, h=2e-8, N1=4, phi0=.4, kz=.5):
    """Ortalama model. band: FLL'nin ölü bandı (sayım), None ise FLL yok. t(s), çıkış frekans hatası (Hz), phi_e."""
    n = int(T_/h); p = phi0; u = 0.; F = np.zeros(n); P = np.zeros(n); g = 0.; k = round(2**N1/FR/h); c = .37; c0 = 0.; ne = 0
    for i in range(n):
        e = tri(p); f = (2*WN*e + u)/2/np.pi*N + g; d = df0 - f; F[i] = d; P[i] = p; u += WN**2*e*h; p += 2*np.pi*d/N*h; c += d*h
        if band is not None and (i + 1) % k == 0:
            m = np.floor(c) - c0; c0 = np.floor(c)
            if abs(m) > band: g += kz*m*FR/2**N1; ne += 1
    return np.arange(n)*h, F, P, ne


if __name__ == '__main__':
    fig, a = canvas(8.4, 3.5, 84, 35)
    txt(a, 4, 26, 'R'); arr(a, (6, 26), (12, 26)); box(a, 18, 26, 12, 7, 'PD', COB); arr(a, (24, 26), (30, 26)); box(a, 37, 26, 14, 7, T('Süzgeç 1', 'Filter 1'), COB); arr(a, (44, 26), (50.6, 26)); summ(a, 53, 26); arr(a, (55.4, 26), (61, 26)); box(a, 67, 26, 12, 7, 'VCO'); arr(a, (73, 26), (82, 26)); txt(a, 80, 28.5, 'V')
    dot(a, 8.5, 26); arr(a, (8.5, 26), (8.5, 12), (12, 12)); box(a, 18, 12, 12, 7, 'FD', ACC); arr(a, (24, 12), (30, 12)); box(a, 37, 12, 14, 7, T('Süzgeç 2', 'Filter 2'), ACC); arr(a, (44, 12), (53, 12), (53, 23.6))
    dot(a, 77, 26); arr(a, (77, 26), (77, 4), (18, 4), (18, 8.5)); dot(a, 26.8, 4); arr(a, (26.8, 4), (26.8, 19), (18, 19), (18, 22.5)); txt(a, 62, 13, T('FLL: yalnız frekans', 'FLL: frequency only'), ACC); txt(a, 37, 32, T('PLL: faz', 'PLL: phase'), COB); out(fig, 'p3-23-cift', False)
    fig, a = canvas(8.4, 2.8, 84, 28)
    txt(a, 4, 22, 'V', ACC, 13); arr(a, (6, 22), (14, 22), c=ACC); box(a, 24, 22, 20, 7, T('$N_2$ bit sayıcı', '$N_2$-bit counter')); arr(a, (34, 22), (52, 22)); txt(a, 43, 24.4, '$V_{CNT}$'); box(a, 60, 16, 16, 19, T('Fark\nmantığı', 'Difference\nlogic')); arr(a, (68, 16), (76, 16)); txt(a, 80, 16, r'$\Delta V_{CNT}$')
    txt(a, 4, 9, 'R', COB, 13); arr(a, (6, 9), (11, 9), c=COB); box(a, 17, 9, 12, 7, '$\\div 2^{N_1}$'); arr(a, (23, 9), (29, 9)); box(a, 38.5, 9, 19, 7, T('Yükselen kenar\nalgılayıcı', 'Rising edge\ndetector'), fs=10); arr(a, (48, 9), (52, 9)); out(fig, 'p3-23-sayici', False)
    g = np.random.default_rng(3); ns = np.arange(0, 13); E = []
    for k in ns: r = 9 + g.random(20000); E.append(abs(olc(r, k, g.random(20000)) - r))
    M = [e.max() for e in E]; RM = [np.sqrt((e**2).mean()) for e in E]; print(np.c_[ns, M, RM])
    fig, a = plt.subplots(figsize=(7.8, 3.9)); a.semilogy(ns, 1/2.**ns, '--', color=GR, label=T('sınır: $f_R/2^{N_1}$', 'bound: $f_R/2^{N_1}$')); a.semilogy(ns, M, 'o', color=ACC, label=T('en büyük hata', 'largest error')); a.semilogy(ns, RM, 's-', color=COB, lw=1.6, label=T('etkin değer', 'rms error')); a.set_xlabel('$N_1$'); a.set_ylabel(T('frekans hatası / $f_R$', 'frequency error / $f_R$')); a.legend(frameon=False); fmt(a); out(fig, 'p3-23-hata')
    fig, a = plt.subplots(figsize=(8.2, 3.9))
    for b, c, l in ((None, GR, T('yalnız PLL', 'PLL alone')), (12, COB, T('PLL + FLL', 'PLL + FLL'))):
        t, F, P, ne = kilit(60e6, b, 100e-6); a.plot(t*1e6, F/1e6, color=c, lw=1.8, label=l); ok = abs(F) > .1e6; print(b, 'FLL adım', ne, 'son', F[-1], '0,1 MHz içi', t[np.where(ok)[0][-1]]*1e6, 'faz', P[-1]/2/np.pi)
    a.set_xlabel(T('zaman (µs)', 'time (µs)')); a.set_ylabel(T('çıkış frekans hatası (MHz)', 'output frequency error (MHz)')); a.legend(frameon=False, loc='center right'); fmt(a); out(fig, 'p3-23-kilit')
    if LANG == 'tr': t, F, *_ = kilit(60e6, None, 6e-3, 1e-7); print('PLL tek basina', t[np.where(abs(F) > 1e6)[0][-1]]*1e6, F[-1])
