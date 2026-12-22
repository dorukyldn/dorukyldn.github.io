"""A3-15 şekilleri: iki yönsüz kaynağın örüntüleri; yönlülüğün ve karşılıklı empedansın aralıkla değişimi."""
from ortak import *
from dizi import dog
from mom import Tel, dipol, C0

if __name__ == '__main__':
    fig, ax = plt.subplots(1, 4, figsize=(11, 3.2), subplot_kw={'projection': 'polar'}); q = np.linspace(0, 360, 721)
    for a, (d, s, n) in zip(ax, ((.5, 0, 'd = λ/2,  δ = 0°'), (.5, 180, 'd = λ/2,  δ = 180°'), (.5, 90, 'd = λ/2,  δ = 90°'), (.25, 90, 'd = λ/4,  δ = 90°'))):
        e = abs(np.cos((2*np.pi*d*np.cos(np.radians(q)) + np.radians(s))/2)); a.plot(np.radians(q), e, color=COB, lw=2.2); a.fill(np.radians(q), e, color=COB, alpha=.1); a.plot([0, np.pi], [d/2, d/2], 'o', color=ACC, ms=5); a.set_rticks([.5, 1]); a.set_yticklabels([]); a.set_rlim(0, 1.02); a.set_xticks(np.radians(range(0, 360, 60))); a.tick_params(labelsize=8.5); a.set_title(n, fontsize=11, pad=12)
        P, D = dog([1, 1], d, np.radians(s)); print(d, s, 'D', D.max(), 'açı', P[D.argmax()])
    fig.subplots_adjust(wspace=.4); out(fig, 'a3-15-iki')
    fig, (a, b) = plt.subplots(1, 2, figsize=(10, 3.7)); x = np.linspace(.05, 2, 196)
    for s, c, n in ((0, COB, 'δ = 0°'), (180, ACC, 'δ = 180°')): y = [10*np.log10(dog([1, 1], d, np.radians(s), np.arange(0, 180.1, .5))[1].max()) for d in x]; a.plot(x, y, color=c, lw=2.2, label=n)
    a.axhline(10*np.log10(2), color=GR, lw=1, ls='--'); a.legend(frameon=False, fontsize=10); a.set_ylabel(T('iki yönsüz kaynağın D değeri (dB)', 'D of two isotropic sources (dB)')); a.set_xlabel('d / λ')
    f = 3e8; l = C0/f; L = .48*l; xs = np.r_[np.arange(.1, 2.01, .1)]; Z = []
    for d in xs: t = Tel([([(0, 0, -L/2), (0, 0, L/2)], 20, 1e-3*l), ([(d*l, 0, -L/2), (d*l, 0, L/2)], 20, 1e-3*l)]); i, j = t.dugum((0, 0, 0)), t.dugum((d*l, 0, 0)); I = t.coz(f, {i: 1., j: 0.}); Y11, Y21 = I[i], I[j]; Z.append(-Y21/(Y11**2 - Y21**2))
    Z = np.array(Z); print({round(d, 1): np.round(z, 1) for d, z in zip(xs, Z)}); b.plot(xs, Z.real, color=COB, lw=2.2, label='R₂₁'); b.plot(xs, Z.imag, color=ACC, lw=2.2, label='X₂₁'); b.axhline(0, color=GR, lw=1); b.set_xlabel('d / λ'); b.set_ylabel('Z₂₁ (Ω)'); b.legend(frameon=False, fontsize=10); fmt(a, b); fig.subplots_adjust(wspace=.28); out(fig, 'a3-15-aralik')
    for g, p in ((0, 0), (1, 0), (0, 10), (1, 10), (.5, 5)): v = 10**(g/20)*np.exp(1j*np.radians(p)); print('arka sızıntı', g, 'dB', p, 'der', 20*np.log10(abs(1 - v)/abs(1 + v) + 1e-9))
