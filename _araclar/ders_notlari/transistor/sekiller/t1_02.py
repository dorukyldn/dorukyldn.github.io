"""T1-02 şekilleri: triyot, zaman çizelgesi, geçiş süresi, güç birleştirme."""
from t1_01 import *
q, me = 1.602177e-19, 9.10938e-31


def vakum(d, V): return 2*d/np.sqrt(2*q*V/me)                    # durgun kalkan elektron, düzgün alan
def birlestir(n, P=100., kayip=.2): return 2**n*P*10**(-kayip*n/10)


if __name__ == '__main__':
    fig, a = canvas(8.6, 4.3, 100, 50); a.add_patch(plt.matplotlib.patches.FancyBboxPatch((28, 8), 40, 34, boxstyle='round,pad=0,rounding_size=12', fc='none', ec=GR, lw=1.8))
    a.plot([38, 58], [36, 36], color=ACC, lw=4); a.plot([38, 58], [25, 25], color=BK, lw=2, ls=(0, (2, 2))); a.plot([38, 58], [15, 15], color=COB, lw=4)
    for x in (42, 48, 54): arr(a, (x, 16.5), (x, 34), c=COB, lw=1.2)
    a.plot([48, 48, 86, 86], [36, 46, 46, 29], color=BK, lw=1.5); a.plot([48, 48, 86, 86], [15, 4, 4, 25], color=BK, lw=1.5); a.plot([82, 90], [29, 29], color=BK, lw=1.5); a.plot([84, 88], [25, 25], color=BK, lw=3); txt(a, 95, 27, '+  V', fs=11)
    a.plot([38, 14], [25, 25], color=BK, lw=1.5); a.add_patch(plt.Circle((14, 18.5), 3.6, fc='none', ec=BK, lw=1.5)); u = np.linspace(-2.2, 2.2, 40); a.plot(14 + u, 18.5 + 1.3*np.sin(u*np.pi/2.2), color=BK, lw=1.2); a.plot([14, 14], [25, 22.1], color=BK, lw=1.5); a.plot([14, 14, 48], [14.9, 4, 4], color=BK, lw=1.5)
    txt(a, 72, 36, T('anot', 'anode'), ACC, 11, ha='left'); txt(a, 72, 21, T('ızgara', 'grid'), BK, 11, ha='left'); a.plot([58, 71], [25, 21.6], color=GR, lw=1); a.plot([58, 71], [36, 36], color=GR, lw=1); txt(a, 72, 13.5, T('ısıtılan katot', 'heated cathode'), COB, 11, ha='left'); a.plot([58, 71], [15, 13.8], color=GR, lw=1); txt(a, 14, 29, T('zayıf sinyal', 'weak signal'), fs=10.5); out(fig, 't1-02-triyot')
    # zaman çizelgesi
    O = ((1906, T('triyot', 'triode'), 0), (1937, T('klistron', 'klystron'), 0), (1940, T('oyuklu magnetron', 'cavity magnetron'), 0), (1947, T('ilk transistör', 'first transistor'), 1), (1960, 'MOSFET', 1), (1977, 'LDMOS', 1), (1987, 'SiGe HBT', 1), (1966, 'GaAs MESFET', 2), (1980, 'HEMT', 2), (1985, 'pHEMT', 2), (1993, 'GaN HEMT', 2))
    fig, a = plt.subplots(figsize=(9.6, 3.9)); C = (GR, COB, ACC); a.set_xlim(1900, 2012); a.set_ylim(-.55, 2.75)
    for i, l in enumerate((T('vakum tüpü', 'vacuum tube'), T('silisyum', 'silicon'), T('bileşik yarı iletken', 'compound'))): a.axhline(i, color=C[i], lw=1.2, alpha=.5); a.text(1901, i - .1, l, color=C[i], fontsize=11, ha='left', va='top')
    for y, l, i in O: up = {1940: -1, 1985: -1}.get(y, 1); a.plot([y], [i], 'o', color=C[i], ms=7); a.text(y, i + .16*up, f'{l}\n{y}', ha='center', va='bottom' if up > 0 else 'top', fontsize=9.8)
    a.set_yticks([]); [a.spines[z].set_visible(False) for z in ('left', 'right', 'top')]; a.set_xticks(range(1900, 2011, 20)); out(fig, 't1-02-zaman')
    fig, ax = plt.subplots(1, 2, figsize=(9.6, 4.1)); a = ax[0]; d = np.logspace(-8, -2, 100)
    a.loglog(d*1e6, 1/(2*np.pi*vakum(d, 250))/1e9, color=GR, lw=2.2, label=T('boşluk, 250 V', 'vacuum, 250 V')); a.loglog(d[d < 1e-5]*1e6, 1e5/(2*np.pi*d[d < 1e-5])/1e9, color=COB, lw=2.2, label=T('yarı iletken, $10^7$ cm/s', 'semiconductor, $10^7$ cm/s'))
    for x, f, l, c, h in ((1e3, 1/(2*np.pi*vakum(1e-3, 250))/1e9, T('tüp\n1 mm', 'tube\n1 mm'), GR, -1), (.1, 1e5/(2*np.pi*1e-7)/1e9, T('transistör\n100 nm', 'transistor\n100 nm'), COB, -1)): a.plot([x], [f], 'o', color=c, ms=7); a.text(x*{GR: 1.6, COB: .8}[c], f*{GR: 6, COB: .12}[c], l, ha={GR: 'left', COB: 'center'}[c], va='center', fontsize=10, color=c)
    a.set_xlabel(T('elektronun aldığı yol (µm)', 'distance the electron travels (µm)')); a.set_ylabel(T('geçiş süresi sınırı (GHz)', 'transit-time limit (GHz)')); a.legend(frameon=False, fontsize=10, loc='upper right'); a.set_ylim(1e-2, 1e6); a = ax[1]; n = np.arange(0, 13); P = birlestir(n)
    a.semilogy(n, 2.**n*100/1e3, color=GR, lw=1.6, ls='--', label=T('kayıpsız', 'lossless')); a.semilogy(n, P/1e3, 'o-', color=ACC, lw=2, ms=5, label=T('kat başına 0,2 dB', '0.2 dB per stage')); a.set_xlabel(T('ikili birleştirme katı', 'two-way combining stages')); a.set_ylabel(T('toplam güç (kW)', 'total power (kW)')); a.legend(frameon=False, fontsize=10)
    for z in (4, 8): a.annotate(f'{2**z} ' + T('transistör', 'transistors'), (z, P[z]/1e3), (z + .7, P[z]/1e3*.35), fontsize=10)
    for a in ax: [a.spines[z].set_visible(False) for z in ('top', 'right')]
    out(fig, 't1-02-sinir')
    print('v(250V)', np.sqrt(2*q*250/me), 't 1mm ns', vakum(1e-3, 250)*1e9, 'GHz', 1/(2*np.pi*vakum(1e-3, 250))/1e9, '| 100 nm ps', 1e-7/1e5*1e12, 1e5/(2*np.pi*1e-7)/1e9)
    for z in range(13): print(z, 2**z, round(P[z]), round(10**(-.02*z), 3))
