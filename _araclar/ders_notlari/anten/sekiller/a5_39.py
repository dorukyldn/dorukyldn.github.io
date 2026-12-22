"""A5-39 şekilleri: boşluktan beslemeli 1+6+1 dizi (faz gecikmesi, aydınlatma) ve faz kaydırıcı bit sayısının hüzmeye etkisi."""
from ortak import *
from dizi import dog, olc

if __name__ == '__main__':
    l = 299.792/5.7; h, s = 25.85, 33.; r = np.hypot(h, s); print('λ', l, 'h/λ', h/l, 's/λ', s/l, 'ek yol', r - h, 'faz', (r - h)/l*360, 'açı', np.degrees(np.arctan(s/h)), 'uzaklık dB', 20*np.log10(h/r), 'frekans farkı %', (13.1/12.7 - 1)*100); t = np.arctan(s/h); E = 20*np.log10(abs(np.cos(np.pi*.25*np.sin(t)*1.6))); Hh = 20*np.log10(np.cos(t)*np.sinc(.4*np.sin(t))); print('eleman E,H', E, Hh)
    for Q in (30, 50, 80): print('Q', Q, 'faz', np.degrees(np.arctan(2*Q*.0315)))
    for a_, e in ((1, 0), (.45, 0), (.45, 40), (.45, 110), (1, 110)): w = 1 + 6*a_*np.exp(1j*np.radians(e)); print('a', a_, 'faz hatası', e, 'dik yön kaybı', 20*np.log10(abs(w)/(1 + 6*a_)), 'aydınlatma verimi', 10*np.log10((1 + 6*a_)**2/7/(1 + 6*a_**2)))
    N, d, a0 = 8, .5, 20.; n = np.arange(N); de = -2*np.pi*d*np.sin(np.radians(a0)); fig, ax = plt.subplots(1, 2, figsize=(10.4, 3.7), gridspec_kw=dict(width_ratios=[1, 1.15])); print('adım', np.degrees(de)); a = ax[0]
    a.set_xlim(-3, 3); a.set_ylim(-.35, 3.3); a.axis('off'); a.plot([-2.8, 2.8], [0, 0], color=BK, lw=3); a.plot([-.55, .55], [.16]*2, color=ACC, lw=5)
    for x, w in ((-2, .5), (0, .55), (2, .5)): a.plot([x - w, x + w], [2.2]*2, color=COB, lw=5); a.annotate('', (x*.86, 2.08), (x*.1, .28), arrowprops=dict(arrowstyle='->', color=GR if x else BK, lw=1.6)); a.annotate('', (x, 3.1), (x, 2.4), arrowprops=dict(arrowstyle='->', color=COB, lw=1.6))
    txt(a, .42, 1.2, 'λ₀/2', fs=11); txt(a, 1.75, .95, T('+110°', '+110°'), GR, fs=11); txt(a, -1.7, .35, T('beslenen yama', 'fed patch'), ACC, fs=10.5)
    b = ax[1]; phi = np.linspace(0, 180, 7201)
    for k, c, ad in ((None, COB, T('sürekli faz', 'continuous phase')), (3, BK, T('3 bit', '3 bits')), (2, ACC, T('2 bit', '2 bits'))):
        p = n*de; q = 2*np.pi/2**k if k else 0; p = np.round(p/q)*q if k else p; P, D = dog(np.exp(1j*p), d, 0., phi); o = olc(P, D); print(k, 'tepe', 90 - o[0], 'D', 10*np.log10(o[1]), 'yan', o[3], 'fazlar', np.degrees(p).round()); b.plot(90 - P, 10*np.log10(D + 1e-6), color=c, lw=2, label=ad)
    b.set_ylim(-15, 14); b.set_xlim(-90, 90); b.set_xlabel(T('dik yönden açı (°)', 'angle from broadside (°)')); b.set_ylabel(T('yönlülük (dB)', 'directivity (dB)')); b.legend(frameon=False, fontsize=9.5, loc='upper left'); fmt(b); fig.subplots_adjust(wspace=.15); out(fig, 'a5-39-bosluk')
