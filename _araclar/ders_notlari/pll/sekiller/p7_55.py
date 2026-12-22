"""P7-55 şekilleri: UP ve DN akımlarının farklı gecikmesi; iki ters darbe, tayf ve üç hatanın karşılaştırması. Döngü p7_54 ile aynı."""
from ortak import *
from p7_54 import *


def dinamik(dt, tov=TOV): return [(0, dt, -I0), (tov, dt, I0)]


if __name__ == '__main__':
    dt = 30e-12; t = np.linspace(-.1e-9, .6e-9, 2800); k = lambda a, b: 1.*((t >= a) & (t < b)); fig, ax = plt.subplots(4, 1, figsize=(8.4, 5.4), sharex=True); dn, up = k(0, TOV), k(dt, TOV + dt); tt, v = dalga(dinamik(dt), son=.6e-9, bas=-.1e-9)
    for x, y, c, n in zip(ax, (up*100, dn*100, (up - dn)*100), (COB, ACC, BK), ('$I_{UP}$', '$I_{DN}$', '$i_{CP}$ (µA)')): x.plot(t*1e12, y, color=c, lw=2); x.set_ylabel(n)
    ax[3].plot(tt*1e12, (v - v[0])*1e3, color=COB, lw=2); ax[3].set_ylabel('$V_{ctrl}$ (mV)'); ax[3].set_xlabel(T('zaman (ps)', 'time (ps)')); fmt(*ax); out(fig, 'p7-55-dalga')
    fig, ax = plt.subplots(1, 2, figsize=(9.2, 3.8)); M = np.arange(1, 9); IL = 10e-9; H = ((statik(.05), COB, T('akım farkı %5', '5% current mismatch')), (dinamik(20e-12), ACC, T('gecikme farkı 20 ps', '20 ps delay difference')), ([(0, IL*TR/I0, I0)], GR, T('sızıntı 10 nA', '10 nA leakage')))
    for d, c, n in H: ax[0].plot(M, [cik(har(d, m), m) for m in M], 'o-', color=c, lw=1.6, ms=4.5, label=n); print(n, [round(cik(har(d, m), m), 1) for m in M])
    ax[0].set_xlabel(T('$f_R$ harmoniği', 'harmonic of $f_R$')); ax[0].set_ylabel(T('çıkıntı (dBc)', 'spur (dBc)')); ax[0].legend(frameon=False, fontsize=9.5); D = np.linspace(1, 60, 60)
    for tov, c in ((250e-12, COB), (500e-12, ACC), (1e-9, GR)): ax[1].plot(D, [cik(har(dinamik(q*1e-12, tov))) for q in D], color=c, lw=2, label=dec(tov*1e12) + ' ps')
    ax[1].legend(frameon=False, title=T('örtüşme', 'overlap'), fontsize=9.5); ax[1].set_xlabel(T('gecikme farkı (ps)', 'delay difference (ps)')); fmt(*ax); out(fig, 'p7-55-cikinti')
    for q in (5e-12, 20e-12, 60e-12): print(q, [round(cik(har(dinamik(q, o))), 1) for o in (250e-12, 500e-12, 1e-9)], 'filtre dB', 20*np.log10(2*np.pi*FR*250e-12), 'tek darbe', cik(har(dinamik(q)[:1])))
    # eşleşmemiş kenarlar: açılışta 20 ps, kapanışta 10 ps fark -> net yük, döngü 10 ps*... kayma ile dengeler
    print('net kayma: acilis 20, kapanis 10 ps ->', 'statik kayma ps', 10)
