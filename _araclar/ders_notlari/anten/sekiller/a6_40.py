"""A6-40 şekilleri: heliksin ölçüleri (açılmış sarım üçgeni) ve çevreye göre ışıma kipleri (moment yöntemi, sonsuz toprak)."""
from ortak import *
from heliks import *

if __name__ == '__main__':
    fig, a = canvas(10, 3.3, 10, 3.3); t = np.linspace(0, 5, 900); x = .55 + .82*t - .18*np.sin(2*np.pi*t); y = 1.75 + .95*np.cos(2*np.pi*t); on = np.cos(2*np.pi*t + np.pi/2) > 0
    a.plot(x, y, color=COB, lw=2.6); a.plot([.4, .4], [.45, 3.05], color=BK, lw=4); a.plot([.4, 5.3], [1.75]*2, color=GR, lw=1, ls='--')
    i, j = np.argmin(abs(t - 2)), np.argmin(abs(t - 3)); a.annotate('', (x[i], 2.95), (x[j], 2.95), arrowprops=dict(arrowstyle='<->', color=ACC, lw=1.5)); txt(a, (x[i] + x[j])/2, 3.15, 'S', ACC, fs=13); a.annotate('', (5.15, .8), (5.15, 2.7), arrowprops=dict(arrowstyle='<->', color=BK, lw=1.4)); txt(a, 5.38, 1.95, 'D', fs=13); txt(a, 2.7, .4, T('heliks ekseni', 'helix axis'), GR, fs=10.5)
    p = np.array([(6.3, .8), (9.2, .8), (9.2, 2.1)]); a.plot(*np.r_[p, p[:1]].T, color=COB, lw=2); txt(a, 7.8, .45, 'C = πD', fs=13); txt(a, 9.45, 1.45, 'S', ACC, fs=13); txt(a, 7.6, 1.75, 'L', fs=13); txt(a, 7.35, 1.02, 'α', fs=13); txt(a, 7.8, 2.75, T('açılmış bir sarım', 'one turn unrolled'), GR, fs=10.5); out(fig, 'a6-40-olcu', False)
    th = np.linspace(-np.pi/2, np.pi/2, 361); fig, b = plt.subplots(figsize=(7.2, 3.8)); s = np.tan(np.radians(13))
    for C, n, a_, c, ad in ((.05, 8, .0008, GR, 'C = 0,05 λ'), (1., 8, .005, COB, 'C = 1 λ'), (2., 4, .005, ACC, 'C = 2 λ')):
        T_, g = sonsuz(n, C, C*s, a_, 14 if C < 2 else 28, z0=.02 if C > .5 else C/14); I = T_.coz(C0, g); D = 2*T_.yon(C0, I, th, 0.)[0]; D2 = 2*T_.yon(C0, I, th, np.pi/2)[0]; D = (D + D2)/2; print(C, 'en büyük', 10*np.log10(D.max()), np.degrees(th[D.argmax()]), 'eksen', 10*np.log10(D[180] + 1e-9), 'Z', 1/I[g]/2); b.plot(np.degrees(th), 10*np.log10(D + 1e-4), color=c, lw=2.3, label=ad if LANG == 'tr' else ad.replace(',', '.'))
    b.set_ylim(-20, 14); b.set_xlim(-90, 90); b.set_xlabel(T('eksenden açı (°)', 'angle from the axis (°)')); b.set_ylabel(T('yönlülük (dB)', 'directivity (dB)')); b.legend(frameon=False, fontsize=10, loc='lower left', ncol=3, bbox_to_anchor=(0, 1.0)); fmt(b); out(fig, 'a6-40-kipler')
