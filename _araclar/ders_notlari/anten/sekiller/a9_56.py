"""A9-56 şekilleri: iletken düzlem üstünde kısa dipolün yönlülüğü ve ışıma direnci; sonlu düzlem reflektörde kazanç ve ön/arka oranı."""
from ortak import *
from reflektor import dusey, yatay, izgara, kazanc

if __name__ == '__main__':
    fig, ax = plt.subplots(1, 2, figsize=(10.4, 3.8)); a, b = ax; h = np.linspace(.004, 1, 800); D, R = dusey(h); E, Q = yatay(h)
    a.plot(h, D, color=COB, lw=2.4, label=T('düşey dipol', 'vertical dipole')); a.plot(h, E, color=ACC, lw=2.4, label=T('yatay dipol', 'horizontal dipole')); a.set_ylim(0, 9.5); a.set_xlim(0, 1); a.set_xlabel(T('yükseklik h / λ', 'height h / λ')); a.set_ylabel(T('yönlülük (sayı)', 'directivity (ratio)')); a.legend(frameon=False, fontsize=10, loc='lower right')
    b.plot(h, 2*R, color=COB, lw=2.4); b.plot(h, Q, color=ACC, lw=2.4); b.axhline(1, color=GR, lw=1, ls='--'); b.set_ylim(0, 2.2); b.set_xlim(0, 1); b.set_xlabel(T('yükseklik h / λ', 'height h / λ')); b.set_ylabel(T('ışıma direnci / serbest uzaydaki', 'radiation resistance / free space')); fmt(*ax); fig.subplots_adjust(wspace=.27); out(fig, 'a9-56-yukseklik')
    W = np.array([.2, .3, .4, .5, .6, .75, .9, 1, 1.25, 1.5, 1.75, 2]); K = []
    for w in W: q, I, Z = izgara(180, w/2, 1., .25, min(.1, w/4)); K.append(kazanc(q, I)); print(w, K[-1], Z)
    K = np.array(K); fig, ax = plt.subplots(1, 2, figsize=(10.4, 3.6)); a, b = ax; a.plot(W, K[:, 0], 'o-', color=COB, lw=2.2, ms=5); a.axhline(7.46, color=GR, lw=1.4, ls='--'); txt(a, .55, 7.75, T('sonsuz düzlem', 'infinite plane'), GR); a.set_ylim(4, 9); a.set_xlabel(T('reflektör genişliği W / λ', 'reflector width W / λ')); a.set_ylabel(T('kazanç (dBi)', 'gain (dBi)'))
    b.plot(W, K[:, 1], 'o-', color=ACC, lw=2.2, ms=5); b.set_ylim(0, 30); b.set_xlabel(T('reflektör genişliği W / λ', 'reflector width W / λ')); b.set_ylabel(T('ön/arka oranı (dB)', 'front-to-back ratio (dB)')); fmt(*ax); fig.subplots_adjust(wspace=.27); out(fig, 'a9-56-boyut')
