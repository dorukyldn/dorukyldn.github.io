"""P7-54 şekilleri: UP-DN akım uyumsuzluğunda kararlı hal dalgaları ve referans çıkıntısı. fR 25 MHz, N 40, ICP 100 uA, KVCO 300 MHz/V, R 8,4 kohm, C1 76 pF, C2 4,7 pF (birim kazanç 1 MHz, sıfır 250 kHz, kutup 4 MHz), örtüşme 250 ps."""
from ortak import *
FR, I0, KV, R, C1, C2, TOV = 25e6, 100e-6, 300e6, 8.4e3, 76e-12, 4.7e-12, 250e-12
TR = 1/FR


def Z(f, c2=C2): s = 2j*np.pi*np.asarray(f, float); y = s*C1/(1 + s*R*C1) + s*c2; return 1/y


def har(d, m=1):
    """Dikdörtgen darbelerin (başlangıç, süre, akım) m. Fourier bileşeni, tek yanlı genlik (A)."""
    w = 2*np.pi*m*FR; return 2/TR*sum(i*(np.exp(-1j*w*a) - np.exp(-1j*w*(a + b)))/(1j*w) for a, b, i in d)


def cik(I, m=1, c2=C2): return 20*np.log10(KV*abs(I*Z(m*FR, c2))/(2*m*FR))


def statik(e, tov=TOV): to = e*tov; return [(0, to, -I0), (to, tov, e*I0)]


def dalga(d, n=60000, H=4000, c2=C2, son=1.2e-9, bas=-.2e-9):
    """Kararlı hal Vctrl dalgalanması, Fourier toplamı (ortalamasız)."""
    t = np.linspace(bas, son, 1400); v = np.zeros(len(t))
    for m in range(1, H): v += np.real(har(d, m)*Z(m*FR, c2)*np.exp(2j*np.pi*m*FR*t))
    return t, v


if __name__ == '__main__':
    e = .2; d = statik(e); t = np.linspace(-.2e-9, 1e-9, 2400); i = sum(q*((t >= a) & (t < a + b)) for a, b, q in d); fig, ax = plt.subplots(4, 1, figsize=(8.4, 5.6), sharex=True); k = lambda a, b: 1.*((t >= a) & (t < b)); to = e*TOV
    ax[0].plot(t*1e12, k(to, to + TOV), color=COB, lw=2); ax[1].plot(t*1e12, k(0, to + TOV), color=ACC, lw=2); ax[2].plot(t*1e12, i*1e6, color=BK, lw=2); tt, v = dalga(d, son=1e-9); ax[3].plot(tt*1e12, (v - v[0])*1e3, color=COB, lw=2)
    for x, n in zip(ax, ('UP', 'DN', '$i_{CP}$ (µA)', '$V_{ctrl}$ (mV)')): x.set_ylabel(n)
    for x in ax[:2]: x.set_yticks([]); x.set_ylim(-.15, 1.25)
    ax[0].text(to*1e12 + 125, .35, T('örtüşme 250 ps', 'overlap 250 ps'), ha='center', color=GR); ax[2].text(60, -70, T('kayma 50 ps', 'offset 50 ps'), color=ACC); ax[2].text(320, 25, '$\\Delta I$ = 20 µA', color=COB); fmt(*ax); ax[0].set_yticks([]); ax[1].set_yticks([]); ax[3].set_xlabel(T('zaman (ps)', 'time (ps)')); out(fig, 'p7-54-dalga'); print('dalga tepe mV', (v - v[0]).min()*1e3, (v - v[0]).max()*1e3)
    E = np.geomspace(.005, .3, 40); fig, a = plt.subplots(figsize=(8.2, 3.9)); tek = [cik(har([statik(q)[0]])) for q in E]; tam = [cik(har(statik(q))) for q in E]; a.plot(E*100, tek, '--', color=GR, lw=2, label=T('yalnız kayma darbesi', 'offset pulse only')); a.plot(E*100, tam, color=COB, lw=2.4, label=T('iki darbe birlikte', 'both pulses')); a.set_xscale('log'); a.set_xlabel(T('akım uyumsuzluğu (%)', 'current mismatch (%)')); a.set_ylabel(T('referans çıkıntısı (dBc)', 'reference spur (dBc)')); a.legend(frameon=False)
    from matplotlib.ticker import FixedLocator, NullLocator
    a.xaxis.set_major_locator(FixedLocator([.5, 1, 2, 5, 10, 20])); a.xaxis.set_minor_locator(NullLocator()); a.xaxis.set_major_formatter(FMT); fmt(a); out(fig, 'p7-54-cikinti')
    for q in (.01, .05, .1, .2): s = statik(q); print(q, 'Toff ps', q*TOV*1e12, 'faz', q*TOV*FR*360, 'tek', cik(har(s[:1])), 'tam', cik(har(s)), 'C2siz tek', cik(har(s[:1]), c2=1e-18), 'har', [round(cik(har(s, m), m), 1) for m in (1, 2, 3)], 'tov500', cik(har(statik(q, 5e-10))))
    print('Z', abs(Z(FR)), 'esik oran', 2*np.pi*FR*TOV/2, 20*np.log10(2*np.pi*FR*TOV/2))
    IL = 10e-9; tl = IL*TR/I0; print('sizinti 10 nA', cik(har([(0, tl, I0)])), 'kayma ps', tl*1e12)
