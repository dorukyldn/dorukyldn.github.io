"""P1-07 şekilleri: doğrusal model ile gerçek (sinüslü) döngünün frekans basamağına yanıtı ve son değerleri."""
from ortak import *
K, FP = 50e6, 150e6            # KPD*KVCO/2pi, RC kutbu


def loop(d, t, lin):
    """RC süzgeçli döngü, 2w atılmış. Durumlar: phi_e, Vc (KPD=0,5 V/rad, KVCO=2pi 100 MHz/V)."""
    h = t[1] - t[0]; wp = 2*np.pi*FP; kv = 2*np.pi*100e6; x = np.zeros(2); Y = np.zeros((len(t), 2))
    f = lambda x: np.array([2*np.pi*d - kv*x[1], wp*(.5*(x[0] if lin else np.sin(x[0])) - x[1])])
    for i in range(1, len(t)):
        k1 = f(x); k2 = f(x + h/2*k1); k3 = f(x + h/2*k2); k4 = f(x + h*k3); x = x + h/6*(k1 + 2*k2 + 2*k3 + k4); Y[i] = x
    return Y


if __name__ == '__main__':
    t = np.linspace(0, 60e-9, 1201); fig, ax = plt.subplots(1, 3, figsize=(10.4, 3.6))
    for q, d in zip(ax, (5e6, 40e6, 60e6)):
        for lin, c, l in ((True, COB, T('doğrusal model', 'linear model')), (False, ACC, T('gerçek döngü', 'actual loop'))):
            y = loop(d, t, lin); q.plot(t*1e9, y[:, 1], color=c, lw=2.6 if lin else 1.8, ls='-' if lin else '--' if d == 5e6 else '-', label=l); print(d/1e6, l, 'Vc', y[-1, 1], 'phi/2pi', y[-1, 0]/2/np.pi, 'tepe phi', y[:, 0].max())
        q.set_title(T('basamak ', 'step ') + f'{d/1e6:g} MHz', fontsize=11); q.set_xlabel(T('zaman (ns)', 'time (ns)'))
    for q in ax[1:]: q.axhline(.5, color=GR, lw=.9, ls=':')
    ax[0].set_ylabel(r'$V_c$ (V)'); ax[0].legend(frameon=False, fontsize=9.5, loc='lower right'); fmt(*ax); out(fig, 'p1-07-basamak')
    d = np.linspace(0, 70, 400); s = np.clip(d/50, 0, 1); fig, a = plt.subplots(figsize=(7.6, 3.9)); a.plot(d, np.degrees(d/50), color=COB, lw=2.3, label=T('doğrusal model', 'linear model')); a.plot(d[d <= 50], np.degrees(np.arcsin(s[d <= 50])), color=ACC, lw=2.3, label=T('gerçek döngü', 'actual loop')); a.axvspan(50, 70, color=GR, alpha=.18); a.text(60, 12, T('kilit yok', 'no lock'), ha='center', fontsize=11)
    a.set_xlabel(T('frekans basamağı (MHz)', 'frequency step (MHz)')); a.set_ylabel(T('kalan faz hatası (°)', 'remaining phase error (°)')); a.set_xlim(0, 70); a.set_ylim(0, 95); a.legend(frameon=False, loc='upper left'); fmt(a); out(fig, 'p1-07-sinir')
    if LANG == 'tr':
        for v in (5, 20, 30, 40, 49): print(v, np.degrees(v/50), np.degrees(np.arcsin(v/50)), 'hata %', 100*(1 - v/50/np.arcsin(v/50)))
        print('zeta', .5*np.sqrt(FP/K), 'fn', np.sqrt(FP*K)/1e6)
