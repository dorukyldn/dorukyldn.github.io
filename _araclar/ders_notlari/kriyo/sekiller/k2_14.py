"""K2-14 şekilleri: eşik altı akım, sıcaklık etkisi, soğutucunun katları, telden ısı akışı."""
from k2_13 import *


def ekv(vg, T_, vt, n=1.17, K=1e-3, taban=.010):
    """Yumuşak geçişli doyma akımı; soğukta eğim tabanı (V/ondalık)."""
    U = np.hypot(n*k*T_/q, taban/np.log(10))/n; return 2*n*K*U**2*np.logaddexp(0, np.clip((vg - vt)/(2*n*U), -1e4, 1e4))**2


if __name__ == '__main__':
    vg = np.linspace(-.1, .9, 1200); fig, ax = plt.subplots(1, 2, figsize=(9.8, 4.2)); a = ax[0]; y = ekv(vg, 300, .35); a.semilogy(vg, y, color=ACC, lw=2.3); a.semilogy(vg[vg > .36], .5e-3*(vg[vg > .36] - .35)**2/1.0, color=GR, lw=1.3, ls='--', label=T('kare yasası', 'square law')); n = 1.17; vtt = k*300/q; m = vg < .42; a.semilogy(vg[m], 2*n*1e-3*vtt**2*np.exp((vg[m] - .35)/(n*vtt)), color=COB, lw=1.3, ls='--', label=T('üstel yasa', 'exponential law')); a.axvline(.35, color=GR, lw=.8, ls=':'); a.set_ylim(1e-12, 1e-3); a.set_xlabel('$V_{GS}$ (V)'); a.set_ylabel('$I_D$ (A)'); a.legend(frameon=False, fontsize=10, loc='lower right'); fmt(a); a = ax[1]
    for T_, vt, c in ((300, .35, ACC), (77, .44, MOR), (4.2, .45, COB)): a.semilogy(vg, ekv(vg, T_, vt), color=c, lw=2.2, label=dec(T_) + ' K'); print(T_, 'SS', np.hypot(n*k*T_/q*np.log(10), .010)*1e3, 'I(0)', ekv(0., T_, vt), 'I(.3)', ekv(.3, T_, vt), 'I(.9)', ekv(.9, T_, vt))
    a.set_ylim(1e-12, 1e-3); a.set_xlabel('$V_{GS}$ (V)'); a.legend(frameon=False, loc='lower right'); fmt(a); out(fig, 'k2-14-egim')
    # soğutucu
    fig, a = canvas(8.8, 4.6, 100, 56); a.add_patch(plt.Rectangle((22, 2), 32, 50, fc=GR, alpha=.12, ec=GR))
    for i, (t, p, w) in enumerate(((T('300 K', '300 K'), T('ölçü aletleri', 'instruments'), ''), ('50 K', T('ısı kalkanı', 'heat shield'), '~10 W'), ('4 K', T('kriyo-CMOS denetim ve okuma', 'cryo-CMOS control and readout'), '~1 W'), (T('0,8 K', '0.8 K'), T('damıtma katı', 'still'), '~10 mW'), (T('0,1 K', '0.1 K'), T('ara kat', 'cold plate'), '~100 µW'), (T('10–20 mK', '10–20 mK'), T('kübitler', 'qubits'), '~10 µW'))): y = 50 - i*9; a.add_patch(plt.Rectangle((24, y - 1), 28, 2, fc=(ACC, '#ff7a4d', '#c07be0', '#8f7bff', '#5f73ff', COB)[i], lw=0)); txt(a, 13, y, t, fs=11.5); txt(a, 57, y, p, fs=10.5, ha='left'); txt(a, 95, y, w, fs=10.5, c=GR); a.plot([38, 38], [y - 1, max(y - 8, 4)], color=BK, lw=1.2) if i < 5 else None
    out(fig, 'k2-14-sogutucu')
    L0 = 2.44e-8; print('tel ısı µW R=1', L0*(3.5**2 - .01**2)/2*1e6, 'Cd/Cox', np.sqrt(4*eS*.47/(q*1e24)), eS/34.9e-9/(eO/2e-9), 't', 10e-15*.8/1e-9, 10e-15*.8/1e-4, 'hf/kT 6GHz', h*6e9/(k*4.2), h*6e9/(k*.02))
