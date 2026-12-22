"""P2-12 şekilleri: kilitlenmeyen Tip I döngüde faz birikimi, asimetrik vuru ve çekme gerilimi (pull-in voltage)."""
from ortak import *
from p2_11 import go, KF

if __name__ == '__main__':
    d = 60.; t, Y = go(d, [0], .0905, 6000); p = Y[:, 0]; po = 2*np.pi*d*t; tn = t*1e3
    fig, ax = plt.subplots(2, 1, figsize=(8.4, 5.8), sharex=True)
    ax[0].plot(tn, po/2/np.pi, color=GR, lw=2, label=T('döngü açık', 'loop open')); ax[0].plot(tn, p/2/np.pi, color=ACC, lw=2.2, label=T('döngü kapalı', 'loop closed')); ax[1].plot(tn, .5*np.sin(po), color=GR, lw=1.3); ax[1].plot(tn, .5*np.sin(p), color=ACC, lw=2.2)
    x = d/KF; r = x - np.sqrt(x*x - 1); VP = .5*r; Tb = 1/(KF*np.sqrt(x*x - 1)); n = np.argmax(t > 2*Tb); s = np.sin(p[:n]); print('T ns', Tb*1e3, 'acik', 1e3/d, 'VP', VP, 'olculen', .5*s.mean(), 'arti sure', (s > 0).mean(), .5 + np.arcsin(1/x)/np.pi)
    ax[1].axhline(VP, color=COB, ls='--', lw=1.6); ax[1].text(-3.2, VP + .04, r'$V_P$', color=COB, fontsize=13); ax[0].set_ylabel(r'$\phi_e/2\pi$'); ax[1].set_ylabel(r'$V_e$ (V)'); ax[1].set_xlabel(T('zaman (ns)', 'time (ns)')); ax[0].legend(frameon=False); fmt(*ax); out(fig, 'p2-12-vuru')
    x = np.linspace(1, 5, 400); fig, a = plt.subplots(figsize=(7.6, 3.9)); a.plot(np.r_[0, 1], [0, .5], color=GR, lw=2.2, label=T('kilitli', 'locked')); a.plot(x, .5*(x - np.sqrt(x*x - 1)), color=COB, lw=2.4, label=T('kayıyor: çekme gerilimi', 'slipping: pull-in voltage')); a.plot(x, .25/x, color=ACC, lw=1.6, ls='--', label=r'$K_{PD}K/(2\Delta\omega_0)$')
    a.set_xlabel(r'$\Delta\omega_0/K$'); a.set_ylabel(T('ortalama $V_e$ (V)', 'average $V_e$ (V)')); a.set_ylim(0, .55); a.set_xlim(0, 5); a.legend(frameon=False); fmt(a); out(fig, 'p2-12-cekme')
    for q in (1.02, 1.2, 1.5, 2, 5): r = q - np.sqrt(q*q - 1); print(q, 'VP', .5*r, 'yaklasik', .25/q, 'arti sure', .5 + np.arcsin(1/q)/np.pi, 'harmonik orani dB', 20*np.log10(r))
    q = np.fft.rfft(np.sin(np.interp(np.linspace(0, 2*Tb, 4096, endpoint=False), t, p)))/2048; print('harmonikler', abs(q[[2, 4, 6, 8]]), abs(q[4]/q[2]))
