"""P6-44 şekilleri: osilatörü PMOS ya da NMOS akım kaynağıyla beslemek. Halka p6_39/p6_41 modeli, VDD 1,8 V; kaynak transistörü 80 uA'de 0,2 V aşım gerilimli (beta 4 mA/V^2), lambda 0,1."""
from ortak import *
from p4_24 import gnd, res, cap
from p6_36 import nmos, pmos
VDD, VT, BS, LM = 1.8, .45, 4e-3, .1
# p6_41 çıktısı: gerilim (V), akım (A), frekans (Hz)
HV = np.array([.45, .7422, .8333, .9829, 1.2064, 1.4842, 1.7731, 2.1019]); HI = np.array([0, 10, 20, 40, 80, 150, 250, 400])*1e-6; HF = np.array([0, .50, .767, 1.256, 2.136, 3.364, 4.750, 6.442])*1e9
PI, PF = (np.polyfit(HV - .45, q, 4, w=1/(q/q.max() + .02)) for q in (HI, HF))
yum = lambda x, X, Y: np.where(np.asarray(x) > .45, np.maximum(np.polyval(PI if Y is HI else PF, np.asarray(x) - .45), 0), 0.)


def ids(vgs, vds): vo = np.maximum(vgs - VT, 0); vds = np.maximum(vds, 0); return BS*np.where(vds < vo, vo*vds - vds**2/2, vo**2/2)*(1 + LM*vds)


def denge(vc, tip, vdd=VDD):
    lo, hi = np.full_like(vc, .45), np.full_like(vc, vdd)
    for _ in range(50): m = (lo + hi)/2; i = ids(vdd - vc, vdd - m) if tip == 'p' else ids(vc - m, vdd - m); s = i > yum(m, HV, HI); lo, hi = np.where(s, m, lo), np.where(s, hi, m)
    return lo


def osc(a, x, y, w=12, h=8): a.add_patch(plt.Rectangle((x - w/2, y - h/2), w, h, fc='none', ec=COB, lw=1.6)); txt(a, x, y, T('halka', 'ring'), COB, fs=10)


if __name__ == '__main__':
    fig, a = canvas(8, 3.5, 100, 43); L = lambda *p: arr(a, *p, ok=False)
    for x, t, c in ((28, pmos, T('PMOS ile', 'with PMOS')), (76, nmos, T('NMOS ile', 'with NMOS'))): L((x - 4, 40), (x + 4, 40)); txt(a, x + 9, 40, '$V_{DD}$'); L((x, 40), (x, 34)); t(a, x, 30); txt(a, x - 6, 30, '$V_{ctrl}$', ha='right'); L((x, 26), (x, 16)); dot(a, x, 22, ACC); txt(a, x + 2, 22, '$V_{DD,VCO}$', ACC, ha='left'); osc(a, x, 12); L((x, 8), (x, 5)); gnd(a, x, 5); arr(a, (x + 6, 12), (x + 12, 12)); txt(a, x - 8, 12, '$I_{VCO}$', ha='right'); txt(a, x, 0, c, fs=9.5)
    out(fig, 'p6-44-iki', False)
    vc = np.linspace(0, 1.8, 181); P, N = denge(vc, 'p'), denge(vc, 'n'); d = 1e-3; Gp = (denge(vc, 'p', VDD + d) - denge(vc, 'p', VDD - d))/2/d; Gn = (denge(vc, 'n', VDD + d) - denge(vc, 'n', VDD - d))/2/d; Gr = (denge(vc + d, 'p', VDD + d) - denge(vc - d, 'p', VDD - d))/2/d
    fig, ax = plt.subplots(1, 2, figsize=(9.4, 3.8)); ax[0].plot(vc, yum(P, HV, HF)/1e9, color=ACC, lw=2.2, label='PMOS'); ax[0].plot(vc, yum(N, HV, HF)/1e9, color=COB, lw=2.2, label='NMOS'); ax[0].set_xlabel('$V_{ctrl}$ (V)'); ax[0].set_ylabel(T('frekans (GHz)', 'frequency (GHz)')); ax[0].legend(frameon=False)
    m = P < 1.75; m2 = P > .8; k = m & m2; n2 = N > .8; db = lambda q: 20*np.log10(np.maximum(abs(q), 1e-9)); ax[1].plot(P[k], db(Gp[k]), color=ACC, lw=2.2); ax[1].plot(N[n2], db(Gn[n2]), color=COB, lw=2.2); ax[1].set_xlabel('$V_{DD,VCO}$ (V)'); ax[1].set_ylabel(T('besleme gürültüsü kazancı (dB)', 'supply-noise gain (dB)')); ax[1].axhline(0, color=GR, lw=1, ls=':'); fmt(*ax); out(fig, 'p6-44-egri')
    for v in (.9, 1., 1.2, 1.4, 1.6): i = np.argmin(abs(P - v)); print('PMOS', v, 'Vc', vc[i], 'kazanc', Gp[i], db(Gp[i]), 'Vc VDDye bagli', Gr[i], db(Gr[i]))
    for v in (.9, 1., 1.1, 1.2): i = np.argmin(abs(N - v)); print('NMOS', v, 'Vc', vc[i], Gn[i], db(Gn[i]))
    print('uyum', yum(HV, HV, HI)*1e6, yum(HV, HV, HF)/1e9); print('NMOS tepe V', N[-1], yum(N[-1], HV, HF)/1e9, 'PMOS 1.6 f', yum(1.6, HV, HF)/1e9); r = (1.4842 - .9829)/110e-6; g, rd = .8e-3, 1/(LM*80e-6)
    for rv, s in ((1.2064/80e-6, 'V/I'), (r, 'dV/dI')): print(s, rv, 'PMOS', (1 + g*rd)/(1 + rd/rv), 'NMOS', 1/(1 + rd/rv + g*rd), 'PMOS VDD ref', 1/(1 + rd/rv))
