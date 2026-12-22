"""A2-11 şekilleri: toprak boyunun monopole etkisi (24 ışınsal telli toprak, moment yöntemi) ve monopol ailesi."""
from ortak import *
from mom import Tel, dipol, C0
F0 = 3e8; l = C0/F0; H = .235


def mono(R, nr=24, per=20): P = np.arange(nr)*2*np.pi/nr; return Tel([([(0, 0, 0), (0, 0, H*l)], 12, 1e-3*l)] + [([(0, 0, 0), (R*l*np.cos(p), R*l*np.sin(p), 0)], max(3, int(R*per)), 2e-3*l) for p in P])


if __name__ == '__main__':
    fig = plt.figure(figsize=(10, 3.9)); a = fig.add_subplot(121, projection='polar'); b = fig.add_subplot(122); th = np.radians(np.arange(1, 180, 1.))
    Rr = np.r_[np.arange(.05, .5, .05), np.arange(.5, .8, .05)]; Z = []
    for R in Rr:
        t = mono(R); i = t.dugum((0, 0, H*l/12)); I = t.coz(F0, i); Z.append(1/I[i])
        for q, c, n in ((.1, GR, '0,1λ'), (.5, COB, '0,5λ'), (.75, ACC, '0,75λ')):
            if abs(R - q) < 1e-6: D, _ = t.yon(F0, I, th, 0*th, 41, 48); D = 10*np.log10(D); print(n, 'maks', D.max(), 'yükseklik', 90 - np.degrees(th[D.argmax()]), 'ufuk', D[89]); y = np.maximum(D, -20) + 20; a.plot(np.r_[th, 2*np.pi - th[::-1]], np.r_[y, y[::-1]], color=c, lw=2, label=n if LANG == 'tr' else n.replace(',', '.'))
    D = 10*np.log10(3.28*(np.cos(np.pi/2*np.cos(th))/np.sin(th))**2 + 1e-9); D[th > np.pi/2] = -40; y = np.maximum(D, -20) + 20; a.plot(np.r_[th, 2*np.pi - th[::-1]], np.r_[y, y[::-1]], color=BK, lw=1.4, ls='--', label=T('sonsuz', 'infinite'))
    a.set_theta_zero_location('N'); a.set_theta_direction(-1); a.set_rlim(0, 26); a.set_rticks([0, 10, 20]); a.set_yticklabels(['', '−10', '0 dB'], fontsize=8.5); a.set_xticks(np.radians(range(0, 360, 45))); a.tick_params(labelsize=9); a.legend(frameon=False, fontsize=9.5, title=T('toprak yarıçapı', 'ground radius'), loc='center left', bbox_to_anchor=(1.08, .5))
    Z = np.array(Z); b.plot(Rr, Z.real, color=COB, lw=2.3, label='R'); b.plot(Rr, Z.imag, color=ACC, lw=2.3, label='X'); t = dipol(2*H*l, 1e-3*l, 40); z = t.Zg(F0, t.dugum((0, 0, 0)))/2; print('sonsuz', z, dict(zip(np.round(Rr, 2), np.round(Z, 1)))); b.axhline(z.real, color=COB, lw=1, ls='--'); b.axhline(z.imag, color=ACC, lw=1, ls='--'); b.set_ylim(-140, 60); b.set_xlabel(T('toprak yarıçapı / λ', 'ground radius / λ')); b.set_ylabel('Ω'); b.legend(frameon=False, fontsize=10, loc='lower right'); fmt(b); fig.subplots_adjust(wspace=.55); out(fig, 'a2-11-toprak')
    print('koni', [(q, 60*np.log(1/np.tan(np.radians(q/4)))) for q in (30, 60, 90, 94, 120)]); print('formül', [(r, .24*3e5/(90 + r)) for r in (.5, 5, 10)])
