"""P6-39 şekilleri: evirici eğrisi, üç eviricili halkanın başlaması, dört eviricinin kilitlenmesi. Karesel MOS: beta 500 uA/V^2, |VT| 0,45 V, lambda 0,1; düğüm başına 10 fF."""
from ortak import *
B, VT, LM, C0, VDD = 500e-6, .45, .1, 10e-15, 1.8


def idm(vgs, vds): vo = np.maximum(vgs - VT, 0.); vds = np.maximum(vds, 0.); return B*np.where(vds < vo, vo*vds - vds*vds/2, vo*vo/2)*(1 + LM*vds)


def evir(vi, vo, vdd): return idm(vdd - vi, vdd - vo) - idm(vi, vo)


def halka(vdd, n=3, C=C0, T=2e-9, dt=1e-13, x0=None, I0=None):
    """vdd, C, I0: parametre dizisi (m,). Çıktı t, X[adım, m, n]. I0: her eviricide yukarı ve aşağı akım sınırı."""
    vdd = np.atleast_1d(np.asarray(vdd, float)); C = np.broadcast_to(np.asarray(C, float), vdd.shape); m = len(vdd); x = np.zeros((m, n)); x[:, 1::2] = vdd[:, None] if x0 is None else x[:, 1::2]
    if x0 is not None: x[:] = x0
    K = int(T/dt); X = np.zeros((K, m, n)); V = vdd[:, None]
    for k in range(K):
        vi = np.roll(x, 1, 1); ip, im = idm(V - vi, V - x), idm(vi, x)
        if I0 is not None: q = np.asarray(I0)[:, None]; ip, im = np.minimum(ip, q), np.minimum(im, q)
        x = x + dt*(ip - im)/C[:, None]; X[k] = x
    return np.arange(K)*dt, X


def frek(t, y, v):
    y = y - v; k = np.nonzero((y[:-1] < 0) & (y[1:] >= 0))[0]; k = k[k > len(y)*.4]; z = t[k] - y[k]*(t[1] - t[0])/(y[k + 1] - y[k]); return (len(z) - 1)/(z[-1] - z[0])


if __name__ == '__main__':
    vi = np.linspace(0, VDD, 1801); lo, hi = np.zeros_like(vi), np.full_like(vi, VDD)
    for _ in range(50): md = (lo + hi)/2; s = evir(vi, md, VDD) > 0; lo, hi = np.where(s, md, lo), np.where(s, hi, md)
    g = np.gradient(lo, vi); gm = 2*B*(VDD/2 - VT)*(1 + LM*VDD/2); gd = 2*B/2*(VDD/2 - VT)**2*LM; print('kazanc', g.min(), 'gm uS', gm*1e6, 'gds', gd*1e6, gm/gd, 'baslangic GHz', np.sqrt(3)/2*gm/C0/2/np.pi/1e9, 'buyume tau ps', 1/((gm/2 - gd)/C0)*1e12)
    fig, a = plt.subplots(figsize=(4.8, 3.6)); a.plot(vi, lo, color=COB, lw=2.4); a.plot(vi, vi, color=GR, ls=':', lw=1.3); a.plot([VDD/2], [VDD/2], 'o', color=ACC, ms=8); a.set_xlabel(T('giriş (V)', 'input (V)')); a.set_ylabel(T('çıkış (V)', 'output (V)')); fmt(a); out(fig, 'p6-39-egri')
    t, X = halka(VDD, 3, T=1.2e-9, x0=np.array([.9001, .9, .9])); f = frek(t, X[:, 0, 0], .9); print('f GHz', f/1e9, 'td ps', 1/6/f*1e12); t4, Y = halka(VDD, 4, T=1.2e-9, x0=np.array([.9001, .9, .9, .9]))
    fig, ax = plt.subplots(2, 1, figsize=(8.4, 4.8), sharex=True); cs = (COB, ACC, '#2a9d5c', '#a06cd5')
    for i in range(3): ax[0].plot(t*1e12, X[:, 0, i], color=cs[i], lw=1.8, label='ABC'[i])
    for i in range(4): ax[1].plot(t4*1e12, Y[:, 0, i], color=cs[i], lw=1.8, label='ABCD'[i], ls='-' if i < 2 else '--')
    for q, s in zip(ax, (T('3 evirici (V)', '3 inverters (V)'), T('4 evirici (V)', '4 inverters (V)'))): q.set_ylabel(s); q.legend(frameon=False, ncol=1, loc='center left', bbox_to_anchor=(1, .5))
    ax[1].set_xlabel(T('zaman (ps)', 'time (ps)')); fmt(*ax); out(fig, 'p6-39-baslama')
    # akım ve güç
    for n in (3, 5, 7, 9): t, Z = halka(VDD, n, T=2.5e-9); fn = frek(t, Z[:, 0, 0], .9); print(n, 'f GHz', fn/1e9, 'td', 1/2/n/fn*1e12)
