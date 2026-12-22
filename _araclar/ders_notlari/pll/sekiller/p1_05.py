"""P1-05 şekilleri: mikserli PD eğrisi ve eğimi, frekans hatası ile süzgeç bandı, kilit noktasına göre döngü hızı."""
from ortak import *
K, FP = 2*np.pi*1e6, 10e6


def settle(ph, d, t):
    """Ortalanmış birinci derece döngü: dphi/dt = w - K sin(phi); ph'de kilitliyken giriş fazı d kadar sıçrar."""
    w = K*np.sin(ph); y = np.zeros_like(t); y[0] = ph + d; h = t[1] - t[0]; f = lambda p: w - K*np.sin(p)
    for i in range(1, len(t)):
        p = y[i - 1]; k1 = f(p); k2 = f(p + h/2*k1); y[i] = p + h*k2
    return y - ph


if __name__ == '__main__':
    x = np.linspace(-np.pi, np.pi, 400); fig, a = plt.subplots(figsize=(8, 4.1)); a.plot(x, .5*np.sin(x), color=COB, lw=2.4); a.axhline(0, color=GR, lw=.8); a.axvline(0, color=GR, lw=.8); a.axvspan(-np.pi/2, np.pi/2, color=COB, alpha=.07)
    for p, w in ((0, .55), (np.pi/4, .55), (3*np.pi/4, .55)):
        u = np.array([p - w, p + w]); a.plot(u, .5*np.sin(p) + .5*np.cos(p)*(u - p), color=ACC, lw=2); a.plot([p], [.5*np.sin(p)], 'o', color=ACC)
    for x0, y0, s in ((.12, -.1, '$K_{PD}$ = 0,5'), (.95, .24, '0,35'), (2.5, .42, '−0,35')): a.text(x0, y0, s if LANG == 'tr' else s.replace(',', '.'), fontsize=11, color=ACC)
    a.text(-1.45, .43, T('kararlı kol', 'stable branch'), fontsize=10.5, color=COB); a.set_xticks(np.pi*np.array([-1, -.5, 0, .5, 1])); a.set_xlabel(T('faz hatası $\\phi_e$', 'phase error $\\phi_e$')); a.set_ylabel(T('ortalama $V_e$ (V)', 'average $V_e$ (V)')); fmt(a); a.set_xticklabels(['−π', '−π/2', '0', 'π/2', 'π']); out(fig, 'p1-05-pd')
    f = np.logspace(5, 9, 300); G = lambda f: 1/np.hypot(1, f/FP); fig, (a, b) = plt.subplots(1, 2, figsize=(9.8, 3.8)); a.semilogx(f/1e6, 20*np.log10(G(f)), color=GR, lw=2.2); t = np.linspace(0, .5, 1500)
    for d, c, l in ((3e6, COB, r'$\Delta\omega_1$'), (60e6, ACC, r'$\Delta\omega_2$')):
        a.plot([d/1e6]*2, [-45, 20*np.log10(G(d))], color=c, lw=3); a.text(d/1e6*1.15, -43, l, color=c, fontsize=12); b.plot(t, .5*G(d)*np.sin(2*np.pi*d*t*1e-6 - np.arctan(d/FP)), color=c, lw=1.6, label=f'{d/1e6:g} MHz')
    a.axvline(10, color=GR, lw=.8, ls='--'); a.text(11, 1, r'$\omega_{-3dB}$', fontsize=11); a.set_ylim(-45, 4); a.set_xlabel(T('frekans (MHz)', 'frequency (MHz)')); a.set_ylabel(T('süzgeç kazancı (dB)', 'filter gain (dB)')); b.set_xlabel(T('zaman (µs)', 'time (µs)')); b.set_ylabel(T('süzgeç çıkışı (V)', 'filter output (V)')); b.legend(frameon=False, fontsize=10, title=T('frekans hatası', 'frequency error'), loc='upper right'); b.set_ylim(-.6, 1.05); fmt(a, b); a.set_xticks([.1, 1, 10, 100, 1000]); a.set_xticklabels([dec(v) for v in (.1, 1, 10, 100, 1000)]); out(fig, 'p1-05-suzgec')
    t = np.linspace(0, 3e-6, 3001); fig, a = plt.subplots(figsize=(8, 3.8))
    for p, c in ((0, COB), (45, GR), (75, ACC)):
        y = settle(np.radians(p), np.radians(2), t); a.plot(t*1e6, np.degrees(y), color=c, lw=2.3, label=f'{p}°'); print(p, 'tau us', np.interp(-np.exp(-1), -y/y[0], t)*1e6, 'teori', 1e6/(K*np.cos(np.radians(p))), 'bant MHz', np.cos(np.radians(p)))
    a.set_xlabel(T('zaman (µs)', 'time (µs)')); a.set_ylabel(T('kalan sapma (°)', 'remaining deviation (°)')); a.legend(frameon=False, title=T('kilitteki faz hatası', 'phase error in lock')); fmt(a); out(fig, 'p1-05-hiz')
    if LANG == 'tr': print('G', G(3e6), G(60e6), 'VCO 10mV 1MHz @ 100k, 10M', [2e6*.01/q for q in (1e5, 1e7)], 'rad')
