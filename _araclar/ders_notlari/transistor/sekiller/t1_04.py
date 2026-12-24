"""T1-04 şekilleri: telefon ve baz istasyonunda aygıt haritası, diz gerilimi, güç zinciri."""
from t1_03 import *
MOR = '#8a5fbf'


def verim_b(V, Vk):
    """Diz gerilimi Vk olan B sınıfı katın tepe drenaj verimi."""
    return np.pi/4*(1 - Vk/V)


def zincir_verim(Pout, G, eta, eta_s):
    """Sürücü + son kat: (son kat DC, sürücü DC, toplam verim); G son katın kazancı (dB)."""
    a, b = Pout/eta, Pout/10**(G/10)/eta_s; return a, b, Pout/(a + b)


if __name__ == '__main__':
    fig, a = canvas(9.8, 5, 130, 66); S = (T('TELEFON', 'PHONE'), T('BAZ İSTASYONU', 'BASE STATION'))
    B = [((14, T('İşlemci\nve bellek', 'Processor\nand memory'), 'CMOS\nFinFET', COB), (40, T('Alıcı-verici', 'Transceiver'), 'CMOS\nSiGe BiCMOS', COB), (66, 'LNA', 'SiGe HBT\nRF SOI\nGaAs pHEMT', MOR), (91, T('Anahtar', 'Switch'), 'RF SOI', COB), (116, T('Güç kuvv.', 'Power amp.'), 'InGaP/GaAs\nHBT', ACC)),
         ((14, T('Sayısal\nişleme', 'Digital\nprocessing'), 'CMOS', COB), (40, T('Alıcı-verici', 'Transceiver'), 'CMOS\nSiGe BiCMOS', COB), (66, 'LNA', 'GaAs pHEMT\nSiGe HBT', MOR), (91, T('Sürücü', 'Driver'), 'GaAs\nLDMOS', MOR), (116, T('Güç kuvv.', 'Power amp.'), 'GaN HEMT\nLDMOS', ACC))]
    for i, r in enumerate(B):
        y = 53 - i*34; txt(a, 1, y + 10, S[i], GR, 11, ha='left')
        for x, n, d, c in r: box(a, x, y, 23, 11, n, fs=10.5); txt(a, x, y - 13, d, c, 10.5)
    out(fig, 't1-04-harita')
    fig, ax = plt.subplots(1, 2, figsize=(9.6, 4)); a = ax[0]; v = np.linspace(0, 7, 400)
    for vk, c, l in ((.5, COB, T('diz 0,5 V', 'knee 0.5 V')), (1.5, ACC, T('diz 1,5 V', 'knee 1.5 V'))):
        a.plot(v, np.tanh(v/vk*1.8), color=c, lw=2.2, label=l); a.plot([vk, 3.4], [.95, 0], color=c, lw=1.3, ls='--'); a.plot([vk], [.95], 'o', color=c)
    a.axvline(3.4, color=GR, lw=1, ls=':'); a.text(3.5, .5, T('besleme\n3,4 V', 'supply\n3.4 V'), color=GR, fontsize=10.5); a.set_xlabel(T('çıkış gerilimi (V)', 'output voltage (V)')); a.set_ylabel(T('akım (tepeye göre)', 'current (relative to peak)')); a.set_ylim(0, 1.3); a.legend(frameon=False, fontsize=10, loc='upper right', ncol=2)
    a = ax[1]; V = np.linspace(2, 30, 300)
    for vk, c in ((.5, COB), (1.5, ACC), (3, GR)): a.plot(V[V > vk], 100*verim_b(V[V > vk], vk), color=c, lw=2.2, label=T('diz ', 'knee ') + dec(vk) + ' V')
    a.axhline(100*np.pi/4, color=GR, lw=1, ls=':'); a.text(29.5, 80, '%78,5' if LANG == 'tr' else '78.5 %', ha='right', color=GR, fontsize=10.5); a.set_xlabel(T('besleme gerilimi (V)', 'supply voltage (V)')); a.set_ylabel(T('B sınıfı en yüksek verim (%)', 'peak class-B efficiency (%)')); a.set_ylim(0, 90); a.legend(frameon=False, fontsize=10, loc='lower right'); fmt(*ax); out(fig, 't1-04-diz')
    fig, a = canvas(9.4, 2.9, 120, 36)
    for x, n, s in ((38, T('Sürücü', 'Driver'), '+10 dB'), (80, T('Son kat', 'Final stage'), '+15 dB')): a.add_patch(plt.Polygon([(x - 9, 9), (x - 9, 27), (x + 9, 18)], fc='none', ec=BK, lw=1.6)); txt(a, x, 31, n); txt(a, x - 3.4, 18, s, fs=9.5)
    for p, q in ((14, 29), (47, 71), (89, 104)): arr(a, (p, 18), (q, 18))
    for x, l, c in ((9, '15 dBm\n32 mW', COB), (59, '25 dBm\n316 mW', MOR), (111, '40 dBm\n10 W', ACC)): txt(a, x, 18 if x != 59 else 11, l, c, 11.5)
    out(fig, 't1-04-surucu')
    for V, vk in ((3.4, .5), (3.4, 1.5), (28, 3), (28, 1.5)): print(V, vk, verim_b(V, vk), 'R 2W', (V - vk)**2/4, 'R 40W', (V - vk)**2/80)
    print(zincir_verim(10, 15, .6, .25), zincir_verim(10, 10, .6, .25)); print('kTB 2MHz', -174 + 10*np.log10(2e6), 'sinyal -130 dBm')
    for nf in (.8, 2, 13.7): print(nf, 10*np.log10(1 + 290*(10**(nf/10) - 1)/100))
