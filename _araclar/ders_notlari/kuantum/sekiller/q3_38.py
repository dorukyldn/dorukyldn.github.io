"""Q3-38 şekilleri: kuantum gürültüsünün iki yönü ve 6 GHz'te gürültü enerjisinin sıcaklıkla değişimi."""
from q3_37 import *
S = lambda u: np.where(np.abs(u) < 1e-9, 1., u/(-np.expm1(-u) + 1e-300))   # S/(2mγkT), u = ħω/kT
if __name__ == '__main__':
    fig, ax = plt.subplots(1, 2, figsize=(10.4, 4.1)); a, b = ax; w = np.linspace(-3, 3, 901) + 1e-7
    for T_, c in ((2., ACC), (.5, COB), (.05, GR)): a.plot(w, T_*S(w/T_), color=c, lw=2.4, label=r'$k_BT/\hbar\Omega=$' + dec(T_)); a.plot(w, T_ + 0*w, color=c, lw=1, ls=':')
    a.set_xlabel(T('frekans / titreşim frekansı', 'frequency / vibration frequency')); a.set_ylabel(T('kuvvet gürültüsü (göreli)', 'force noise (relative)')); a.legend(frameon=False, fontsize=10); a.margins(x=0); a.set_ylim(0, 4); a.text(-1.9, 2.2, T('ortam verir', 'bath gives'), ha='center'); a.text(2., .75, T('ortam alır', 'bath takes'), ha='center')
    t = np.logspace(-2, 1, 300); f = 6e9; y = h*f/2/kB/np.tanh(h*f/2/kB/t); b.loglog(t, y, color=COB, lw=2.6, label=T('kuantum', 'quantum')); b.loglog(t, t, color=ACC, lw=2, ls='--', label=T('klasik', 'classical')); b.set_xlabel(T('sıcaklık (K)', 'temperature (K)')); b.set_ylabel(T('eşdeğer gürültü (K)', 'equivalent noise (K)')); b.legend(frameon=False); b.margins(x=0); fmt(a); [b.spines[s].set_visible(False) for s in ('top', 'right')]; out(fig, 'q3-38-kuantum')
    for f, T_ in ((6e9, .02), (6e9, .1), (6e9, 4), (6e9, 300), (1e7, .02), (3e14, 300)): u = h*f/kB/T_; print(f, T_, 'u', u, 'n', 1/np.expm1(u), 'S-/S+', np.exp(-u), 'eşdeğer K', h*f/2/kB/np.tanh(u/2))
