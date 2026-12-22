"""P2-13 şekilleri: yalnız oransal, yalnız integral ve oransal+integral yol; Tip II yakalama süresi. KPD=0,5 V/rad, KVCO=2pi 100 MHz/V, tau_p=tau_i."""
from ortak import *
import math
KV = 100.; KP = .5; FZ = 5.          # MHz/V, V/rad, sıfır frekansı MHz (tau = 1/(2pi FZ) µs); zaman µs


def pll(d, T_, gp=1., gi=1., h=1e-4, fz=FZ):
    """phi' = 2pi(d - KV Vc); Vc = gp Ve + Vi; Vi' = gi Ve/tau. (t, phi, Vp, Vi)"""
    tau = 1/(2*np.pi*fz); n = int(T_/h); O = np.zeros((n, 3)); p = v = 0.
    f = lambda p, v: (2*np.pi*(d - KV*(gp*KP*math.sin(p) + v)), gi*KP*math.sin(p)/tau)
    for i in range(n):
        O[i] = p, gp*KP*math.sin(p), v; a = f(p, v); b = f(p + h/2*a[0], v + h/2*a[1]); c = f(p + h/2*b[0], v + h/2*b[1]); e = f(p + h*c[0], v + h*c[1])
        p += h/6*(a[0] + 2*b[0] + 2*c[0] + e[0]); v += h/6*(a[1] + 2*b[1] + 2*c[1] + e[1])
    return np.arange(n)*h, O


def tpull(d, K=50., fz=FZ):
    """Ortalama yaklaşımı: dδ/dt = -KV VP(δ)/tau, δ: d'den K'ya. Kapalı integral: (tau/2)[x²-1 + x√(x²-1) - ln(x+√(x²-1))]; x=d/K."""
    x = d/K; r = math.sqrt(x*x - 1); return (x*x - 1 + x*r - math.log(x + r))/2/(2*np.pi*fz)


if __name__ == '__main__':
    fig, ax = plt.subplots(3, 1, figsize=(8.4, 7), sharex=True)
    for q, (gp, gi, n) in zip(ax, ((1, 0, T('yalnız oransal', 'proportional only')), (0, 1, T('yalnız integral', 'integral only')), (1, 1, T('oransal + integral', 'proportional + integral')))):
        t, O = pll(75, .45, gp, gi)
        if gp: q.plot(t*1e3, O[:, 1], color=GR, lw=1.6, label=T('oransal yol', 'proportional path'))
        if gi: q.plot(t*1e3, O[:, 2], color=ACC, lw=2.2, label=T('integral yol', 'integral path'))
        q.axhline(.75, color=COB, ls='--', lw=1); q.set_title(n, fontsize=11, loc='left'); q.set_ylabel('V'); q.set_ylim(-.6, 1.0); print(n, 'Vi son', O[-1, 2], 'min/max', O[:, 2].min(), O[:, 2].max(), 'phi', O[-1, 0]/2/np.pi)
    ax[2].legend(frameon=False, fontsize=10, loc='lower right', ncol=2); ax[2].set_xlabel(T('zaman (ns)', 'time (ns)')); fmt(*ax); fig.tight_layout(); out(fig, 'p2-13-yollar')
    D = [60, 75, 100, 150, 200, 300]; M = []
    for d in D:
        t, O = pll(d, tpull(d)*1.6 + .3); q = O[:, 0]; k = np.argmax(q > q[-1] - np.pi/2); M.append(t[k]); print(d, 'benzetim ns', t[k]*1e3, 'formul', tpull(d)*1e3, 'kaba', ((d/50)**2 - 1)/(2*np.pi*FZ)*1e3, 'kayma', round(q[-1]/2/np.pi))
    x = np.linspace(50.5, 300, 200); fig, a = plt.subplots(figsize=(7.6, 3.9)); a.plot(x, [tpull(v) for v in x], color=COB, lw=2.2, label=T('ortalama hesabı', 'averaging formula')); a.plot(D, M, 'o', color=ACC, ms=8, label=T('benzetim', 'simulation')); a.set_xlabel(T('frekans hatası (MHz)', 'frequency error (MHz)')); a.set_ylabel(T('kaymanın bittiği an (µs)', 'end of slipping (µs)')); a.legend(frameon=False); a.set_ylim(0); fmt(a); out(fig, 'p2-13-sure')
