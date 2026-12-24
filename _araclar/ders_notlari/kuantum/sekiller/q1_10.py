"""Q1-10 şekilleri: ortalama kuanta sayısı, bağlı iki salınıcıda enerji alışverişi."""
from q1_09 import *


def nort(f, T_): return 1/np.expm1(6.62607e-34*np.asarray(f)/kB/np.asarray(T_))


if __name__ == '__main__':
    fig, a = plt.subplots(figsize=(8.8, 4.1)); K = np.logspace(-3, 2.6, 400)
    for f, c, n in ((1e6, GR, '1 MHz'), (6e9, COB, '6 GHz'), (5e14, ACC, '500 THz')): y = nort(f, K); a.loglog(K, np.where(y > 1e-6, y, np.nan), color=c, lw=2.5, label=n)
    a.axhline(1, color=BK, lw=1, ls='--'); a.set_ylim(1e-5, 1e8); a.set_xlim(1e-3, 4e2); a.set_xlabel(T('sıcaklık (K)', 'temperature (K)')); a.set_ylabel(T('ortalama kuanta sayısı', 'mean number of quanta')); a.legend(frameon=False, loc='upper left'); fmt(a); out(fig, 'q1-10-isil')
    for f, t in ((1e6, 300), (1e9, 300), (1e14, 300), (5e14, 300), (6e9, 300), (6e9, 4), (6e9, .1), (6e9, .05), (6e9, .02), (1e6, .02)): print(f'{f:.0e} Hz {t} K', nort(f, t))
    # bağlı salınıcılar: klasik LC çifti (tam) ile yalnız rezonans terimi
    Cc = 5e-15; g = W0*Cc/2/(C + Cc); print('g/2pi MHz', g/2/np.pi/1e6, 'devir ns', np.pi/2/g*1e9)
    M = np.array([[C + Cc, -Cc], [-Cc, C + Cc]]); w = np.sqrt(np.linalg.eigvals(np.linalg.inv(M)/L)); print('kip frekansları GHz', np.sort(w)/2/np.pi/1e9, 'fark MHz', abs(w[0] - w[1])/2/np.pi/1e6)
    t = np.linspace(0, 40, 600)*1e-9; fig, ax = plt.subplots(1, 2, figsize=(10, 3.8), sharey=True)
    for a, d, s in zip(ax, (0, 2), (T('eşit frekans', 'equal frequency'), T('frekans farkı 4g', 'frequency difference 4g'))): W = np.hypot(1, d); y = (np.sin(g*W*t)/W)**2; a.plot(t*1e9, 1 - y, color=COB, lw=2.4, label=T('1. salınıcı', 'oscillator 1')); a.plot(t*1e9, y, color=ACC, lw=2.4, label=T('2. salınıcı', 'oscillator 2')); a.set_title(s, fontsize=12); a.set_xlabel(T('zaman (ns)', 'time (ns)')); a.margins(x=0); print(d, y.max())
    ax[0].set_ylabel(T('uyarımın bulunma olasılığı', 'probability of the excitation')); ax[0].set_ylim(0, 1.25); ax[0].legend(frameon=False, ncol=2, loc='upper center', fontsize=10.5); fmt(*ax); out(fig, 'q1-10-takas')
    for k in (.005, .1): print('g/w', k, 'fark/2g', (np.sqrt(1 + 2*k) - np.sqrt(1 - 2*k))/2/k)
    print('mekanik: 1 ng, 1 MHz q0 m', np.sqrt(hbar/2/1e-12/(2*np.pi*1e6)))
