"""T1-03 şekilleri: aşağı çevirme ve görüntü frekansı, MMIC kesiti, gürültü zinciri ve sıkışma."""
from t1_02 import *


def zincir(*k):
    """(gürültü dB, kazanç dB) katlarından toplam gürültü çarpanı (dB) ve kat payları."""
    F, G, pay = 1., 1., []
    for nf, g in k: d = (10**(nf/10) - 1)/G; F += d; pay.append(d); G *= 10**(g/10)
    return 10*np.log10(F), pay


if __name__ == '__main__':
    fig, a = plt.subplots(figsize=(9.4, 3.3)); a.set_xlim(-.6, 10.6); a.set_ylim(0, 1.75)
    for x, h, c, l in ((1, .7, COB, T('ara frekans\n0,1 GHz', 'intermediate\n0.1 GHz')), (6.2, .55, COB, T('sinyal\n10,0 GHz', 'signal\n10.0 GHz')), (7.7, 1, BK, T('yerel osilatör\n10,1 GHz', 'local oscillator\n10.1 GHz')), (9.2, .55, ACC, T('görüntü\n10,2 GHz', 'image\n10.2 GHz'))): a.annotate('', (x, h), (x, 0), arrowprops=dict(arrowstyle='-|>', color=c, lw=2.4)); a.text(x, h + .05, l, ha='center', va='bottom', color=c, fontsize=10.5)
    a.annotate('', (1.35, .3), (5.95, .3), arrowprops=dict(arrowstyle='-|>', color=GR, lw=1.3)); a.text(3.6, .36, T('karıştırıcı farkı alır', 'the mixer takes the difference'), ha='center', color=GR, fontsize=10.5); a.text(3.55, -.09, '//', ha='center', va='center', fontsize=14); a.set_yticks([]); a.set_xticks([]); a.set_xlabel(T('frekans (ölçeksiz)', 'frequency (not to scale)')); [a.spines[z].set_visible(False) for z in ('left', 'right', 'top')]; out(fig, 't1-03-karistirma')
    # MMIC kesiti
    fig, a = canvas(9.6, 4, 120, 50); a.add_patch(plt.Rectangle((6, 12), 108, 16, fc=COB, alpha=.14, ec=GR)); a.add_patch(plt.Rectangle((6, 9), 108, 3, fc=ACC, alpha=.55, lw=0)); P = lambda x, y, w, h, c=ACC, al=.6: a.add_patch(plt.Rectangle((x, y), w, h, fc=c, alpha=al, lw=0))
    [P(x, 28, 5, 2) for x in (13, 25)]; P(20.5, 28, 2, 2.6, BK, .8); P(11, 26, 21, 2, COB, .5)
    P(42, 28, 17, 1.6); P(42, 29.6, 17, 1.2, GR, .5); P(42, 30.8, 17, 1.6); [P(x, 28, 2.6, 2) for x in (68, 72.5, 77, 81.5)]; a.add_patch(plt.Polygon([(96, 28), (104, 28), (107, 12), (93, 12)], fc=ACC, alpha=.55, lw=0)); P(93, 28, 14, 1.8)
    for x, l in ((21.5, T('transistör', 'transistor')), (50.5, T('kapasitör', 'capacitor')), (76, T('bobin', 'inductor')), (100, T('toprak\ngeçişi', 'ground\nvia'))): txt(a, x, 38 if '\n' not in l else 39, l, fs=11)
    txt(a, 48, 20, T('yarı iletken taban (~100 µm)', 'semiconductor substrate (~100 µm)'), fs=11); txt(a, 60, 5, T('arka yüzde ortak toprak', 'common ground on the back'), ACC, 11); out(fig, 't1-03-mmic')
    fig, ax = plt.subplots(1, 2, figsize=(9.6, 4)); a = ax[0]; K = ((T('LNA önde', 'LNA first'), ((.5, -.5), (2, 20), (10, -7), (5, 30))), (T('LNA yok', 'no LNA'), ((.5, -.5), (10, -7), (5, 30)))); C = {2: (GR, COB, ACC, BK), 1: (GR, ACC, BK)}
    AD = (T('anahtar', 'switch'), 'LNA', T('karıştırıcı', 'mixer'), T('ara frekans katı', 'IF stage'))
    V = [zincir(*z[1]) for z in K]; R = [V[0][1], [V[1][1][0], 0, *V[1][1][1:]]]; b = np.ones(2)
    for j, c in enumerate((GR, COB, ACC, BK)): h = np.array([r[j] for r in R]); a.bar([0, 1], h, bottom=b, color=c, width=.55, label=AD[j], alpha=.8); b += h
    [a.text(i, b[i] + .5, 'NF = ' + dec(round(V[i][0], 1)) + ' dB', ha='center', fontsize=10.5) for i in (0, 1)]; a.set_xticks([0, 1]); a.set_xticklabels([z[0] for z in K]); a.set_ylabel(T('gürültü çarpanı (doğrusal)', 'noise factor (linear)')); a.set_ylim(0, b.max()*1.15); a.legend(frameon=False, fontsize=9.5, loc='upper left')
    a = ax[1]; pin = np.linspace(-30, 10, 400); p1 = 15.; G = 20; psat = 10**((p1 + 2.2)/10); lin = 10**((pin + G)/10); o = 10*np.log10(lin/(1 + (lin/psat)**2)**.5); i = np.argmin(abs(pin + G - o - 1)); a.plot(pin, pin + G, color=GR, ls='--', lw=1.4); a.plot(pin, o, color=COB, lw=2.3); a.plot([pin[i]], [o[i]], 'o', color=ACC); a.annotate(T('1 dB sıkışma\n', '1 dB compression\n') + dec(round(o[i], 1)) + ' dBm', (pin[i], o[i]), (-6, 2), fontsize=10.5, arrowprops=dict(arrowstyle='-', color=ACC)); a.set_xlabel(T('giriş gücü (dBm)', 'input power (dBm)')); a.set_ylabel(T('çıkış gücü (dBm)', 'output power (dBm)')); a.set_ylim(-10, 28); fmt(ax[0], a); ax[0].set_xticks([0, 1]); ax[0].set_xticklabels([z[0] for z in K]); out(fig, 't1-03-gurultu')
    print(V, 'P1dB', o[i], '15 dBm mW', 10**1.5)
    print('LNA NF 1:', zincir((.5, -.5), (1, 20), (10, -7), (5, 30))[0], 'anahtar 1,5 dB:', zincir((1.5, -1.5), (2, 20), (10, -7), (5, 30))[0], 'LNA G10', zincir((.5, -.5), (2, 10), (10, -7), (5, 30))[0])
    for f in (10e9, 30e9): print(f/1e9, 'λ/4 mm (εeff 8)', c0/f/np.sqrt(8)/4*1e3, 'XL .5nH', 2*np.pi*f*.5e-9, 'Xc 1pF', 1/(2*np.pi*f*1e-12), 'via 20pH', 2*np.pi*f*20e-12)
    print('1 pF, 300 pF/mm2 kenar µm', np.sqrt(1/300)*1e3)
