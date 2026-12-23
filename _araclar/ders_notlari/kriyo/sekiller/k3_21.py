"""K3-21 şekilleri: donmayı içeren eşik modeli ve eşik artışının bileşenleri."""
from k3_20 import *


def lnfr(NA, T, Ed=.045, g=4):
    """ln(iyonlaşma oranı); çok düşük sıcaklıkta da taşmaz."""
    x = np.log(4*NA) - np.log(nler(T)[1]/g) + Ed/(k*T/q); return np.log(2) - np.logaddexp(0, .5*np.logaddexp(0, x))


def pF(NA, T): return k*T/q*(np.log(NA) - ln_ni(T))                # tam iyonlaşma
def pFs(NA, T): return pF(NA, T) + k*T/q*lnfr(NA, T)               # donma dahil


def vt_kriyo(NA, T, cox=.05, vsb=0.):
    """Metal kapı, işlev sabiti dışında: (-Eg/2, phiF, Qd/Cox); psi_s = phiF + phiF*."""
    psi = pF(NA, T) + pFs(NA, T) + vsb; return -aralik(T)/2, pF(NA, T), np.sqrt(2*eS*q*NA*1e6*psi)/cox


if __name__ == '__main__':
    t = np.linspace(4.2, 300, 300); fig, ax = plt.subplots(1, 2, figsize=(9.8, 4)); a = ax[0]
    for N, c, l in ((1e16, GR, '10^{16}'), (1e17, COB, '10^{17}'), (1e18, ACC, '10^{18}')): v = np.array([sum(vt_kriyo(N, x)) for x in t]); a.plot(t, (v - v[-1])*1e3, color=c, lw=2.3, label=f'$N_A={l}$'); print(N, 'dVT mV', (v[0] - v[-1])*1e3, '77', (np.interp(77, t, v) - v[-1])*1e3)
    a.set_xlabel(T('sıcaklık (K)', 'temperature (K)')); a.set_ylabel(r'$V_T(T)-V_T(300\,\mathrm{K})$ (mV)'); a.legend(frameon=False); fmt(a); a = ax[1]; d = [(x - y)*1e3 for x, y in zip(vt_kriyo(1e18, 4.2), vt_kriyo(1e18, 300))]; d = [d[1], d[0], d[2]]; L = (T('$\\phi_F$\nbüyür', '$\\phi_F$\ngrows'), T('aralık\ngenişler', 'gap\nwidens'), T('tükenim\nyükü', 'depletion\ncharge'), T('toplam', 'total')); a.bar(range(4), d + [sum(d)], color=[COB, MOR, GR, ACC], width=.6); a.axhline(0, color=BK, lw=.9); a.set_ylabel(T('300 → 4,2 K değişim (mV)', '300 → 4.2 K change (mV)')); fmt(a); a.set_xticks(range(4)); a.set_xticklabels(L); [a.text(i, y + (3 if y > 0 else -9), f'{y:.0f}'.replace('-', '−'), ha='center') for i, y in enumerate(d + [sum(d)])]; a.set_ylim(min(d) - 16, max(d) + 14); print('bileşen', d, sum(d)); out(fig, 'k3-21-esik')
    # yüzey potansiyeli
    fig, a = plt.subplots(figsize=(8.2, 4)); N = 1e18; a.plot(t, [2*pF(N, x) for x in t], color=GR, lw=1.8, ls='--', label='$2\\phi_F$'); a.plot(t, [pF(N, x) + pFs(N, x) for x in t], color=ACC, lw=2.4, label='$2\\phi_F-\\Delta\\phi_F$'); a.plot(t, [aralik(x) for x in t], color=COB, lw=1.4, ls=':', label='$E_G/q$'); a.set_xlabel(T('sıcaklık (K)', 'temperature (K)')); a.set_ylabel(T('eşikte yüzey potansiyeli (V)', 'surface potential at threshold (V)')); a.legend(frameon=False); fmt(a); out(fig, 'k3-21-yuzey')
    for x in (300, 200, 110, 77, 4.2): print(x, 'EFi-EF 2e18', pF(2e18, x), 'donmalı', pFs(2e18, x), 'psi 1e18', 2*pF(1e18, x), pF(1e18, x) + pFs(1e18, x), 'Eg', aralik(x))
