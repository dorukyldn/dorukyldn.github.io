"""T1-07 şekilleri: piezoelektrik kutuplanma, AlGaN/GaN yük-alan-bant çizimi, 2DEG yoğunluğu."""
from t1_06 import *
# e31, e33 (C/m2), C13, C33 (GPa)
PZ = {'GaN': (-.49, .73, 103, 405), 'AlN': (-.60, 1.46, 108, 373), 'InN': (-.57, .97, 92, 224)}
ed = 1.65                          # yüzey verici düzeyi (eV), ölçümlere uydurulan tipik değer


def karis(k, x, B='AlN'): return tuple((1 - x)*p + x*q for p, q in zip(k['GaN'], k[B]))


def kutup(x, B='AlN'):
    """GaN üstünde büyütülen alaşımın Psp ve Ppz değerleri (C/m2)."""
    _, a, sp, _ = karis(NIT, x, B); e1, e3, c1, c3 = karis(PZ, x, B); return sp, 2*(3.189 - a)/a*(e1 - e3*c1/c3)


def egAl(x): return 6.1*x + 3.42*(1 - x) - .8*x*(1 - x)


def hemt(x, d, phi=ed):
    """AlGaN/GaN: arayüz yükü (cm-2), 2DEG (cm-2), dEc, kritik kalınlık (nm), engel alanı (V/cm)."""
    s = -sum(kutup(x)) - .029; ep = 8.9*8.854e-12; dc = .7*(egAl(x) - 3.42); dk = (phi - dc)*ep/s*1e9; ns = np.maximum(s/qe*(1 - dk/d), 0)
    return s/qe/1e4, ns/1e4, dc, dk, (s - qe*ns)/ep/100


if __name__ == '__main__':
    fig, ax = plt.subplots(1, 2, figsize=(9.6, 3.9), sharey=True); x = np.linspace(0, .4, 100)
    for a, B, l in ((ax[0], 'AlN', 'Al'), (ax[1], 'InN', 'In')):
        s, p = kutup(x, B); a.axhline(0, color=GR, lw=.8); a.plot(100*x, 100*s, color=COB, lw=2.2, label=T('kendiliğinden', 'spontaneous')); a.plot(100*x, 100*p, color=MOR, lw=2.2, label=T('piezoelektrik', 'piezoelectric')); a.plot(100*x, 100*(s + p), color=ACC, lw=2.2, ls='--', label=T('toplam', 'total')); a.set_title({'Al': 'AlGaN', 'In': 'InGaN'}[l] + T(', GaN üstünde', ' on GaN'), fontsize=11.5); a.set_xlabel(l + ' (%)')
    ax[0].set_ylabel(T('kutuplanma (µC/cm²)', 'polarization (µC/cm²)') if 0 else T('kutuplanma (10⁻² C/m²)', 'polarization (10⁻² C/m²)')); ax[1].legend(frameon=False, fontsize=10); fmt(*ax); out(fig, 't1-07-piezo')
    X, D = .25, 25; sg, ns, dc, dk, F = hemt(X, D); print('sigma', sg, 'ns', ns, 'dEc', dc, 'dkr', dk, 'F MV/cm', F/1e6, 'P', kutup(X), 'Eg', egAl(X), 'InGaN .2', kutup(.2, 'InN'))
    fig, ax = plt.subplots(3, 1, figsize=(7.8, 7.2), sharex=True, gridspec_kw=dict(height_ratios=(1, .8, 1.6))); a = ax[0]; a.axhline(0, color=GR, lw=.8); st = -sum(kutup(X))/qe/1e4/1e13; nd = ns/1e13 + .029/qe/1e4/1e13
    for z, v, c, l in ((0, -st, COB, T('kutuplanma', 'polarization')), (-1, nd, MOR, T('yüzey vericileri', 'surface donors')), (D, sg/1e13, ACC, T('kutuplanma', 'polarization')), (D + 1.6, -ns/1e13, BK, '2DEG')): a.plot([z, z], [0, v], color=c, lw=6, solid_capstyle='butt'); a.text(z + 1.2, v*.72, l, color=c, va='center', fontsize=10)
    a.set_ylabel(T('yük\n(10¹³ cm⁻²)', 'charge\n(10¹³ cm⁻²)')); a.set_ylim(-3.8, 3.4); a = ax[1]; z = np.array([-4, 0, 0, D, D]); Fg = qe*ns*1e4/(8.9*8.854e-12)/1e8; zz = np.linspace(0, 25, 100); g = lambda t: Fg*(1 + t/2.2)*np.exp(-t/2.2); a.plot([-4, 0, 0, D, D], [0, 0, -F/1e6, -F/1e6, Fg], color=COB, lw=2.2); a.plot(D + zz, g(zz), color=COB, lw=2.2); a.axhline(0, color=GR, lw=.8); a.set_ylabel(T('alan\n(MV/cm)', 'field\n(MV/cm)'))
    a = ax[2]; t = np.linspace(0, D, 50); Ec = ed - F*1e-7*t; V = np.cumsum(g(zz))*(zz[1] - zz[0])*.1; Eg2 = Ec[-1] - dc + V; a.plot(np.r_[t, D + zz], np.r_[Ec, Eg2], color=COB, lw=2.2); a.plot(np.r_[t, D + zz], np.r_[Ec - egAl(X), Eg2 - 3.42], color=ACC, lw=2.2); a.axhline(0, color=GR, ls='--', lw=1.3); a.text(1, .15, 'EF', color=GR); a.text(9, -1.4, 'AlGaN', color=GR); a.text(38, -1.4, 'GaN', color=GR); a.annotate('2DEG', (D + .6, -.05), (D + 4, -.75), fontsize=11, arrowprops=dict(arrowstyle='-', color=GR)); a.set_ylabel(T('enerji (eV)', 'energy (eV)')); a.set_xlabel(T('yüzeyden derinlik (nm)', 'depth from the surface (nm)')); fmt(*ax); out(fig, 't1-07-bant'); print('Ec arayuz', Ec[-1], Ec[-1] - dc, 'GaN derin', Eg2[-1], 'yuzey verici', nd)
    fig, ax = plt.subplots(1, 2, figsize=(9.6, 3.9)); a = ax[0]; d = np.linspace(1, 40, 300)
    for x, c in ((.15, GR), (.25, COB), (.35, ACC)): a.plot(d, hemt(x, d)[1]/1e13, color=c, lw=2.2, label=f'Al %{100*x:g}' if LANG == 'tr' else f'{100*x:g} % Al'); print(x, [float(hemt(x, k)[1])/1e13 for k in (10, 15, 20, 25, 30)], 'dkr', hemt(x, 20)[3], 'sig', hemt(x, 20)[0]/1e13)
    a.set_xlabel(T('AlGaN kalınlığı (nm)', 'AlGaN thickness (nm)')); a.set_ylabel(T('2DEG (10¹³ cm⁻²)', '2DEG (10¹³ cm⁻²)')); a.legend(frameon=False, fontsize=10)
    a = ax[1]; al = ['GaAs\npHEMT', T('silisyum\nMOSFET', 'silicon\nMOSFET'), 'GaN\nHEMT']; v = [.25, 1., 1.0]; x = np.linspace(.05, .4, 100); a.plot(100*x, [hemt(k, 20)[0]/1e13 for k in x], color=GR, lw=2, ls='--', label=T('arayüz yükü', 'interface charge')); a.plot(100*x, [hemt(k, 20)[1]/1e13 for k in x], color=COB, lw=2.3, label=T('2DEG, 20 nm engel', '2DEG, 20 nm barrier')); a.set_xlabel('Al (%)'); a.set_ylabel('10¹³ cm⁻²'); a.legend(frameon=False, fontsize=10); fmt(*ax); out(fig, 't1-07-ns')
