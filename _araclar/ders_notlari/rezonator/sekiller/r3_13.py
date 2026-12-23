"""R3-13 şekilleri: foton sayısı, iki düzeyli sistem kaybı, sıcaklıkla Qi ve frekans kayması."""
from r3_12 import *
F5, TcT, AK, FD, NC, DD = 5e9, 4.0, .04, 1.5e-6, 10., 1.5e-7   # frekans, Tc, kinetik pay, F·δ0, nc, sabit kayıp


def foton(Pdbm, QL, Qc, f=F5): w = 2*np.pi*f; return 2*QL**2/Qc*1e-3*10**(Pdbm/10)/(hP/2/np.pi*w*w)


def tls(n, t, f=F5): return FD*np.tanh(hP*f/(2*kB*t))/np.sqrt(1 + n/NC)


def kayip(n, t): return tls(n, t) + 1/q_qp(t, F5, TcT, AK) + DD


def psi(z):
    s = 0
    for _ in range(12): s = s - 1/z; z = z + 1
    return s + np.log(z) - 1/(2*z) - 1/(12*z**2) + 1/(120*z**4) - 1/(252*z**6)


def kayma_tls(t, f=F5): y = hP*f/(2*np.pi*kB*t); return FD/np.pi*(np.real(psi(.5 + 1j*y)) - np.log(y))


def kayma_qp(t, f=F5): D = 1.764*kB*TcT; x = hP*f/(2*kB*t); g = np.sqrt(np.cos(np.pi/2*(t/TcT)**2)); return AK/2*(g*(1 - 2*np.exp(-D/(kB*t) - x)*np.i0(x)) - 1)


if __name__ == '__main__':
    # 1) güçten foton sayısına
    fig, a = plt.subplots(figsize=(8.4, 3.9)); p = np.linspace(-170, -90, 200)
    for Qi, Qc, c in ((1e6, 1e5, COB), (1e6, 1e6, ACC), (1e5, 1e4, GR)): QL = 1/(1/Qi + 1/Qc); a.semilogy(p, foton(p, QL, Qc), color=c, lw=2.2, label=f'$Q_i$ = 10$^{{{np.log10(Qi):.0f}}}$, $Q_c$ = 10$^{{{np.log10(Qc):.0f}}}$'); print(Qi, Qc, 'n(-150)', foton(-150, QL, Qc), 'P1', -150 - 10*np.log10(foton(-150, QL, Qc)))
    a.axhline(1, color=BK, lw=1, ls='--'); a.text(-169, 1.4, T('tek foton', 'single photon'), fontsize=10); a.margins(x=0); a.set_xlabel(T('çipe ulaşan güç (dBm)', 'power reaching the chip (dBm)')); a.set_ylabel(T('ortalama foton sayısı', 'average photon number')); a.legend(frameon=False, loc='lower right', fontsize=10); fmt(a); out(fig, 'r3-13-foton')

    # 2) Qi: güç ve sıcaklık
    fig, ax = plt.subplots(1, 2, figsize=(10, 4.1)); n = np.logspace(-2, 7, 300); t = np.linspace(.02, .9, 400)
    ax[0].loglog(n, tls(n, .02), color=ACC, lw=1.6, ls='--', label=T('iki düzeyli sistemler', 'two-level systems')); ax[0].loglog(n, 0*n + DD, color=GR, lw=1.6, ls='--', label=T('sabit kayıp', 'constant loss')); ax[0].loglog(n, kayip(n, .02), color=COB, lw=2.4, label=T('toplam', 'total')); ax[0].set_ylim(1e-9, 5e-5); ax[0].set_xlabel(T('ortalama foton sayısı', 'average photon number')); ax[0].set_ylabel(T('iç kayıp, $1/Q_i$', 'internal loss, $1/Q_i$')); ax[0].legend(frameon=False, fontsize=9.5, loc='upper right')
    for N, c in ((1, COB), (1e3, ACC), (1e6, GR)): ax[1].semilogy(t, 1/kayip(N, t), color=c, lw=2.2, label=T('foton: ', 'photons: ') + ('1' if N == 1 else f'10$^{int(np.log10(N))}$')); q = 1/kayip(N, t); print(N, 'Qi20mK', q[0], 'tepe', q.max(), t[q.argmax()], 'Qi .7', 1/kayip(N, np.array([.7]))[0])
    ax[1].set_xlabel(T('sıcaklık (K)', 'temperature (K)')); ax[1].set_ylabel('$Q_i$'); ax[1].set_yticks([2e5, 5e5, 1e6, 2e6, 5e6]); ax[1].set_yticklabels([dec(v) for v in (.2, .5, 1, 2, 5)]); ax[1].yaxis.set_minor_formatter(lambda *_: ''); ax[1].set_ylabel(T('$Q_i$ (milyon)', '$Q_i$ (million)')); ax[1].legend(frameon=False, fontsize=9.5, loc='lower left'); fmt(*ax); out(fig, 'r3-13-kayip')

    # 3) frekans kayması
    fig, ax = plt.subplots(1, 2, figsize=(10, 3.9)); t = np.linspace(.015, .8, 600); s = kayma_tls(t) - kayma_tls(np.array([.015])); q = kayma_qp(t)
    for a, L, y in zip(ax, (.4, .8), ((-.6, .35), (-30, 3))): a.plot(t, s*1e6, color=ACC, lw=1.6, ls='--', label=T('iki düzeyli sistemler', 'two-level systems')); a.plot(t, q*1e6, color=GR, lw=1.6, ls='--', label=T('kırık çiftler', 'quasiparticles')); a.plot(t, (s + q)*1e6, color=COB, lw=2.4, label=T('toplam', 'total')); a.set_xlim(0, L); a.set_ylim(*y); a.set_xlabel(T('sıcaklık (K)', 'temperature (K)'))
    ax[0].set_ylabel(T('kayma (milyonda bir)', 'shift (ppm)')); ax[1].legend(frameon=False, fontsize=10, loc='lower left'); fmt(*ax); out(fig, 'r3-13-kayma'); i = s.argmin(); j = (s + q).argmax(); print('dip', t[i], s[i]*1e6, 'hf/2k', hP*F5/2/kB, 'tepe', t[j], (s + q)[j]*1e6, '.8K ppm', (s + q)[-1]*1e6, 'eğim', np.interp(.2, t, s)*1e6*5e3, 'Hz')
    print('2TLS doy', tls(1e-3, .02), 1/kayip(1, .02), 'tanh(20mK)', np.tanh(hP*F5/2/kB/.02), 'Tc oran', .1*TcT)
