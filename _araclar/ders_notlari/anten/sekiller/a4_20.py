"""A4-20 şekilleri: yamada gerilim, akım ve direnç; 2,4415 GHz tasarımı ve kesit örüntüleri."""
from ortak import *
from yama import *


def s11(f, fr, q, R, x, L, X=0): Z = R*np.sin(np.pi*x/L)**2/(1 + 1j*q*(f/fr - fr/f)) + 1j*X; return Z, abs((Z - 50)/(Z + 50))


if __name__ == '__main__':
    er, h, td, W, L = 2.32, 1.6e-3, .001, 47e-3, 39e-3; e = ee(er, W, h); print('W', C0/2/2.4415e9/np.sqrt(1.66)*1e3, 'ee', e, 'L', boy(er, W, h, 2.4415e9)*1e3); fr = f0(er, W, L, h); q, eta, R, bw = Q(er, W, L, h, fr, td); print('f0', fr/1e9, 'Q', q, 'verim', eta, 'Rkenar', R, 'band %', bw*100, 'MHz', bw*fr/1e6, 'x50', L*np.arcsin(np.sqrt(50/R))/np.pi*1e3, 'R(7)', R*np.sin(np.pi*7/39)**2, 'D', 10*np.log10(D(L, W, fr)), 'D W=L', 10*np.log10(D(L, L, fr)))
    fig, ax = plt.subplots(1, 2, figsize=(10, 3.7)); a, b = ax; x = np.linspace(0, 1, 200); a.plot(x, np.cos(np.pi*x), color=COB, lw=2.3, label=T('gerilim', 'voltage')); a.plot(x, np.sin(np.pi*x), color=ACC, lw=2.3, label=T('akım', 'current')); a.plot(x, np.cos(np.pi*x)**2, color=GR, lw=2, ls='--', label=T('direnç', 'resistance')); a.axhline(0, color=GR, lw=.8); a.set_xlabel(T('L boyunca konum / L', 'position along L / L')); a.legend(frameon=False, fontsize=10, loc='lower left'); k = np.arcsin(np.sqrt(50/R))/np.pi
    for u in (.5 - k, .5 + k): a.plot(u, 50/R, 'o', color=BK, ms=6)
    a.text(.5, 50/R + .1, '50 Ω', ha='center', fontsize=10.5); f = np.linspace(2.36, 2.5, 281)*1e9
    for X, c in ((6, GR), (7, COB), (8, ACC)): Z, g = s11(f, fr, q, R, X*1e-3, L); m = f[g < 10**-.5]; print(X, 'R', Z.real.max(), 'BW', np.ptp(m)/1e6, 'vswr2', np.ptp(f[g < 1/3])/1e6); b.plot(f/1e9, 20*np.log10(g), color=c, lw=2.1, label=f'x = {X} mm')
    for Rz in (50, 62.5, 80): g = abs((Rz/(1 + 1j*q*(f/fr - fr/f)) - 50)/(Rz/(1 + 1j*q*(f/fr - fr/f)) + 50)); print('R0', Rz, 'VSWR2 MHz', np.ptp(f[g < 1/3])/1e6)
    b.axhline(-10, color=GR, lw=1, ls='--'); b.set_ylim(-35, 0); b.set_xlabel(T('frekans (GHz)', 'frequency (GHz)')); b.set_ylabel('|S₁₁| (dB)'); b.legend(frameon=False, fontsize=10, loc='lower left'); fmt(a, b); fig.subplots_adjust(wspace=.28); out(fig, 'a4-20-tasarim')
    fig, a = plt.subplots(figsize=(5.2, 3.4), subplot_kw={'projection': 'polar'}); t = np.radians(np.linspace(-89.9, 89.9, 361))
    for p, c, n in ((0, COB, T('E düzlemi', 'E-plane')), (np.pi/2, ACC, T('H düzlemi', 'H-plane'))): v = 20*np.log10(np.hypot(*alan(L, W, fr, t, p)) + 1e-9); print(n, 'HPBW', np.degrees(np.ptp(t[v > -3])), 'ufuk', v[0]); a.plot(t, np.maximum(v, -30) + 30, color=c, lw=2.2, label=n)
    a.set_theta_zero_location('N'); a.set_theta_direction(-1); a.set_thetamin(-90); a.set_thetamax(90); a.set_rlim(0, 31); a.set_rticks([10, 20, 30]); a.set_yticklabels(['−20', '−10', '0 dB'], fontsize=8.5); a.legend(frameon=False, fontsize=10, loc='upper center', bbox_to_anchor=(.5, .12), ncol=2); out(fig, 'a4-20-oruntu')
    for w in (20, 30, 40, 50): w *= 1e-3; fr = f0(2.55, w, .03, 1.59e-3); r = Q(2.55, w, .03, 1.59e-3, fr, .001); print('W', w, fr/1e9, 'R', r[2], 'BW MHz', r[3]*fr/1e6, 'D', 10*np.log10(D(.03, w, fr)), 'verim', r[1])
