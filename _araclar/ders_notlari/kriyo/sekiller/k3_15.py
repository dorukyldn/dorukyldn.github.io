"""K3-15 şekilleri: sıcaklık merdiveni, soğutmanın elektrik bedeli, kapalı çevrim kriyostat."""
from k2_14 import *


def bedel(Tc, eta=1., Th=300.): return (Th - Tc)/Tc/eta      # 1 W soğutma için giriş gücü


if __name__ == '__main__':
    fig, a = plt.subplots(figsize=(9, 3.9)); a.set_xscale('log'); a.set_xlim(600, .004); a.set_ylim(0, 10); a.set_yticks([])
    for x, l, u, c, y in ((300, '300 K', T('oda', 'room'), GR, 4), (77.4, '77 K', T('sıvı azot', 'liquid nitrogen'), COB, 6.3), (27.1, '27 K', T('sıvı neon', 'liquid neon'), MOR, 4), (4.22, dec(4.2) + ' K', T('sıvı helyum:\nkriyo-CMOS', 'liquid helium:\ncryo-CMOS'), ACC, 6.3), (2.7, dec(2.7) + ' K', T('derin uzay ışıması', 'deep-space\nbackground'), GR, 2.8), (.015, '10–20 mK', T('kübitler', 'qubits'), COB, 6.3)): a.plot([x, x], [0, y], color=c, lw=2.2); a.plot(x, y, 'o', color=c, ms=7); a.text(x, y + .45, l + '\n' + u, ha='left' if x == 2.7 else 'center', va='bottom', fontsize=10.5)
    a.set_xlabel(T('sıcaklık (K), logaritmik ve soğuk sağda', 'temperature (K), logarithmic, cold on the right')); a.set_xticks([100, 10, 1, .1, .01]); a.set_xticklabels([dec(v) for v in (100, 10, 1, .1, .01)]); [a.spines[s].set_visible(False) for s in ('top', 'right', 'left')]; out(fig, 'k3-15-merdiven')
    fig, a = plt.subplots(figsize=(8.4, 4.1)); t = np.geomspace(1, 200, 300)
    for e, c, l in ((1, GR, T('ideal (Carnot)', 'ideal (Carnot)')), (.1, COB, T('Carnot’nun %10’u', '10% of Carnot')), (.01, ACC, T('Carnot’nun %1’i', '1% of Carnot'))): a.loglog(t, bedel(t, e), color=c, lw=2.2, label=l)
    for x in (4.2, 77): a.axvline(x, color=GR, lw=.9, ls=':'); a.text(x*1.06, 1.5e4, dec(x) + ' K', fontsize=10)
    a.set_xlabel(T('soğuk kat sıcaklığı (K)', 'cold-stage temperature (K)')); a.set_ylabel(T('1 W için elektrik gücü (W)', 'electrical power per 1 W (W)')); a.legend(frameon=False, loc='lower left'); fmt(a); out(fig, 'k3-15-bedel')
    fig, a = canvas(9.2, 3.9, 100, 42)
    for x, y, w, h0, l, c in ((4, 6, 20, 16, T('depo kabı\nsıvı helyum', 'storage dewar\nliquid helium'), COB), (39, 6, 22, 24, T('kriyostat\n\nçip', 'cryostat\n\nchip'), ACC), (76, 24, 20, 12, T('geri kazanım\npompa + sıvılaştırma', 'recovery\npump + liquefier'), MOR), (76, 4, 20, 12, T('sıcaklık denetleyici', 'temperature\ncontroller'), GR)): a.add_patch(plt.Rectangle((x, y), w, h0, fc=c, alpha=.16, ec=c, lw=1.6)); txt(a, x + w/2, y + h0/2, l, fs=10.5)
    A = lambda p, r, c: a.annotate('', r, p, arrowprops=dict(arrowstyle='-|>', color=c, lw=1.8)); A((24, 14), (39, 14), COB); txt(a, 31.5, 17, T('sifon', 'siphon'), fs=10); A((61, 27), (76, 30), MOR); txt(a, 68, 32, T('gaz', 'gas'), fs=10); A((61, 11), (76, 11), GR); txt(a, 68.5, 14, T('algılayıcı', 'sensor'), fs=10); A((76, 7), (61, 7), GR); txt(a, 68.5, 4, T('ısıtıcı, akış', 'heater, flow'), fs=10); a.plot([86, 86, 14], [36, 40, 40], color=MOR, lw=1.8); A((14, 40), (14, 22), MOR); out(fig, 'k3-15-kriyostat')
    for tc in (77, 20, 4.2, 4, 1, .02): print(tc, 'Carnot W/W', bedel(tc), '%1', bedel(tc, .01))
    print('He L/saat/W', 3600/(20.7e3*.125), 'N2', 3600/(199e3*.807), 'gaz/gizli', 5.19*296/20.7)
