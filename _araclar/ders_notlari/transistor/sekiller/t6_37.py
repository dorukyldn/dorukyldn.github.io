"""T6-37 şekilleri: parmaklı MOSFET yerleşimi; SOI katmanları; anahtarda kayıp ve yalıtım."""
from t6_36 import *


def anahtar(R, fom, f, Z=50.):
    """Seri anahtar: Ron (ohm), Ron·Coff (s) -> ekleme kaybı, yalıtım (dB)."""
    C = fom/R; X = 1/(1j*2*np.pi*f*C); return 20*np.log10(1 + R/2/Z), 20*np.log10(abs(1 + X/2/Z))


if __name__ == '__main__':
    fig, a = canvas(9.4, 4.2, 126, 54); kat(a, 6, 62, 14, 40, COB, .28)
    for i in range(5): x = 8 + 12*i; kat(a, x, x + 4, 15.5, 38.5, BK, .55); [a.plot(x + 2, y, 's', color='#ffffff', ms=4, zorder=6) for y in (19, 25, 31, 36)]; txt(a, x + 2, 43, 'SDSDS'[i], BK, 11.5)
    for i in range(4): x = 15 + 12*i; kat(a, x, x + 2, 9, 45, ACC, .9)
    kat(a, 13, 55, 6, 9.5, ACC, .5); kat(a, 13, 55, 45, 48.5, ACC, .5); txt(a, 34, 3, T('kapı iki uçtan beslenir', 'gate fed from both sides'), ACC, 10.5)
    for y0, y1, c, al, t in ((8, 22, GR, .35, T('yüksek dirençli Si', 'high-resistivity Si')), (22, 25, ACC, .5, T('tuzaklı katman', 'trap-rich layer')), (25, 34, MOR, .3, T('gömülü oksit', 'buried oxide')), (34, 39, COB, .45, T('ince aktif Si', 'thin active Si'))): kat(a, 74, 100, y0, y1, c, al); txt(a, 113.5, (y0 + y1)/2, t, BK, 9.5)
    kat(a, 84, 90, 39.5, 45, ACC, .85); txt(a, 87, 3, 'RF SOI', BK, 11); a.set_ylim(0, 51); out(fig, 't6-37-yerlesim')
    fig, a = plt.subplots(figsize=(7.6, 4)); R = np.logspace(-.3, 1.5, 100)
    for q, c in ((100, COB), (200, MOR), (400, ACC)): il, iso = anahtar(R, q*1e-15, 5e9); a.plot(il, iso, color=c, lw=2.4, label=f'{q} fs'); print(q, [(r, [round(float(z), 2) for z in anahtar(r, q*1e-15, 5e9)]) for r in (2., 4., 8.)])
    a.set_xlim(0, 1.5); a.set_ylim(0, 35); a.legend(frameon=False, title='$R_{on}C_{off}$'); a.set_xlabel(T('ekleme kaybı (dB)', 'insertion loss (dB)')); a.set_ylabel(T('yalıtım (dB)', 'isolation (dB)')); fmt(a); out(fig, 't6-37-anahtar'); p = 10**.5; print('35 dBm tepe V', np.sqrt(2*50*p), 'x2', 2*np.sqrt(2*50*p), 'yigin 2.5 V', 2*np.sqrt(2*50*p)/2.5)
    print('govde sigasi: bulk 1 fF/um2, SOI 400 nm', 3.9*8.854e-12/400e-9*1e15*1e-12, 'fF/um2')
