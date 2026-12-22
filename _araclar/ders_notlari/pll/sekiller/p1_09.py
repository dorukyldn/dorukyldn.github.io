"""P1-09 şekilleri: Tip I/II/III döngülerin faz basamağı, frekans basamağı ve frekans rampasına yanıtı; Tip II'nin rampa sınırı. Zaman birimi 1/(2pi 1 MHz)."""
from ortak import *
import math
W = {1: (1, 0, 0), 2: tuple(np.array([4, 1, 0])/math.sqrt(17)), 3: tuple(np.array([25, 10, 1])/26)}   # e, int e, int int e katsayıları; |LG(j1)|=1
TU = 1/(2*np.pi)                       # µs


def sim(tip, fi, T_, dp=0., sine=False, n=20000):
    """fi(t): giriş frekansı sapması (birim 1 MHz). phi_e döndürür."""
    a, b, c = W[tip]; h = T_/n; p, i1, i2 = dp, 0., 0.; g = math.sin if sine else (lambda x: x); Y = np.zeros(n)
    F = lambda t, p, i1, i2: (fi(t) - a*g(p) - b*i1 - c*i2, g(p), i1)
    for k in range(n):
        Y[k] = p; t = k*h; q = F(t, p, i1, i2); r = F(t + h/2, p + h/2*q[0], i1 + h/2*q[1], i2 + h/2*q[2]); p += h*r[0]; i1 += h*r[1]; i2 += h*r[2]
    return np.linspace(0, T_, n, endpoint=False)*TU, Y


if __name__ == '__main__':
    IN = [(T('faz basamağı 0,1 rad', '0.1 rad phase step'), lambda t: 0., .1), (T('frekans basamağı 100 kHz', '100 kHz frequency step'), lambda t: .1, 0.), (T('rampa 0,1 MHz/µs', 'ramp 0.1 MHz/µs'), lambda t: .1*TU*t, 0.)]
    fig, ax = plt.subplots(1, 3, figsize=(10.4, 3.7))
    for q, (n, fi, dp) in zip(ax, IN):
        for tip, c in zip((1, 2, 3), (GR, COB, ACC)): t, y = sim(tip, fi, 25, dp); q.plot(t, np.degrees(y), color=c, lw=2, label=T('Tip ', 'Type ') + 'I'*tip); print(n, tip, 'son', np.degrees(y[-1]), 'min', np.degrees(y.min()))
        q.set_title(n, fontsize=10.5); q.set_xlabel(T('zaman (µs)', 'time (µs)')); q.axhline(0, color=GR, lw=.7, ls=':')
    ax[0].set_ylabel(T('faz hatası (°)', 'phase error (°)')); ax[0].legend(frameon=False, fontsize=10); fmt(*ax); fig.tight_layout(); out(fig, 'p1-09-tepki')
    fig, a = plt.subplots(figsize=(7.8, 4))
    for R, c in ((.33, GR), (1., COB), (1.45, '#7a5cff'), (1.6, ACC)):
        t, y = sim(2, lambda x: R*TU*x, 60, 0, True); a.plot(t, np.degrees(y), color=c, lw=2, label=f'{dec(R)} MHz/µs'); print('rampa', R, np.degrees(y[-1]), 'kuram', np.degrees(math.asin(min(1, R*TU/W[2][1]))), 'dogrusal', np.degrees(R*TU/W[2][1]))
    a.set_ylim(0, 270); a.set_yticks([0, 90, 180, 270]); a.axhline(90, color=GR, lw=.8, ls=':'); a.set_xlabel(T('zaman (µs)', 'time (µs)')); a.set_ylabel(T('faz hatası (°)', 'phase error (°)')); a.legend(frameon=False, title=T('rampa hızı', 'ramp rate')); fmt(a); out(fig, 'p1-09-rampa'); print('sinir', W[2][1]/TU)
    print('tip3 PM', -270 + 2*np.degrees(math.atan(5)) + 180, 'kazanc payi', (2/.008)/26)
