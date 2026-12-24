"""T5-31 şekilleri: T kapı ve alan plakaları; kapı-savak aralığının seçimi."""
from t5_30 import *


def aralik(Lgd, Rc=.4, Rsh=300., Lgs=.8, Lg=.25, I=1., Eo=80., v=1.4e7, pay=.75):
    """Lgd (µm): delinme V, besleme V, diz V, W/mm, en yüksek verim, gecikme payı fT (GHz)."""
    VB = Eo*Lgd; Ron = 2*Rc + Rsh*(Lgs + Lg + Lgd)*1e-3; Vk = I*Ron*1.25; Vd = pay*VB/2 + Vk/2; P = I*(Vd - Vk)/4; t = (Lg + .15 + .12*Lgd)*1e-4/v; return VB, Vd, Vk, P, (Vd - Vk)/Vd*.785, 1/(2*np.pi*t)/1e9


if __name__ == '__main__':
    fig, a = canvas(9.2, 4.4, 122, 56); kat(a, 4, 98, 4, 14, COB, .22); kat(a, 4, 98, 14, 18, MOR, .4); a.plot([4, 98], [13, 13], color=ACC, lw=1.6, ls='--'); kat(a, 4, 18, 13, 26, BK, .75); kat(a, 84, 98, 13, 26, BK, .75); kat(a, 18, 84, 18, 34, GR, .22)
    kat(a, 34, 40, 18, 25, ACC, .85); kat(a, 31, 50, 25, 29, ACC, .85); kat(a, 4, 9, 26, 40, BK, .75); kat(a, 4, 62, 37, 41, BK, .55); kat(a, 9, 18, 26, 34, GR, .22)
    kat(a, 9, 84, 34, 37, GR, .22); txt(a, 11, 20, 'S', '#ffffff', 12); txt(a, 91, 20, 'D', '#ffffff', 12); txt(a, 37, 21.5, 'G', '#ffffff', 11)
    txt(a, 111, 39, T('kaynak plakası', 'source plate'), BK, 10); txt(a, 111, 27, T('kapı plakası', 'gate plate'), ACC, 10); txt(a, 111, 31, 'SiN', GR, 10); txt(a, 111, 16, 'AlGaN', MOR, 10); txt(a, 111, 9, 'GaN', COB, 10); a.annotate('', (40, 46), (84, 46), arrowprops=dict(arrowstyle='<|-|>', color=GR)); txt(a, 62, 49, '$L_{GD}$', GR, 12); a.set_ylim(2, 52); out(fig, 't5-31-plaka')
    L = np.linspace(.6, 7, 120); r = np.array([aralik(x) for x in L]); fig, ax = plt.subplots(1, 2, figsize=(9.8, 3.8)); ax[0].plot(L, r[:, 3], color=ACC, lw=2.4); ax[0].set_ylabel(T('güç (W/mm)', 'power (W/mm)')); ax[1].plot(L, r[:, 5], color=COB, lw=2.4); ax[1].set_ylabel(T('$f_T$ sınırı (GHz)', '$f_T$ limit (GHz)')); ax[1].set_ylim(0, None); ax[0].set_ylim(0, None)
    for a in ax: a.set_xlabel(T('kapı–savak arası (µm)', 'gate–drain spacing (µm)'))
    fmt(*ax); out(fig, 't5-31-aralik')
    for x in (1, 2, 3, 5): print(x, [round(float(q), 2) for q in aralik(x)])
    g = lambda d, v=1.5e7: 8.9*8.854e-12*v*1e-2/(d*1e-9)*1e-3
    print('gm', [(d, round(g(d), 2), [(R, round(g(d)/(1 + g(d)*R), 2)) for R in (.8, .3)]) for d in (25, 10)])
