"""Q1-07 şekilleri: giyinmiş düzeyler, yavaş tarama ile çevirme, yoğunluk matrisi. Yardımcı: tarama()."""
from q1_06 import *


def tarama(Om, D0, D1, Ts, n=4000):
    """H/hbar = [[0, Om/2], [Om/2, -D(t)]]; D doğrusal taranır; g'den başlar."""
    h = Ts/n; p = np.array([1, 0], complex); o = [p]
    for k in range(n):
        d = D0 + (D1 - D0)*(k + .5)/n; W = np.hypot(d, Om) + 1e-30; c, s = np.cos(W*h/2), np.sin(W*h/2)/W; f = np.exp(1j*d*h/2); p = f*np.array([(c - 1j*s*d)*p[0] - 1j*s*Om*p[1], -1j*s*Om*p[0] + (c + 1j*s*d)*p[1]]); o.append(p)
    return np.array(o)


if __name__ == '__main__':
    fig, ax = plt.subplots(1, 2, figsize=(10, 4.1)); D = np.linspace(-5, 5, 600); W = np.sqrt(1 + D*D); a = ax[0]; a.plot(D, 0*D, color=GR, lw=1.2, ls='--'); a.plot(D, -D, color=GR, lw=1.2, ls='--'); a.plot(D, (-D + W)/2, color=ACC, lw=2.5); a.plot(D, (-D - W)/2, color=COB, lw=2.5)
    a.annotate('', (0, .5), (0, -.5), arrowprops=dict(arrowstyle='<->', color=BK, lw=1.4, shrinkA=0, shrinkB=0)); a.text(.25, .75, r'$\hbar\Omega$', fontsize=13); a.text(-4.8, 3.3, r'$|e\rangle$', fontsize=13); a.text(-4.8, -.95, r'$|g\rangle$', fontsize=13); a.text(4.1, -3.2, r'$|e\rangle$', fontsize=13); a.text(4.1, .5, r'$|g\rangle$', fontsize=13); a.set_ylabel(T(r'enerji, $E/\hbar\Omega$', r'energy, $E/\hbar\Omega$')); a.set_xlabel(r'$\Delta/\Omega$'); a.margins(x=0)
    r = np.linspace(.4, 1.6, 41); O = 2*np.pi*25e6; al = 2*4.4/np.pi*2*np.pi*0 + np.pi*O**2/(2*7); Ts = 12*O/al; y = np.array([abs(tarama(O*k, -6*O, 6*O, Ts)[-1, 1])**2 for k in r]); b = ax[1]; b.plot(r, np.sin(np.pi*r/2)**2, color=GR, lw=2.2, label=T('π darbesi', 'π pulse')); b.plot(r, y, color=COB, lw=2.5, label=T('yavaş tarama', 'slow sweep')); b.set_ylim(0, 1.25); b.legend(frameon=False, ncol=2, loc='upper center'); b.set_xlabel(T('sürüş genliği / hedef genlik', 'drive amplitude / target amplitude')); b.set_ylabel(T('çevrilen pay', 'inverted share')); b.margins(x=0); fmt(*ax); out(fig, 'q1-07-giyinmis')
    print('tarama süresi ns', Ts*1e9, 'genlik 0.8,1,1.2:', np.interp((.8, 1, 1.2), r, y), 'LZ', 1 - np.exp(-7), 'pi 0.8', np.sin(np.pi*.4)**2)
    # yoğunluk matrisi sağlaması: Bloch denklemi ile Schrödinger çözümü
    d, o = 2., 3.; H = np.array([[0, o/2], [o/2, -d]], complex); t = np.linspace(0, 2, 20001); p = evrim(H, np.array([1, 0], complex), t); ge = p[:, 0]*p[:, 1].conj(); u, v, w = 2*ge.real, (1j*(ge.conj() - ge)).real, abs(p[:, 1])**2 - abs(p[:, 0])**2; g = lambda f: np.gradient(f, t); print('Bloch denklemi farkı', abs(g(u) - d*v)[5:-5].max(), abs(g(v) + d*u + o*w)[5:-5].max(), abs(g(w) - o*v)[5:-5].max(), 'boy', np.ptp(u*u + v*v + w*w))
    for d in (-3., .7, 2.): e, V = np.linalg.eigh(np.array([[0, o/2], [o/2, -d]])); q = V[:, 1]; q = q*np.sign(q[0]); W = np.hypot(d, o); print('E+', e[1], (W - d)/2, 'tan (e/g)', q[1]/q[0], (W - d)/o, 'tan2', np.tan(2*np.arctan(q[1]/q[0])), o/d)
    print('ışık kayması: Om 10, D 100 MHz ->', (np.hypot(100, 10) - 100)/2, 100/400)
    fig, ax = plt.subplots(1, 2, figsize=(9.2, 3.5))
    for a, off, s in zip(ax, (.5, 0), (T('üst üste gelme', 'superposition'), T('yazı-tura karışımı', 'coin-toss mixture'))):
        for i in range(2):
            for j in range(2): k = .5 if i == j else off; a.add_patch(plt.Rectangle((j, 1 - i), .94, .94, fc=(COB if i == j else ACC), alpha=.75 if k else .08, ec='none')); a.text(j + .47, 1.47 - i, dec(k), ha='center', va='center', fontsize=15)
        a.set_xlim(-.3, 2.2); a.set_ylim(-.1, 2.35); a.set_aspect('equal'); a.axis('off'); a.set_title(s, fontsize=12.5)
        for i, n in enumerate(('g', 'e')): a.text(-.18, 1.47 - i, n, ha='center', va='center', fontsize=12, style='italic'); a.text(i + .47, 2.08, n, ha='center', va='center', fontsize=12, style='italic')
    out(fig, 'q1-07-yogunluk')
