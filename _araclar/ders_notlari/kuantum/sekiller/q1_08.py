"""Q1-08 şekilleri: salınıcının faz düzleminde dönüşü ve belirsizliğin nefes alması."""
from q1_07 import *

if __name__ == '__main__':
    th = np.linspace(0, 2*np.pi, 200); fig, ax = plt.subplots(1, 2, figsize=(10, 4.3), gridspec_kw=dict(width_ratios=(1, 1.35))); a = ax[0]; A, sx, sp = 4., .5, 2.
    for k, c in zip((0, 1/8, 1/4, 1/2, 3/4), (COB, GR, ACC, GR, GR)):
        w = 2*np.pi*k; R = np.array([[np.cos(w), np.sin(w)], [-np.sin(w), np.cos(w)]]); e = R @ np.array([A + 2*sx*np.cos(th)*.5, 2*sp*np.sin(th)*.5]); a.fill(*e, fc=c, alpha=.3, ec=c, lw=1.5); q = R @ (A, 0); a.plot(*q, 'o', color=c, ms=4)
    a.plot(A*np.cos(th), A*np.sin(th), color=GR, lw=1, ls=':'); a.set_aspect('equal'); a.set_xlabel(T('akı', 'flux')); a.set_ylabel(T('yük (aynı birimde)', 'charge (same unit)')); a.set_xticks([]); a.set_yticks([]); a.spines[['top', 'right']].set_visible(False)
    t = np.linspace(0, 1.5, 600); m, s = A*np.cos(2*np.pi*t), np.sqrt((sx*np.cos(2*np.pi*t))**2 + (sp*np.sin(2*np.pi*t))**2); b = ax[1]; b.fill_between(t, m - s, m + s, color=COB, alpha=.25, lw=0); b.plot(t, m, color=COB, lw=2.4); b.set_xlabel(T('zaman / periyot', 'time / period')); b.set_ylabel(T('akı', 'flux')); b.margins(x=0); fmt(b); b.set_yticks([]); out(fig, 'q1-08-faz')
    ph = np.sqrt(hbar*Z0/2); print('Phi_zpf', ph, ph/2.067834e-15, 'Q_zpf/e', np.sqrt(hbar/2/Z0)/qe, 'Vzpf uV', W0*ph*1e6, 'Izpf nA', ph/L*1e9, 'ceyrek ps', .25/F0*1e12)
    # sayısal sağlama: kesik salınıcı uzayında x(t)
    N = 40; n = np.arange(1, N); ad = np.diag(np.sqrt(n), 1); x, p = (ad + ad.T)/np.sqrt(2), (ad - ad.T)/1j/np.sqrt(2); U = np.diag(np.exp(-1j*(np.arange(N) + .5)*.7)); print('x(t) farkı', abs(U.conj().T @ x @ U - (x*np.cos(.7) + p*np.sin(.7))).max(), 'p', abs(U.conj().T @ p @ U - (p*np.cos(.7) - x*np.sin(.7))).max())
    w = 1.3; U = np.diag(np.exp(-1j*w*np.array([.5, -.5])*.9)); print('Sx(t)', abs(U.conj().T @ SX @ U - (SX*np.cos(w*.9) - SY*np.sin(w*.9))).max())
    H = np.array([[2, 2.4 - 3.2j], [2.4 + 3.2j, -4]]); print('H', [np.trace(H @ s).real/2 for s in (SX, SY, SZ, I2)], np.linalg.eigvalsh(H)); print('elektron GHz/T', 9.274e-24*2.0023/6.62607e-34/1e9)
