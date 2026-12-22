"""A1-02 şekilleri: link bütçesi, temel antenlerin akım ve gerilim dağılımı, besleme noktasıyla direnç."""
from ortak import *


def friis(Pt, Gt, Gr, f, r): """dBm, dBi, Hz, m -> dBm"""; return Pt + Gt + Gr + 20*np.log10(299792458/f/(4*np.pi*r))


def slot(Zd): """Babinet: tamamlayıcı dipolden yarık empedansı"""; return 376.73**2/4/Zd


if __name__ == '__main__':
    r = np.logspace(1, 4.6, 200); fig, ax = plt.subplots(1, 2, figsize=(10, 3.9))
    for f, c in ((900e6, COB), (2.45e9, ACC), (12e9, BK)): ax[0].semilogx(r, friis(30, 2.15, 2.15, f, r), color=c, lw=2.1, label=f'{dec(f/1e9)} GHz')
    ax[0].axhline(-90, color=GR, ls='--', lw=1.2); ax[0].axhline(-80, color=GR, ls=':', lw=1.4); ax[0].text(12, -92, T('kesikli: duyarlılık −90 dBm', 'dashed: sensitivity −90 dBm'), fontsize=9, color=GR, va='top'); ax[0].text(12, -99, T('noktalı: 10 dB payla', 'dotted: with 10 dB margin'), fontsize=9, color=GR, va='top'); ax[0].set_ylim(-125, -10); ax[0].set_xlabel(T('uzaklık (m)', 'distance (m)')); ax[0].set_ylabel(T('alınan güç (dBm)', 'received power (dBm)')); ax[0].legend(frameon=False, fontsize=9.5)
    x = np.linspace(0, .5, 200); Rs = slot(73).real; Rp = 250; ax[1].plot(x, Rs*np.sin(np.pi*x)**2, color=COB, lw=2.1, label=T('yarık', 'slot')); ax[1].plot(x, Rp*np.cos(np.pi*x)**2, color=ACC, lw=2.1, label=T('mikroşerit yama', 'microstrip patch')); ax[1].axhline(50, color=GR, ls='--', lw=1.2); ax[1].text(.5, 58, '50 Ω', fontsize=9.5, color=GR, ha='right')
    xs, xp = np.arcsin((50/Rs)**.5)/np.pi, np.arccos((50/Rp)**.5)/np.pi; ax[1].plot([xs, xp], [50, 50], 'o', color=BK, ms=6); ax[1].set_xlabel(T('uçtan uzaklık / boy', 'distance from the end / length')); ax[1].set_ylabel(T('giriş direnci (Ω)', 'input resistance (Ω)')); ax[1].legend(frameon=False, fontsize=9.5); fmt(*ax); out(fig, 'a1-02-hesap')
    print('yarık', slot(73), slot(73 + 42.5j), 'x', xs, xp)
    for f in (900e6, 2.45e9, 12e9): k = 10**((30 + 4.3 + 90 + 20*np.log10(299792458/f/(4*np.pi)))/20); print(f/1e9, 'menzil km', k/1e3, 'paylı', k/10**.5/1e3, 'FSPL 1km', -friis(0, 0, 0, f, 1e3))
    print('GEO 12 GHz FSPL', -friis(0, 0, 0, 12e9, 3.8e7)); P = 2*1.64*(299792458/900e6/(4*np.pi*.1))**2; print('10 cm 900 MHz alınan W', P, 'V tepe 50', (2*P*50)**.5)
    th = np.linspace(1e-6, np.pi - 1e-6, 20001); print('kalem HPBW', np.degrees(np.ptp(th[np.sin(th)**2 > .5])))
    def dal(a, x, y, f, c, s=1): a.plot(x, y + s*f, color=c, lw=1.8)
    fig, a = canvas(10.4, 4.7, 130, 59); u = np.linspace(0, 1, 80); IB, VO = COB, ACC
    for x0, n in ((17, T('dipol', 'dipole')), (48, T('monopol', 'monopole')), (80, T('yarık', 'slot')), (112, T('mikroşerit yama', 'microstrip patch'))): txt(a, x0, 54, n, fs=11.5)
    a.plot([17, 17], [12, 29], color=BK, lw=3); a.plot([17, 17], [31, 48], color=BK, lw=3); a.plot(17 + 8*np.sin(np.pi*u), 12 + 36*u, color=IB, lw=1.8); a.plot(17 - 8*np.cos(np.pi*u), 12 + 36*u, color=VO, lw=1.8, ls='--'); txt(a, 5, 40, 'λ/2'); 
    a.plot([36, 60], [30, 30], color=BK, lw=2); [a.plot([k, k - 1.6], [30, 28], color=GR, lw=1) for k in range(38, 61, 3)]; a.plot([48, 48], [31, 48], color=BK, lw=3); a.plot([48, 48], [26, 12], color=GR, lw=2, ls=':'); a.plot(48 + 8*np.cos(np.pi/2*u), 30 + 18*u, color=IB, lw=1.8); a.plot(48 + 8*np.cos(np.pi/2*u), 30 - 18*u, color=IB, lw=1.2, ls=':'); txt(a, 41, 41, 'λ/4'); txt(a, 40, 18, T('görüntü', 'image'), GR, 9.5)
    a.add_patch(plt.Rectangle((68, 12), 24, 36, fc=GR, alpha=.25, ec=BK, lw=1.2)); a.add_patch(plt.Rectangle((79, 16), 2, 28, fc='#fefefe', ec=BK, lw=1.2)); a.plot(81 + 8*np.sin(np.pi*u), 16 + 28*u, color=VO, lw=1.8, ls='--'); a.plot(79 - 7*np.abs(np.cos(np.pi*u)), 16 + 28*u, color=IB, lw=1.8); a.plot([80], [18.9], 'o', color=BK, ms=6)
    a.add_patch(plt.Rectangle((100, 14), 24, 20, fc=GR, alpha=.25, ec=BK, lw=1.2)); a.plot([100, 124], [40, 40], color=GR, lw=.8); a.plot(100 + 24*u, 40 + 8*np.sin(np.pi*u), color=IB, lw=1.8); a.plot(100 + 24*u, 40 + 8*np.cos(np.pi*u), color=VO, lw=1.8, ls='--'); a.plot([100 + 24*xp], [24], 'o', color=BK, ms=6); arr(a, (112, 10.5), (124, 10.5), lw=1); arr(a, (112, 10.5), (100, 10.5), lw=1); txt(a, 112, 7.4, 'L ≈ λ/2')
    a.plot([30, 36], [3, 3], color=IB, lw=1.8); txt(a, 38, 3, T('akım', 'current'), ha='left'); a.plot([54, 60], [3, 3], color=VO, lw=1.8, ls='--'); txt(a, 62, 3, T('gerilim', 'voltage'), ha='left'); a.plot([80], [3], 'o', color=BK, ms=6); txt(a, 83, 3, T('50 Ω besleme noktası', '50 Ω feed point'), ha='left'); out(fig, 'a1-02-antenler', False)
