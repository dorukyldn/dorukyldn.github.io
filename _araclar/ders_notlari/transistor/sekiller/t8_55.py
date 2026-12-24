"""T8-55 şekilleri: sarmal bobin eşdeğeri, Q ve etkin endüktans; alan-endüktans ödünleşimi."""
from t8_54 import *


def sarmal(n, w, s, din):
    """Kare sarmal, uyarlanmış Wheeler; (L H, dış çap m, boy m)"""
    dout = din + 2*n*w + 2*(n - 1)*s; av = (dout + din)/2; ro = (dout - din)/(dout + din); return 2.34*MU0*n*n*av/(1 + 2.75*ro), dout, 4*n*av


def bobin(f, n, w=10e-6, s=5e-6, din=100e-6, t=3e-6, silis=True, r=2.44e-8, h=8e-6, perde=False):
    """(Q, Leff) tek uç toprak."""
    L, d, ell = sarmal(n, w, s, din); W = 2*np.pi*f; dl = deri(f, r); R = r*ell/(w*dl*(1 - np.exp(-t/dl))); Cs = n*w*w*3.45e-11/1e-6
    if silis:  # Cox ile seri taban (G = 1,6e5 S/m2, C = 6e-6 F/m2); yarıklı perde tabanı kısa devre eder
        Cox = ell*w*3.45e-11/h/2; Ysub = 1j*W*Cox if perde else 1/(1/(1j*W*Cox) + 1/(ell*w/2*(1.6e5 + 1j*W*6e-6)))
    else: Ysub = 1j*W*1.142e-10*d*d/1e-4  # 100 um GaAs, saçaklanmayla 2 kat, yarısı bir uçta
    Y = 1/(R + 1j*W*L) + 1j*W*Cs + Ysub; Z = 1/Y; return Z.imag/Z.real, Z.imag/W, R


def tepe(n, **k):
    f = np.linspace(.2, 80, 8000)*1e9; q, l, R = bobin(f, n, **k); i = np.argmax(q); j = np.argmax((q < 0) & (f > f[i])); return q[i], f[i]/1e9, f[j]/1e9


if __name__ == '__main__':
    f = np.linspace(.2, 30, 600)*1e9; fig, ax = plt.subplots(1, 2, figsize=(9.8, 3.8))
    for k, c, l, z in ((dict(silis=False), COB, T('yarı yalıtkan GaAs', 'semi-insulating GaAs'), '-'), (dict(silis=True), ACC, T('iletken silisyum', 'conductive silicon'), '-'), (dict(perde=True), MOR, T('silisyum + yarıklı perde', 'silicon + slotted shield'), '--')):
        q, le, R = bobin(f, 3.5, **k); ax[0].plot(f/1e9, q, color=c, lw=2.3, label=l, ls=z); ax[1].plot(f/1e9, le*1e9, color=c, lw=2.3, ls=z)
        for n in (1.5, 2.5, 3.5, 5.5): L, d, e = sarmal(n, 10e-6, 5e-6, 100e-6); print(l, n, 'L nH', L*1e9, 'dis', d*1e6, 'boy', e*1e6, 'Q,f,srf', tepe(n, **k))
    ax[0].set_ylim(0, 20); ax[1].set_ylim(-10, 10); ax[1].axhline(0, color=GR, lw=.9); ax[0].legend(frameon=False, fontsize=9, loc='upper right'); ax[0].set_title('Q', fontsize=11); ax[1].set_title(T('etkin endüktans (nH)', 'effective inductance (nH)'), fontsize=11)
    for a in ax: a.set_xlabel(T('frekans (GHz)', 'frequency (GHz)')); fmt(a)
    out(fig, 't8-55-q'); print('5 GHz Q', [bobin(5e9, 3.5, **k)[0] for k in (dict(silis=False), dict(), dict(perde=True))], 'perdeli', tepe(3.5, perde=True), 'R 2GHz', bobin(2e9, 3.5)[2], 'duz tel 1.. mm', [(l, 2e-7*l*(np.log(2*l/13e-6) + .5)*1e9) for l in (1e-3, 2.4e-3)])
    n = np.arange(1, 7.1, .5); fig, a = plt.subplots(figsize=(7.8, 3.7)); L = [sarmal(q, 10e-6, 5e-6, 100e-6)[0]*1e9 for q in n]; a.semilogy(L, [tepe(q, silis=False)[2] for q in n], 'o-', color=COB, lw=2, label=T('kendi rezonansı', 'self-resonance')); a.semilogy(L, [tepe(q, silis=False)[1] for q in n], 's-', color=ACC, lw=2, label=T('Q tepesi', 'peak of Q')); a.legend(frameon=False); a.set_xlabel(T('endüktans (nH)', 'inductance (nH)')); a.set_ylabel(T('frekans (GHz)', 'frequency (GHz)')); fmt(a); a.set_yticks([5, 10, 20, 50]); a.set_yticklabels(['5', '10', '20', '50']); a.minorticks_off(); out(fig, 't8-55-srf')
