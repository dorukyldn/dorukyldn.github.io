"""P1-08 şekilleri: tip ve derece örnekleri; döngü kazancı Bode'si ve frekans basamağına faz hatası."""
from ortak import *
M = 2*np.pi*1e6
# (ad, pay, payda) döngü kazancı katsayıları; hepsi 1 MHz birim kazanca ölçeklenir. s birimi: 2pi 1 MHz
RAW = [('I / 1', [1], [1, 0]), ('I / 2', [1], np.polymul([1, 0], [1/3, 1])), ('I / 3', [1], np.polymul(np.polymul([1, 0], [1/3, 1]), [1/8, 1])), ('II / 2', [4, 1], [1, 0, 0]), (T('II / 2, sıfırsız', 'II / 2, no zero'), [1], [1, 0, 0])]
S = [(n, np.array(a, float)/abs(np.polyval(a, 1j)/np.polyval(b, 1j)), np.array(b, float)) for n, a, b in RAW]
C = [GR, COB, '#7a5cff', ACC, BK]


def step(num, den, inp, t):
    """phi_e = inp/(1+LG); inp: 1/s^2 frekans basamağı. Kesirli açılım yerine kutup-artık (tek kutuplar)."""
    p = np.polyadd(num, den); nn = den; dd = np.polymul(p, [1] + [0]*inp)
    while abs(nn[-1]) < 1e-12 and abs(dd[-1]) < 1e-12: nn, dd = nn[:-1], dd[:-1]
    r = np.roots(dd); d1 = np.polyder(dd); return np.real(sum(np.polyval(nn, q)/np.polyval(d1, q)*np.exp(q*t) for q in r))


if __name__ == '__main__':
    f = np.logspace(-2, 2, 800); fig, (a, b) = plt.subplots(1, 2, figsize=(10.2, 4.1))
    for (n, x, y), c in zip(S[:4], C):
        g = np.polyval(x, 1j*f)/np.polyval(y, 1j*f); a.semilogx(f, 20*np.log10(abs(g)), color=c, lw=2, label=n); b.semilogx(f, np.degrees(np.unwrap(np.angle(g))) - (0 if np.angle(g[0]) < 0 and np.angle(g[0]) > -3.2 else 360*(np.angle(g[0]) > 0)), color=c, lw=2)
    a.axhline(0, color=GR, lw=.8, ls=':'); b.axhline(-180, color=GR, lw=.8, ls=':'); a.set_ylim(-80, 80); b.set_ylim(-275, -80); b.set_yticks([-270, -180, -90]); a.set_ylabel(T('döngü kazancı (dB)', 'loop gain (dB)')); b.set_ylabel(T('faz (°)', 'phase (°)')); a.legend(frameon=False, title=T('tip / derece', 'type / order'), fontsize=10)
    for q in (a, b): q.set_xlabel(T('frekans (MHz)', 'frequency (MHz)')); q.set_xticks([.01, .1, 1, 10, 100])
    fmt(a, b); out(fig, 'p1-08-bode')
    t = np.linspace(0, 16, 1600); fig, a = plt.subplots(figsize=(7.8, 4))
    for (n, x, y), c in zip(S, C): e = step(x, y, 2, t)*.1; a.plot(t/2/np.pi, np.degrees(e), color=c, lw=2 if c != BK else 1.3, label=n); print(n, 'PM', 180 + np.degrees(np.angle(np.polyval(x, 1j)/np.polyval(y, 1j))) % 360 - 360 if True else 0, 'son der', np.degrees(e[-1]), 'tepe', np.degrees(e.max()), 'kapalı kutup', np.roots(np.polyadd(x, y)))
    a.set_xlabel(T('zaman (µs)', 'time (µs)')); a.set_ylabel(T('faz hatası (°)', 'phase error (°)')); a.legend(frameon=False, title=T('tip / derece', 'type / order'), fontsize=9.5, ncol=1, loc='upper left', bbox_to_anchor=(1, 1)); fmt(a); out(fig, 'p1-08-hata')
