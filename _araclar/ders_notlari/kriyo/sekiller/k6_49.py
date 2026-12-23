from k6_48 import *

if __name__ == '__main__':
    fig, a = canvas(9.4, 5, 100, 56)
    for y, tt, s, c in ((45, '300 K', T('uygulama, algoritma, klasik bilgisayar', 'application, algorithm, classical computer'), ACC), (32, '3–50 K', T('denetim ve okuma: DAC, ADC, LNA, PLL', 'control and readout: DAC, ADC, LNA, PLL'), MOR), (19, '0,1–0,8 K' if T(1, 0) == 1 else '0.1–0.8 K', T('yönlendirme, seçici, zayıflatıcı', 'routing, multiplexer, attenuators'), COB), (6, '20 mK', T('kübitler, dolaştırıcılar', 'qubits, circulators'), BK)):
        a.add_patch(plt.Rectangle((20, y - 4.5), 64, 9, fc='none', ec=c, lw=1.8)); txt(a, 52, y, s, c, 11.5); txt(a, 18, y, tt, c, 12, ha='right')
        if y > 6: arr(a, (40, y - 4.5), (40, y - 8.5), lw=1.3); arr(a, (64, y - 8.5), (64, y - 4.5), lw=1.3)
    txt(a, 39, 38.5, T('denetim', 'control'), GR, 10, ha='right'); txt(a, 65, 38.5, T('okuma', 'readout'), GR, 10, ha='left'); out(fig, 'k6-49-yigin')
    t = np.linspace(0, 300, 600); fig, a = plt.subplots(figsize=(8, 4)); T1, T2 = 100, 60
    a.plot(t, np.exp(-t/T1), color=ACC, lw=2.4, label=T('enerji: $e^{-t/T_1}$, $T_1$ = 100 µs', 'energy: $e^{-t/T_1}$, $T_1$ = 100 µs')); a.plot(t, .5*(1 + np.exp(-t/T2)*np.cos(2*np.pi*t/25)), color=COB, lw=1.8, label=T('girişim saçağı, $T_2$ = 60 µs', 'interference fringe, $T_2$ = 60 µs')); fmt(a); a.set_xlabel(T('bekleme süresi (µs)', 'waiting time (µs)')); a.set_ylabel(T('1 ölçme olasılığı', 'probability of measuring 1')); a.set_ylim(0, 1.18); a.legend(frameon=False, fontsize=10, ncol=2, loc='upper center'); out(fig, 'k6-49-esevre')
    for g in (30e-9, 200e-9): print('hata/kapı', g, g/3*(1/100e-6 + 1/60e-6), 'kapı sayısı', 60e-6/g)
