"""P1-06 şekilleri: dersin örneği (50 MHz, 40 MHz hata, 100 MHz/V) açık ve kapalı döngüde; 2w bileşeni atılmazsa ne olur."""
from ortak import *
import math
F0, DF, KV = 50e6, 40e6, 2*np.pi*100e6


def avg(t, d=DF, kv=KV, A=.5):
    """2w terimi atılmış, süzgeci çok geniş döngü: dphi/dt = dw - kv*A*sin(phi)."""
    y = np.zeros_like(t); h = t[1] - t[0]; f = lambda p: 2*np.pi*d - kv*A*math.sin(p)
    for i in range(1, len(t)):
        p = y[i - 1]; k1 = f(p); k2 = f(p + h/2*k1); y[i] = p + h*k2
    return y


def full(fin, fp, T_, dt=2e-11, d=DF, kv=KV):
    """Bütün terimlerle mikser + RC + VCO."""
    n = int(T_/dt); po = vc = 0.; a = 1 - math.exp(-2*np.pi*fp*dt); V = np.zeros(n); E = np.zeros(n); w = 2*np.pi*fin; w0 = 2*np.pi*(fin - d)
    for i in range(n):
        pi_ = w*i*dt; V[i] = vc; E[i] = pi_ - po; vc += a*(math.sin(pi_)*math.cos(po) - vc); po += (w0 + kv*vc)*dt
    return np.arange(n)*dt, V, E


if __name__ == '__main__':
    t = np.linspace(0, 60e-9, 6001); dw = 2*np.pi*DF; L = dw*t; P1 = dw*t - KV/2/dw*(1 - np.cos(dw*t)); C = avg(t); tn = t*1e9
    fig, (a, b) = plt.subplots(2, 1, figsize=(8.6, 6.2), sharex=True)
    for y, c, l in ((L, COB, T('PD tek başına', 'PD alone')), (P1, GR, T('VCO bir kez sürülmüş (döngü açık)', 'VCO driven once (loop open)')), (C, ACC, T('kapalı döngü', 'closed loop'))): a.plot(tn, y/2/np.pi, color=c, lw=2.2, label=l); b.plot(tn, .5*np.sin(y), color=c, lw=2)
    a.set_ylabel(r'$\phi_e/2\pi$'); b.set_ylabel(r'$V_c$ (V)'); b.set_xlabel(T('zaman (ns)', 'time (ns)')); a.legend(frameon=False, fontsize=10); a.axhline(.1476, color=ACC, lw=.8, ls='--'); b.axhline(.4, color=ACC, lw=.8, ls='--'); fmt(a, b); out(fig, 'p1-06-adim')
    fig, ax = plt.subplots(1, 2, figsize=(9.8, 3.8), sharey=True)
    for q, fin in zip(ax, (50e6, 1e9)):
        tt, V, E = full(fin, 150e6, 120e-9); m = tt > 80e-9; q.plot(tt*1e9, V, color=GR, lw=.9, label=T('bütün terimler', 'all terms')); q.plot(tn, .5*np.sin(C), color=ACC, lw=2, label=T('2ω atılmış', '2ω removed')); q.plot([60, 120], [.4, .4], color=ACC, lw=2); q.set_title(T('giriş ', 'input ') + (f'{fin/1e6:g} MHz' if fin < 1e9 else '1 GHz'), fontsize=11); q.set_xlabel(T('zaman (ns)', 'time (ns)')); q.set_xlim(0, 120); print(fin, 'faz/2pi ort', E[m].mean()/2/np.pi, 'Vc ort', V[m].mean(), 'tepe', (V[m].max() - V[m].min())/2, 'faz dalga der', np.degrees(np.ptp(E[m])/2))
    ax[0].set_ylabel(r'$V_c$ (V)'); ax[0].legend(frameon=False, fontsize=10, loc='lower right'); fmt(*ax); out(fig, 'p1-06-tam')
    if LANG == 'tr':
        pe = math.asin(.8); print('phie', pe, pe/2/np.pi, np.degrees(pe), 'son', C[-1]/2/np.pi, '%1 sure ns', tn[np.argmax(C > .99*pe)], 'bant MHz', 50*.6); print('KV/2dw', KV/2/dw); t2 = np.linspace(0, 400e-9, 40001)
        for d in (45e6, 49e6, 49.9e6, 51e6): y = avg(t2, d); print(d, y[-1]/2/np.pi, 'sure', t2[np.argmax(y > .99*math.asin(min(1, d/50e6)))]*1e9)
