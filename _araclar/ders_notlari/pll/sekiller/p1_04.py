"""P1-04 şekilleri: mikserli basit PLL, çarpıcı çıkışının spektrumu, gerilim düzeyinde kilitlenme benzetimi."""
from ortak import *
F, KV, FP = 100e6, 2*np.pi*2e6, 10e6        # giriş 100 MHz, 2 MHz/V, RC kutbu 10 MHz


def sim(ph0=0., df=0., T_=2.5e-6, dt=.1e-9, fp=FP, F=F):
    """vin = sin(wt + ph0), vout = cos(phi_o), Ve = vin*vout ; serbest frekans F - df. Döndürür: t, Vc, faz hatası."""
    n = int(T_/dt); po = 0.; vc = 0.; a = 1 - np.exp(-2*np.pi*fp*dt); t = np.arange(n)*dt; V = np.zeros(n); E = np.zeros(n)
    pin = 2*np.pi*F*t + ph0; s = np.sin(pin); w0 = 2*np.pi*(F - df)
    import math
    for i in range(n):
        V[i] = vc; E[i] = pin[i] - po
        vc += a*(s[i]*math.cos(po) - vc); po += (w0 + KV*vc)*dt
    return t, V, E


if __name__ == '__main__':
    fig, a = canvas(9.4, 3.3, 100, 36); summ(a, 18, 24, 3.2, 'x'); arr(a, (4, 24), (14.8, 24)); arr(a, (21.2, 24), (33, 24)); x = np.linspace(33, 43, 60)
    a.plot([33, 34] + [34 + 8*(k + .5)/6 for k in range(6)] + [42, 43], [24, 24] + [25.6 if k % 2 == 0 else 22.4 for k in range(6)] + [24, 24], color=BK, lw=1.5); arr(a, (43, 24), (66, 24)); dot(a, 51, 24)
    a.plot([51, 51], [24, 18.6], color=BK, lw=1.5); a.plot([48, 54], [18.6]*2, color=BK, lw=1.8); a.plot([48, 54], [17]*2, color=BK, lw=1.8); a.plot([51, 51], [17, 13], color=BK, lw=1.5)
    for i, w in enumerate((3, 2, 1)): a.plot([51 - w, 51 + w], [13 - i*1.1]*2, color=BK, lw=1.4)
    box(a, 74, 24, 16, 10, 'VCO'); arr(a, (82, 24), (97, 24)); dot(a, 89, 24); arr(a, (89, 24), (89, 5), (18, 5), (18, 20.8))
    for p in ((7, 27, r'$V_{in}$'), (27, 27, r'$V_e$'), (38, 28.5, 'R'), (57, 17.8, 'C'), (59, 27, r'$V_c$'), (94, 27, r'$V_{out}$'), (18, 31, T('mikser = PD', 'mixer = PD')), (47, 34, T('RC = döngü süzgeci', 'RC = loop filter'))): txt(a, *p, fs=11)
    out(fig, 'p1-04-devre')
    f = np.logspace(5, 9, 400); H = 1/np.sqrt(1 + (f/FP)**2); fig, a = plt.subplots(figsize=(8, 3.8)); a.semilogx(f/1e6, 20*np.log10(H), color=COB, lw=2.2, label=T('RC süzgeç', 'RC filter'))
    a.plot([.15, .15], [-60, 0], color=ACC, lw=3); a.plot([200, 200], [-60, 0], color=GR, lw=3); a.plot([200], [-26], 'o', color=COB); a.text(.18, -42, T('faz hatası\n(DC dolayı)', 'phase error\n(near DC)'), color=ACC, fontsize=11); a.text(170, -50, r'$2\omega$', color=GR, fontsize=13, ha='right')
    a.set_ylim(-60, 5); a.set_xlabel(T('frekans (MHz)', 'frequency (MHz)')); a.set_ylabel(T('kazanç (dB)', 'gain (dB)')); a.legend(frameon=False, loc='lower center'); fmt(a); a.set_xticks([.1, 1, 10, 100, 1000]); a.set_xticklabels([dec(v) for v in (.1, 1, 10, 100, 1000)]); out(fig, 'p1-04-suzgec')
    fig, ax = plt.subplots(1, 2, figsize=(9.6, 3.8)); R = {}
    for k, (p, d, c, l) in enumerate(((np.radians(60), 0, COB, T('60° faz farkı', '60° phase offset')), (0, .5e6, ACC, T('0,5 MHz frekans farkı', '0.5 MHz frequency offset')))):
        t, V, E = R[k] = sim(p, d); ax[0].plot(t[::4]*1e6, np.degrees(E[::4]), color=c, lw=2, label=l); ax[1].plot(t[::3]*1e6, V[::3], color=c, lw=.8); m = t > 2e-6; print(l, 'son hata der', np.degrees(E[m].mean()), 'Vc', V[m].mean(), 'dalgalilik tepe', (V[m].max() - V[m].min())/2)
    ax[0].set_ylabel(T('faz hatası (°)', 'phase error (°)')); ax[1].set_ylabel(r'$V_c$ (V)'); ax[0].legend(frameon=False, fontsize=10)
    for q in ax: q.set_xlabel(T('zaman (µs)', 'time (µs)')); q.set_xlim(0, 2)
    fmt(*ax); out(fig, 'p1-04-kilit')
    if LANG == 'tr':
        att = 1/np.hypot(1, 20); b = .5*att*2e6/200e6; print('2w zayiflama', 20*np.log10(att), 'dalga V', .5*att, 'beta', b, 'yan bant dBc', 20*np.log10(b/2), 'faz payi', 90 - np.degrees(np.arctan(1/10)))
        t, V, E = sim(np.radians(170), 0); print('170 den', np.degrees(E[-1])); t, V, E = sim(np.radians(200), 0); print('200 den', np.degrees(E[-1])); t, V, E = sim(0, 1.3e6, 6e-6); print('1.3 MHz', np.degrees(E[-1]), 'tur', E[-1]/2/np.pi)
