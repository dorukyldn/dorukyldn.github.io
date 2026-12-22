"""A5-37 şekilleri: seri beslemeli yama dizisinin iletim hattı modeli; kenar gerilimleri ve hüzme (ortadan besleme)."""
from ortak import *


def seri(N, x, bes, G=.0025, Zp=12., Zh=100., Qk=150., ee_=2.1):
    """N yama + λ/2 hatlar, x = f/f0; bes: beslenen yama. → (kenar konumları (λ0), kenar gerilimleri, giriş empedansı)."""
    n = 2*N; Y = np.zeros((n, n), complex); g = np.pi*x*(1/2/Qk + 1j)
    for i in range(n - 1): Z = Zp if i % 2 == 0 else Zh; s, c = 1/Z/np.sinh(g), 1/Z/np.tanh(g); Y[i, i] += c; Y[i + 1, i + 1] += c; Y[i, i + 1] -= s; Y[i + 1, i] -= s
    Y += np.eye(n)*G; I = np.zeros(n); I[2*bes] = 1; V = np.linalg.solve(Y, I); return np.arange(n)*.5/np.sqrt(ee_), V, V[2*bes]


def huzme(p, V, x, th):
    """E düzlemi: kenar yarıkları; işaret, komşu kenarlarda gerilimin ters olmasını karşılar."""
    s = (-1.)**np.arange(len(V)); return abs(np.exp(2j*np.pi*x*np.sin(np.radians(th))[:, None]*p)@(V*s))


if __name__ == '__main__':
    th = np.linspace(-60, 60, 4801); N = 11; fig, ax = plt.subplots(1, 2, figsize=(10.4, 3.7)); rf = huzme(*seri(N, 1., 5)[:2], 1., np.array([0.]))[0]
    for q in (1e9, 150., 60.):
        p, V, z = seri(N, 1., 5, Qk=q); h = huzme(p, V, 1., th); h /= h.max(); m = abs(th) > 9; print('Q', q, 'uç/orta', abs(V[0]/V[10]), 'yan', 20*np.log10(h[m].max()), 'Rin', z)
    for x, c in ((1., COB), (1.02, BK), (1.04, ACC)):
        p, V, z = seri(N, x, 5); a = abs(V); a = a/a.max(); ax[0].plot(np.arange(1, 2*N, 2)/2 + .5, a[::2], 'o-', color=c, lw=2, ms=5); h = huzme(p, V, x, th); e = 20*np.log10(h/h.max() + 1e-6); ax[1].plot(th, e, color=c, lw=2.1, label=T('merkez', 'centre') if x == 1 else f'+{(x - 1)*100:.0f}%' if LANG == 'en' else f'+%{(x - 1)*100:.0f}'); i0 = np.argmin(abs(th)); print(x, 'dik yön / en büyük', e[i0], 'tepe', th[h.argmax()], 'uç/orta', a[0]/a[10], 'faz uç', np.degrees(np.angle(V[0]/V[10])))
    ax[0].set_ylim(0, 1.05); ax[0].set_xlabel(T('yama sırası', 'patch number')); ax[0].set_ylabel(T('kenar gerilimi (bağıl)', 'edge voltage (relative)')); ax[1].set_ylim(-30, 0); ax[1].set_xlim(-60, 60); ax[1].set_xlabel(T('dik yönden açı (°)', 'angle from broadside (°)')); ax[1].set_ylabel(T('bağıl güç (dB)', 'relative power (dB)')); ax[1].legend(frameon=False, fontsize=10, loc='upper right'); fmt(*ax); fig.subplots_adjust(wspace=.25); out(fig, 'a5-37-seri')
    fig, a = canvas(9.2, 1.9, 9.2, 1.9)
    for i in range(5):
        x = .5 + 1.75*i; a.fill([x, x + .95, x + .95, x], [.45, .45, 1.45, 1.45], color=COB, alpha=.25, lw=0); a.plot([x, x + .95, x + .95, x, x], [.45, .45, 1.45, 1.45, .45], color=COB, lw=1.8); txt(a, x + .15, 1.2, '+', fs=14); txt(a, x + .8, 1.2, '−', fs=14)
        if i < 4: a.plot([x + .95, x + 1.75], [.95, .95], color=COB, lw=4); txt(a, x + 1.35, .62, 'λ/2', fs=11)
    dot(a, .5 + 3.5 + .3, .8, ACC); out(fig, 'a5-37-duzen', False)
