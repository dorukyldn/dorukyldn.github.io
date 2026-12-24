"""T6-38 şekilleri: MOSFET'te beyaz ve kırpışma gürültüsü; kanal ve kapı direncinin payı."""
from t6_37 import *


def kose(gm_W, L, g=1.1, K=1e-25, C=1.7e-2):
    """Kırpışma köşesi (Hz): gm_W S/m, L m; K V²F, C F/m²."""
    return K*gm_W/(C*L*4*1.38e-23*300*g)


if __name__ == '__main__':
    f = np.logspace(3, 11, 200); fig, a = plt.subplots(figsize=(7.8, 4))
    for L, gm, c in ((1000, .15e3, COB), (180, .5e3, MOR), (60, 1.2e3, ACC)):
        fc = kose(gm, L*1e-9); w = 4*1.38e-23*300*1.1/(gm*40e-6); a.loglog(f, np.sqrt(w*(1 + fc/f))*1e9, color=c, lw=2.3, label=f'{L} nm'); print(L, 'kose MHz', fc/1e6, 'beyaz nV', np.sqrt(w)*1e9)
    a.legend(frameon=False, title=T('kapı boyu', 'gate length')); a.set_xlabel(T('frekans (Hz)', 'frequency (Hz)')); a.set_ylabel(T('girişteki gürültü (nV/√Hz)', 'input noise (nV/√Hz)')); fmt(a); a.set_yticks([1, 10, 100]); a.set_yticklabels(['1', '10', '100']); out(fig, 't6-38-spektrum')
    fig, a = plt.subplots(figsize=(7.4, 3.7)); w = np.linspace(.4, 8, 100); r = 1.1/(1.2e-3*40); a.fill_between(w, 0, r, color=COB, alpha=.5, lw=0, label=T('kanal', 'channel')); a.fill_between(w, r, r + rkapi(40, w), color=ACC, alpha=.6, lw=0, label=T('kapı direnci', 'gate resistance')); a.legend(frameon=False, loc='upper left'); a.set_ylim(0, 120); a.set_xlabel(T('parmak eni (µm)', 'finger width (µm)')); a.set_ylabel(T('eşdeğer gürültü direnci (Ω)', 'equivalent noise resistance (Ω)')); fmt(a); out(fig, 't6-38-pay'); print('kanal', r, [(q, round(rkapi(40, q), 1), round(10*np.log10(1 + (r + rkapi(40, q))/50), 2)) for q in (1, 2, 4, 8)])
    k, h = 1.38e-23, 6.626e-34; print('toplam W', np.pi**2*(k*300)**2/6/h, 'yari frekans THz', 2.51*k*300/h/1e12, '1 THz', 1e12*h/k/300/(np.exp(1e12*h/k/300) - 1)); print('20 Hz-20 kHz 50 ohm uV', np.sqrt(4*k*300*50*2e4)*1e6)
