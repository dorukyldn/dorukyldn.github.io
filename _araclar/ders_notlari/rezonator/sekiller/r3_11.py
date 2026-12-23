"""R3-11 şekilleri: ölçüm zinciri ve ısıl fotonlar, bant genişliği okuma hatası, ideal ve gerçekçi ölçüm."""
from r2_10 import *


def nT(Tk, f=F0): return 1/np.expm1(hP*f/(kB*Tk))


def olcum(f, p, tau=0., gur=0., rs=None):
    """p = (f0, QL, |Qc|, phi, Re A, Im A); tau: kablo gecikmesi (s), gur: her eksende gürültü."""
    f0, QL, Qc, phi, ar, ai = p; s = (ar + 1j*ai)*np.exp(-2j*np.pi*(f - f0)*tau)*(1 - QL/Qc*np.exp(1j*phi)/(1 + 2j*QL*(f/f0 - 1)))
    return s + gur*(rs.standard_normal(len(f)) + 1j*rs.standard_normal(len(f))) if gur else s


if __name__ == '__main__':
    # 1) zincir ve ısıl foton sayısı
    n = nT(300); L = [n]
    for t in (4, .1, .02): n = n/100 + .99*nT(t); L.append(n)
    print('foton', L, 'son yoksa', L[2], 'hepsi 60 dB 4K', nT(300)/1e6 + nT(4))
    fig, a = canvas(9.6, 4, 96, 40); K = ('300 K', '4 K', T('0,1 K', '0.1 K'), T('0,02 K', '0.02 K')); X = (10, 32, 54, 76)
    for x, k, v in zip(X, K, L): [a.plot([x + 11]*2, q, color=GR, lw=.8, ls=':') for q in ((3, 19), (24, 30.5), (35, 39))] if x < 76 else None; txt(a, x, 37, k, GR, 11.5)
    box(a, X[0], 20, 12, 26, 'VNA', fs=13)
    for x in X[1:]: box(a, x, 28, 10, 5, '20 dB', ACC, 11)
    for u, v in ((16, 27), (37, 49), (59, 71)): arr(a, (u, 28), (v, 28))
    arr(a, (81, 28), (88, 28), (88, 20.5)); box(a, 88, 17, 12, 7, T('çip', 'chip'), COB, 12); arr(a, (88, 13.5), (88, 9), (81, 9)); box(a, 76, 9, 10, 5, T('yalıtıcı', 'isolator'), BK, 10.5); arr(a, (71, 9), (37, 9)); box(a, 32, 9, 10, 5, T('kuvv.', 'amp.'), BK, 10.5); arr(a, (27, 9), (16, 9))
    for x, v in zip((21.5, 43, 65, 84.5), L): txt(a, x, 32.8, dec(float(f'{v:.2g}')) if v < 100 else f'{v:.0f}', COB, 11.5)
    txt(a, 48, 21.5, T('mavi: o noktadaki ısıl foton sayısı (6 GHz)', 'blue: number of thermal photons at that point (6 GHz)'), COB, 10.5); out(fig, 'r3-11-zincir')

    # 2) "-3 dB" ile "yarı derinlik"
    fig, a = plt.subplots(figsize=(8.6, 4)); x = np.linspace(-4, 4, 2001)
    for m, c in ((.1, COB), (.5, ACC), (.8, GR)):
        s = 1 - (1 - m)/(1 + 1j*x); a.plot(x, abs(s)**2, color=c, lw=2.2, label=T(f'dipte |$S_{{21}}$| = {dec(m)}', f'|$S_{{21}}$| = {dec(m)} at the bottom')); h = (1 + m*m)/2; a.plot([-1, 1], [h, h], 'o', color=c, ms=7)
        print(m, 'QL oranı', 1/np.sqrt(1 - 2*m*m) if m < .7 else None)
    a.axhline(.5, color=BK, lw=1, ls='--'); a.text(-3.9, .52, T('−3 dB çizgisi', '−3 dB line'), fontsize=10); a.set_xlabel(T('sapma (yarı bant genişliği birimiyle)', 'offset (in units of half the linewidth)')); a.set_ylabel(r'$|S_{21}|^2$'); a.margins(x=0); a.set_ylim(0, 1.25); a.legend(frameon=False, ncol=3, fontsize=9.5, loc='upper center'); fmt(a); out(fig, 'r3-11-genislik')

    # 3) ideal ve gerçekçi
    rs = np.random.default_rng(3); QL, Qc = 7e4, 1e5; f = F0 + np.linspace(-1, 1, 601)*1.2e6; I = olcum(f, (F0, QL, Qc, 0, 1, 0)); al = 1.1; R = olcum(f, (F0, QL, Qc, -.6, .8*np.cos(al), .8*np.sin(al)), 9e-8, .012, rs)
    fig, ax = plt.subplots(1, 2, figsize=(9.8, 4), gridspec_kw=dict(width_ratios=(1.35, 1)))
    for s, c, n in ((I, COB, T('ideal', 'ideal')), (R, ACC, T('gerçekçi', 'realistic'))): ax[0].plot((f - F0)/1e3, abs(s), color=c, lw=1.6, label=n); ax[1].plot(s.real, s.imag, color=c, lw=1.4)
    ax[0].axvline(0, color=GR, lw=.9, ls='--'); ax[0].margins(x=0); ax[0].set_ylim(0, 1.25); ax[0].legend(frameon=False, ncol=2, loc='upper left'); ax[0].set_xlabel(T('sapma (kHz)', 'offset (kHz)')); ax[0].set_ylabel(r'$|S_{21}|$'); ax[1].set_aspect('equal'); ax[1].axhline(0, color=GR, lw=.6); ax[1].axvline(0, color=GR, lw=.6); ax[1].set_xlabel(T('gerçel', 'real')); ax[1].set_ylabel(T('sanal', 'imaginary')); fmt(*ax); out(fig, 'r3-11-gercek')
    t = olcum(f, (F0, QL, Qc, -.6, 1, 0)); print('görünen dip kHz', (f[abs(t).argmin()] - F0)/1e3, 'bant', F0/QL/1e3, 'Qi', 1/(1/QL - 1/Qc))
