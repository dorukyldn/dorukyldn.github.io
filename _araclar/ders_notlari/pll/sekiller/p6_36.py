"""P6-36 şekilleri: üç katlı halkanın devresi, kapalı döngü kutupları ve üç kazançta zaman yanıtı. Zaman birimi kat zaman sabiti RC."""
from ortak import *
from p4_24 import gnd, res, cap


def nmos(a, x, y, c=BK, g=5):
    """Savak (x, y+4), kaynak (x, y-4), kapı ucu (x-g, y). Ok kaynakta."""
    a.plot([x, x, x - 2], [y + 4, y + 1.8, y + 1.8], color=c, lw=1.6); arr(a, (x - 2, y - 1.8), (x, y - 1.8), c=c, lw=1.3); a.plot([x, x], [y - 1.8, y - 4], color=c, lw=1.6)
    a.plot([x - 2, x - 2], [y - 2.6, y + 2.6], color=c, lw=2); a.plot([x - 2.9, x - 2.9], [y - 2.2, y + 2.2], color=c, lw=2); a.plot([x - g, x - 2.9], [y, y], color=c, lw=1.6)


def pmos(a, x, y, c=BK, g=5, s=1):
    """Kaynak (x, y+4), savak (x, y-4), kapı ucu (x-s*g, y). Ok kaynakta."""
    arr(a, (x, y + 1.8), (x - 2*s, y + 1.8), c=c, lw=1.3); a.plot([x, x], [y + 4, y + 1.8], color=c, lw=1.6); a.plot([x - 2*s, x, x], [y - 1.8, y - 1.8, y - 4], color=c, lw=1.6)
    a.plot([x - 2*s]*2, [y - 2.6, y + 2.6], color=c, lw=2); a.plot([x - 2.9*s]*2, [y - 2.2, y + 2.2], color=c, lw=2); a.plot([x - g*s, x - 2.9*s], [y, y], color=c, lw=1.6)


def halka(A, f, n=3, T=60., dt=.002, x0=.02):
    """tau dx_i/dt = -x_i - f(A x_{i-1})."""
    m = int(T/dt); x = np.zeros(n); x[0] = x0; X = np.zeros((m, n))
    for i in range(m): x = x + dt*(-x - f(A*np.roll(x, 1))); X[i] = x
    return np.arange(m)*dt, X


def frek(t, y):
    """Son yarıdaki yükselen sıfır geçişlerinden frekans."""
    k = np.nonzero((y[:-1] < 0) & (y[1:] >= 0))[0]; k = k[k > len(y)//2]; z = t[k] - y[k]*(t[1] - t[0])/(y[k + 1] - y[k]); return (len(z) - 1)/(z[-1] - z[0])


if __name__ == '__main__':
    fig, a = canvas(9, 3.7, 100, 41); L = lambda *p: arr(a, *p, ok=False)
    for i in range(3):
        x = 18 + 28*i; L((x, 38), (x, 35)); a.plot([x - 3, x + 3], [38, 38], color=BK, lw=1.6); txt(a, x + 5, 38.4, '$V_{DD}$', ha='left', fs=9.5); res(a, x, 35, 8, '$R$'); L((x, 27), (x, 17)); nmos(a, x, 13); L((x, 9), (x, 7)); gnd(a, x, 7); dot(a, x, 22); L((x, 22), (x + 18, 22)); L((x + 9, 22), (x + 9, 14)); dot(a, x + 9, 22); cap(a, x + 9, 14, '$C$'); L((x + 9, 12.7), (x + 9, 7)); gnd(a, x + 9, 7); txt(a, x + 2, 24.4, f'$V_{i + 1}$', COB, ha='left')
        if i < 2: L((x + 18, 22), (x + 18, 13), (x + 23, 13))
    L((92, 22), (92, 2), (8, 2), (8, 13), (13, 13)); out(fig, 'p6-36-devre', False)
    fig, ax = plt.subplots(1, 2, figsize=(9.4, 4), gridspec_kw=dict(width_ratios=[1, 1.35])); r = np.exp(1j*np.pi*np.array([1, 3, 5])/3)
    for A, c, m in ((1.6, GR, 'o'), (2, COB, 's'), (2.4, ACC, '^')): p = -1 + A*r; ax[0].plot(p.real, p.imag, m, color=c, ms=8, label='$A_0$ = ' + dec(A)); print(A, p)
    A = np.linspace(0, 3, 50); [ax[0].plot((-1 + A*k).real, (-1 + A*k).imag, color=GR, lw=1, ls=':') for k in r]; ax[0].axvline(0, color=BK, lw=1); ax[0].axhline(0, color=BK, lw=.8); ax[0].set_xlabel('Re($s$)/$\\omega_p$'); ax[0].set_ylabel('Im($s$)/$\\omega_p$'); ax[0].legend(frameon=False, loc='upper left', fontsize=9.5); ax[0].set_xlim(-4, 1)
    for k, (A, c) in enumerate(((1.6, GR), (2, COB), (2.4, ACC))): t, X = halka(A, np.tanh if A > 2 else (lambda v: v), T=40, x0=.3); ax[1].plot(t, X[:, 0] - 1.6*k, color=c, lw=1.7); ax[1].text(41, -1.6*k, '$A_0$ = ' + dec(A), color=c, va='center', fontsize=10)
    ax[1].set_xlim(0, 50); ax[1].set_xlabel(T('zaman / $RC$', 'time / $RC$')); fmt(*ax); ax[1].set_yticks([]); out(fig, 'p6-36-kutup')
    for A in (2.05, 2.4, 3, 5, 10, 100): t, X = halka(A, np.tanh); print('A0', A, 'w/wp', 2*np.pi*frek(t, X[:, 0]), 'dogrusal', A*np.sqrt(3)/2, 'genlik', X[len(t)//2:, 0].max())
    print('sert sinir', 2*np.pi/(6*np.log((1 + 5**.5)/2)))
    for n in (3, 5, 7, 9): print(n, 'A0', 1/np.cos(np.pi/n), 'w/wp', np.tan(np.pi/n))
