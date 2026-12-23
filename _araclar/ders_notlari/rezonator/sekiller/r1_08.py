"""R1-08 şekilleri: askı, geçirme ve yansıtma düzenleri; ideal yanıtlar, karmaşık düzlem, çoklu rezonatör."""
from r1_07 import *


def yanit(d, tur, Qi, Qc):
    """İdeal S parametresi; d: göreli sapma, Qc: toplam bağlaşım kalite faktörü."""
    QL = 1/(1/Qi + 1/Qc); p = QL/Qc/(1 + 2j*QL*d)
    return {'aski': 1 - p, 'gecis': p, 'yansi': 1 - 2*p}[tur]


def aski_devre(f, Cc, Q=1e6):
    """Besleme hattına Cc ile asılı λ/4 rezonatörün (paralel RLC) tam S21'i."""
    R, l, c = esd('k4', Q); w = 2*np.pi*f; Z = 1/(1/R + 1j*w*c + 1/(1j*w*l)) + 1/(1j*w*Cc)
    return 2/(2 + Z0/Z)


if __name__ == '__main__':
    dB = lambda s: 20*np.log10(abs(s)); IM = '$S_{21}$', '$S_{21}$', '$S_{11}$'
    AD8 = T('askı', 'hanger'), T('geçirme', 'transmission'), T('yansıtma', 'reflection')
    # 1) üç düzen
    fig, ax = plt.subplots(1, 3, figsize=(10, 3.2))
    for a, n in zip(ax, AD8): a.axis('off'); a.set_xlim(0, 40); a.set_ylim(0, 34); a.set_aspect('equal'); a.set_title(n, fontsize=12)
    def kapi(a, x, y, t): a.add_patch(plt.Rectangle((x - 3.2, y - 3), 6.4, 6, fc='none', ec=BK, lw=1.5)); txt(a, x, y, t, fs=12)
    def rez(a, x, y): a.add_patch(plt.Rectangle((x - 5.5, y - 3), 11, 6, fc='none', ec=COB, lw=1.7)); txt(a, x, y, T('rez.', 'res.'), COB, 11)
    a = ax[0]; kapi(a, 4, 27, '1'); kapi(a, 36, 27, '2'); arr(a, (7.2, 27), (32.8, 27)); a.plot([20, 20], [27, 21.6], color=BK, lw=1.5); kap(a, 20, 18.5, 6.4, ACC, True); a.plot([20, 20], [15.3, 13], color=BK, lw=1.5); rez(a, 20, 10)
    a = ax[1]; kapi(a, 4, 18, '1'); kapi(a, 36, 18, '2'); rez(a, 20, 18); kap(a, 10.9, 18, 7.2, ACC); kap(a, 29.1, 18, 7.2, ACC)
    a = ax[2]; kapi(a, 6, 18, '1'); kap(a, 15, 18, 11, ACC); rez(a, 26, 18); arr(a, (10, 25), (17, 25), c=GR); arr(a, (17, 11), (10, 11), c=GR)
    out(fig, 'r1-08-duzen')

    # 2) yanıtlar, 3) karmaşık düzlem
    Qi = 1e6; x = np.linspace(-15, 15, 1501)*1e-6; KK = ((.1, ACC), (1, COB), (10, GR))
    fig, ax = plt.subplots(1, 3, figsize=(10, 3.7), sharey=True); fg, bx = plt.subplots(1, 3, figsize=(10, 3.6))
    dd = np.concatenate([-np.logspace(-3, -9, 800), [0], np.logspace(-9, -3, 800)])
    for a, b, t, n, s in zip(ax, bx, ('aski', 'gecis', 'yansi'), AD8, IM):
        for k, c in KK:
            l = f'$Q_c/Q_i$ = {dec(k)}'; a.plot(x*1e6, dB(yanit(x, t, Qi, k*Qi) + 1e-9), color=c, lw=2, label=l); z = yanit(dd, t, Qi, k*Qi); b.plot(z.real, z.imag, color=c, lw=2, label=l); z = yanit(0, t, Qi, k*Qi); b.plot([z.real], [z.imag], 'o', color=c, ms=6)
        a.set_title(f'{n}, {s}', fontsize=11.5); a.set_ylim(-42, 3); a.margins(x=0); a.set_xlabel(T('sapma (milyonda bir)', 'offset (ppm)'))
        b.set_title(f'{n}, {s}', fontsize=11.5); b.set_aspect('equal'); b.set_xlim(-1.1, 1.1); b.set_ylim(-1.1, 1.1); b.axhline(0, color=GR, lw=.6); b.axvline(0, color=GR, lw=.6); b.set_xticks([-1, 0, 1]); b.set_yticks([-1, 0, 1]); b.set_xlabel(T('gerçel', 'real'))
    ax[0].set_ylabel(T('büyüklük (dB)', 'magnitude (dB)')); ax[0].legend(frameon=False, fontsize=8.5, loc='lower left'); bx[0].set_ylabel(T('sanal', 'imaginary')); fmt(*ax, *bx); out(fig, 'r1-08-yanit'); out(fg, 'r1-08-daire')

    # 4) ortak hatta dört rezonatör
    fig, a = plt.subplots(figsize=(8.6, 3.4)); f = np.linspace(5.9, 6.5, 6001); s = np.ones(len(f), complex)
    for i, g in enumerate((5.98, 6.12, 6.26, 6.41)): s *= yanit(f/g - 1, 'aski', (8e4, 3e4, 1.2e5, 5e3)[i], 3e3)
    a.plot(f, dB(s), color=COB, lw=1.8); a.margins(x=0); a.set_xlabel(T('frekans (GHz)', 'frequency (GHz)')); a.set_ylabel(r'$|S_{21}|$ (dB)'); fmt(a); out(fig, 'r1-08-coklu')
    for k in (.1, 1, 10): print(k, [round(dB(yanit(0, t, Qi, k*Qi) + 1e-12), 2) for t in ('aski', 'gecis', 'yansi')])
    Cc = ck(1e5); g = F0*(1 + np.linspace(-.0026, -.0024, 400001)); s = aski_devre(g, Cc); i = abs(s).argmin(); m = abs(s)**2; QL = 1/(1e-6 + 1e-5); half = g[m < (1 + m[i])/2]; print('devre: çentik MHz', (g[i] - F0)/1e6, 'dip', abs(s[i]), 'model', QL/1e6, 'QL', g[i]/(half[-1] - half[0]), QL)
    print('w Cc Zr', 2*np.pi*g[i]*Cc*abs(1/(1/esd('k4', 1e6)[0] + 1j*2*np.pi*g[i]*esd('k4', 1e6)[2] + 1/(1j*2*np.pi*g[i]*esd('k4', 1e6)[1]))))
