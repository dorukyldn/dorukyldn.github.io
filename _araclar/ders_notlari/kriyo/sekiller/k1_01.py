"""K1-01 şekilleri: de Broglie dalga boyu, çift yarık, belirsizlik, tünelleme, ısıl foton sayısı."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "pll/sekiller"))
import ortak
from ortak import *
ortak.IMG = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/kriyo/img"
h, hb, m0, mp, q, k = 6.62607e-34, 1.054572e-34, 9.10938e-31, 1.67262e-27, 1.602177e-19, 1.380649e-23


def tunel(E, U, d, m=m0):
    """Dikdörtgen engelden geçiş olasılığı (kesin çözüm, E < U; enerjiler eV)."""
    kap = np.sqrt(2*m*(U - E)*q)/hb
    return 1/(1 + U**2*np.sinh(kap*d)**2/(4*E*(U - E)))


def dalga(E, U, d, x):
    """Soldan gelen birim genlikli dalga için dalga fonksiyonu (engel 0..d)."""
    k1, kap = np.sqrt(2*m0*E*q)/hb, np.sqrt(2*m0*(U - E)*q)/hb
    e = np.exp
    # bilinmeyenler: r, A (sönen), B (büyüyen), t ; süreklilik x=0 ve x=d
    M = np.array([[1, -1, -1, 0], [-1j*k1, kap, -kap, 0], [0, e(-kap*d), e(kap*d), -e(1j*k1*d)],
                  [0, -kap*e(-kap*d), kap*e(kap*d), -1j*k1*e(1j*k1*d)]], complex)
    r, A, B, t = np.linalg.solve(M, np.array([-1, -1j*k1, 0, 0], complex))
    y = np.where(x < 0, e(1j*k1*x) + r*e(-1j*k1*x), 0j)
    ic = (x >= 0) & (x <= d)
    y[ic] = A*e(-kap*x[ic]) + B*e(kap*x[ic]); y[x > d] = t*e(1j*k1*x[x > d])
    return y, abs(t)**2


def nbar(f, Tk): return 1/np.expm1(h*f/(k*Tk))


if __name__ == '__main__':
    # 1) de Broglie dalga boyu
    fig, a = plt.subplots(figsize=(8.4, 4.1)); v = np.logspace(3, 7, 200)
    for m, c, l in ((m0, ACC, T('elektron', 'electron')), (mp, COB, 'proton')):
        a.loglog(v, h/(m*v)*1e9, color=c, lw=2, label=l)
    a.axhline(.543, color=GR, lw=1.2, ls='--'); a.text(1.15e3, .62, T('silisyum örgü sabiti 0,543 nm', 'silicon lattice constant 0.543 nm'), color=GR, fontsize=10)
    a.plot([1e5], [h/(m0*1e5)*1e9], 'o', color=ACC, ms=7); a.annotate(T('dersteki örnek: 7,27 nm', 'lecture example: 7.27 nm'), (1e5, 7.27), (1.6e5, 22), fontsize=10, color=BK, arrowprops=dict(arrowstyle='-', color=GR))
    a.set_xlabel(T('hız (m/s)', 'speed (m/s)')); a.set_ylabel(T('dalga boyu (nm)', 'wavelength (nm)')); a.legend(frameon=False, loc='lower left'); fmt(a); a.set_xlim(1e3, 1e7); out(fig, 'k1-01-dalgaboyu')

    # 2) çift yarık: 7,27 nm dalga boyu, 20 nm genişlik, 100 nm aralık, 1 µm uzaklık
    lam, w, s, L = 7.27e-9, 20e-9, 100e-9, 1e-6
    x = np.linspace(-400e-9, 400e-9, 1601)
    def tek(x0): return np.sinc(w*(x - x0)/(lam*L))
    ph = np.pi*s*x/(lam*L); I = np.abs(tek(0))**2*np.cos(ph)**2
    par = .5*(tek(s/2)**2 + tek(-s/2)**2)
    r = np.random.default_rng(3); p = I/I.sum(); hx = r.choice(x, 1500, p=p); hy = r.random(1500)
    fig, (a, b) = plt.subplots(2, 1, figsize=(8.4, 4.6), sharex=True, height_ratios=[1, 1.5])
    a.plot(hx*1e9, hy, '.', color=COB, ms=2.6); a.set_yticks([]); a.set_ylabel(T('ekran', 'screen')); a.set_xlim(-400, 400)
    b.plot(x*1e9, I, color=COB, lw=2, label=T('iki yarık açık (dalga)', 'both slits open (wave)')); b.plot(x*1e9, par, color=ACC, lw=1.8, ls='--', label=T('girişim olmasaydı', 'without interference'))
    b.set_ylim(0, 1.42); b.set_yticks([0, .5, 1]); b.set_xlabel(T('ekrandaki konum (nm)', 'position on the screen (nm)')); b.set_ylabel(T('göreli olasılık', 'relative probability')); b.legend(frameon=False, ncol=2, loc='upper center', fontsize=10); fmt(a, b); out(fig, 'k1-01-yarik')
    print('saçak aralığı nm', lam*L/s*1e9)

    # 3) belirsizlik: iki Gauss dalga paketi
    x = np.linspace(-240, 240, 32768); dx = x[1] - x[0]; fig, ax = plt.subplots(2, 2, figsize=(9.2, 4.6))
    for i, (sx, c) in enumerate(((2, ACC), (8, COB))):
        y = np.exp(-x**2/(4*sx**2))*np.exp(1j*2.2*x); y /= np.sqrt(np.sum(abs(y)**2)*dx)
        Y = np.fft.fftshift(np.fft.fft(y)); kk = np.fft.fftshift(np.fft.fftfreq(len(x), dx))*2*np.pi; P = abs(Y)**2; P /= P.sum()
        mu = (kk*P).sum(); sk = np.sqrt((P*(kk - mu)**2).sum()); X2 = np.sqrt(np.sum(x**2*abs(y)**2)*dx)
        print('sx', X2, 'sk', sk, 'çarpım/hbar', X2*sk, 'dv km/s', hb*sk*1e9/m0/1e3)
        u, z = ax[i]; u.plot(x, y.real, color=c, lw=1.5); u.plot(x, abs(y), color=GR, lw=1, ls='--'); u.plot(x, -abs(y), color=GR, lw=1, ls='--'); u.set_xlim(-30, 30); u.set_yticks([]); u.set_ylim(-.48, .48)
        u.text(.02, .86, f'$\\sigma_x$ = {sx} nm', transform=u.transAxes, fontsize=11); z.plot(kk, P/P.max(), color=c, lw=2); z.set_xlim(1, 3.4); z.set_yticks([]); z.set_ylim(0, 1.25)
        z.text(.02, .86, f'$\\sigma_p/\\hbar$ = {dec(round(sk, 4))} nm$^{{-1}}$', transform=z.transAxes, fontsize=11); fmt(u, z)
    ax[1][0].set_xlabel(T('konum (nm)', 'position (nm)')); ax[1][1].set_xlabel(T('momentum $p/\\hbar$ (nm$^{-1}$)', 'momentum $p/\\hbar$ (nm$^{-1}$)')); out(fig, 'k1-01-belirsizlik')

    # 4) tünelleme
    E, U, d = 1., 2., .3e-9; xx = np.linspace(-1.6e-9, 1.6e-9, 2001); y, t = dalga(E, U, d, xx); print('t2', t, 'formül', tunel(E, U, d))
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.6, 4), width_ratios=[1.25, 1])
    a.fill_between([0, .3], 0, 2, color=GR, alpha=.3, lw=0); a.plot([-1.6, 0, 0, .3, .3, 1.6], [0, 0, 2, 2, 0, 0], color=GR, lw=1.6); a.axhline(E, color=BK, lw=.9, ls=':')
    a.plot(xx*1e9, E + .33*y.real, color=ACC, lw=1.9); a.text(.36, 1.86, '$U_0$ = 2 eV', fontsize=10.5); a.text(-1.55, 1.78, '$E$ = 1 eV', fontsize=10.5)
    a.set_xlabel(T('konum (nm)', 'position (nm)')); a.set_ylabel(T('enerji (eV)', 'energy (eV)')); a.set_ylim(0, 2.3); a.set_xlim(-1.6, 1.6)
    dd = np.linspace(.05, 2, 200); b.semilogy(dd, [tunel(1, 2, z*1e-9) for z in dd], color=ACC, lw=2, label=T('elektron', 'electron'))
    b.semilogy(dd, [tunel(1, 2, z*1e-9, .1*m0) for z in dd], color=COB, lw=2, label=T('0,1 $m_0$ kütleli taşıyıcı', 'carrier with 0.1 $m_0$'))
    b.set_xlabel(T('engel kalınlığı (nm)', 'barrier thickness (nm)')); b.set_ylabel(T('geçiş olasılığı', 'transmission probability')); b.legend(frameon=False, fontsize=10, loc='lower left'); b.set_xlim(0, 2); b.set_ylim(1e-10, 2); fmt(a, b); out(fig, 'k1-01-tunel')
    for z in (.5, 1, 1.1, 2): print('T(d)', z, tunel(1, 2, z*1e-9), tunel(1, 2, z*1e-9, .1*m0))

    # 5) ısıl foton sayısı
    fig, a = plt.subplots(figsize=(8.4, 4.1)); Tk = np.logspace(-2, 2.6, 300)
    for f, c in ((5e9, ACC), (100e9, COB)):
        a.loglog(Tk, nbar(f, Tk), color=c, lw=2, label=f'{f/1e9:g} GHz'); Tq = h*f/k; print('hf/k', f, Tq, 'hf µeV', h*f/q*1e6)
    for z, l in ((.02, '20 mK'), (4.2, T('4,2 K', '4.2 K')), (77, '77 K'), (300, '300 K')):
        a.axvline(z, color=GR, lw=.9, ls=':'); a.text(z*.93, 2.2e3, l, rotation=90, ha='right', va='bottom', fontsize=9.5, color=GR)
        print(l, [nbar(f, z) for f in (5e9, 100e9)], 'kT/q mV', k*z/q*1e3, 'kT/h GHz', k*z/h/1e9)
    a.axhline(1, color=GR, lw=1, ls='--'); a.set_ylim(1e-6, 2e4); a.set_xlim(1e-2, 400); a.set_xlabel(T('sıcaklık (K)', 'temperature (K)')); a.set_ylabel(T('kip başına ısıl foton', 'thermal photons per mode')); a.legend(frameon=False, loc="upper left", bbox_to_anchor=(.13, .93)); fmt(a); out(fig, "k1-01-foton")
    if LANG == 'tr':
        print('λ e', h/m0/1e5, 'p', h/mp/1e5, 'E(1e5) meV', .5*m0*1e10/q*1e3, '54 eV λ', h/np.sqrt(2*m0*54*q))
        print('dx=1Å dp', hb/2/1e-10, hb/1e-10, 'dv', hb/2/1e-10/m0)
        for z in (300, 77, 4.2, .02): print('ısıl λ nm', z, h/np.sqrt(2*np.pi*m0*k*z)*1e9, h/np.sqrt(2*np.pi*.26*m0*k*z)*1e9, 'exp(-0,1eV/kT) log10', -.1*q/(k*z)/np.log(10))
        print('top 0.1kg 10m/s', h/1.)
