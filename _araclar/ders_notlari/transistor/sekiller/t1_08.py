"""T1-08 şekilleri: engel seçenekleri ve levha direnci, hareketlilik-sıcaklık, 2DEG derinliği."""
from t1_07 import *


def merkez(ns, m, ep):
    """Fang-Howard dalga işlevinin ortalama derinliği (nm); ns cm-2."""
    b = (12*m*m0*qe**2*(11/32*ns*1e4)/(hb**2*ep*8.854e-12))**(1/3); return 3/b*1e9, b


def hareket(T, ala=2e4, A=65.):
    """2DEG hareketliliği: kutupsal optik titreşim (92 meV) + sıcaklıktan bağımsız saçılma (alaşım, pürüz)."""
    po = A*(np.exp(.092/(8.617e-5*T)) - 1); return 1/(1/po + 1/ala), po


def levha(ns, mu): return 1/(1.602e-19*ns*mu)


if __name__ == '__main__':
    fig, ax = plt.subplots(1, 2, figsize=(9.6, 4)); a = ax[0]; n = np.logspace(12.5, 13.7, 200)
    for r, c in ((100, ACC), (200, MOR), (300, COB), (500, GR)): a.plot(n/1e13, 1/(1.602e-19*n*r), color=c, lw=1.8); y = 1/(1.602e-19*3.6e13*r) if r < 300 else 0; k = {100: 3.2, 200: 2.3, 300: 1.45, 500: .72}[r]; a.text(k, 1/(1.602e-19*k*1e13*r) + 60, f'{r} Ω/□', color=c, fontsize=10.5)
    for l, u, v, dx in (('AlGaN', .9, 1550, 1), ('AlGaN + AlN', 1.05, 2000, 1), ('InAlN', 1.9, 1350, 1), ('AlN', 2.5, 1300, 1)): a.plot([u], [v], 'o', color=BK, ms=6); a.text(u + .06, v - 95, l, fontsize=10); print(l, levha(u*1e13, v))
    a.set_ylim(800, 2600); a.set_xlim(.4, 3.8); a.set_xlabel(T('2DEG (10¹³ cm⁻²)', '2DEG (10¹³ cm⁻²)')); a.set_ylabel(T('hareketlilik (cm²/V·s)', 'mobility (cm²/V·s)'))
    a = ax[1]; Tk = np.linspace(77, 500, 300); a.semilogy(Tk, hareket(Tk)[1], color=GR, ls='--', lw=1.6, label=T('yalnız kristal titreşimi', 'crystal vibration only')); a.semilogy(Tk, hareket(Tk)[0], color=COB, lw=2.3, label=T('AlN ara katmanlı', 'with AlN interlayer')); a.semilogy(Tk, hareket(Tk, 5e3)[0], color=ACC, lw=2.3, label=T('ara katmansız', 'without interlayer')); a.set_ylim(300, 4e4); a.set_xlabel(T('sıcaklık (K)', 'temperature (K)')); a.set_ylabel(T('hareketlilik (cm²/V·s)', 'mobility (cm²/V·s)')); a.legend(frameon=False, fontsize=10); fmt(*ax); out(fig, 't1-08-direnc')
    for t in (77, 300, 423, 473): print(t, [float(hareket(t, k)[0]) for k in (2e4, 5e3)], hareket(t)[1], 'Rsh', levha(1.05e13, hareket(t)[0]))
    fig, a = plt.subplots(figsize=(7.8, 3.8)); z = np.linspace(0, 25, 500)
    for l, ns, m, e, c in (('GaN, 10¹³ cm⁻²', 1e13, .2, 8.9, COB), ('GaAs, 10¹² cm⁻²', 1e12, .063, 12.9, ACC)): z0, b = merkez(ns, m, e); a.plot(z, ns/1e13*(b**3/2*(z*1e-9)**2*np.exp(-b*z*1e-9))*1e-9*10, color=c, lw=2.3, label=l); a.axvline(z0, color=c, ls=':', lw=1.3); print(l, z0)
    a.set_xlabel(T('arayüzden derinlik (nm)', 'depth from the interface (nm)')); a.set_ylabel(T('elektron yoğunluğu\n(10¹⁹ cm⁻³)', 'electron density\n(10¹⁹ cm⁻³)')); a.legend(frameon=False); fmt(a); out(fig, 't1-08-derinlik')
    fig, a = canvas(9.6, 3.9, 128, 52)
    for x0, L in ((3, (('AlGaN', 20, COB),)), (35, (('AlGaN', 18, COB), ('AlN', 3, ACC))), (67, (('InAlN', 9, MOR),)), (99, (('AlN', 5, ACC),))):
        y = 18; a.add_patch(plt.Rectangle((x0, 2), 25, 16, fc=GR, alpha=.18, lw=0)); txt(a, x0 + 12.5, 8, 'GaN'); a.plot([x0, x0 + 25], [16.6]*2, color=BK, ls=':', lw=2)
        for n, h, c in L[::-1]: a.add_patch(plt.Rectangle((x0, y), 25, h, fc=c, alpha=.35, lw=0)); txt(a, x0 + 12.5, y + h/2, n if h > 4 else '', c, 10.5); y += h
        s = {3: '20–25 nm', 35: T('+ 1 nm AlN', '+ 1 nm AlN'), 67: '5–10 nm', 99: '3–5 nm'}[x0]; txt(a, x0 + 12.5, y + 4, s, GR)
    out(fig, 't1-08-engel')
    xi = (3.189 - 3.112)/(3.545 - 3.112); sp = -(.081*(1 - xi) + .032*xi); print('InAlN In', xi, 'sigma', (-sp - .029)/1.602e-19/1e4, 'AlN sigma', (-sum(kutup(1.)) - .029)/1.602e-19/1e4, 'InGaN .2 uyumsuzluk %', 100*.2*(3.545 - 3.189)/3.189, 'hc', hc(.2*(3.545 - 3.189)/3.189, .2, 3.2))
    print('kare 100/20 300', 300*5, 'Rsh 1e13 2000', levha(1e13, 2000)); print('ft v 1.5e7', [(L, 1.5e5/(2*np.pi*L*1e-9)/1e9) for L in (100, 150, 300)])
