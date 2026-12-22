"""A4-26 şekilleri: iki parazitik grupla çift halka; dört kenar, doğrudan bağlı ve dairesel düzenler."""
from ortak import *
from bagli import *
from a4_25 import smith
if __name__ == '__main__':
    Q = 17.; f = np.linspace(.8, 1.2, 1601); F = 3*f; fig, ax = plt.subplots(1, 2, figsize=(10.4, 4), gridspec_kw={'width_ratios': [1, 1.35]}); smith(ax[0]); R = []
    for n, c, l in ((0, GR, T('tek yama', 'single patch')), (1, BK, T('+ bir grup', '+ one group')), (2, COB, T('+ iki grup', '+ two groups'))):
        b, p = eniyi(Q, n, N=9000); R.append(b); z = zgir(f, p[0], 1, Q, [(1 + p[1 + i]/Q, Q, p[1 + n + i]) for i in range(n)], 1.); g = (z - 1)/(z + 1); print(n, 'band', b*100, 'oran', b/R[0], p)
        if n: ax[0].plot(g.real, g.imag, color=c, lw=2.2 if n == 2 else 1.5)
        ax[1].plot(F, vswr(z), color=c, lw=2.2, label=l)
    ax[1].axhline(2, color=BK, lw=1.1, ls='--'); ax[1].set_ylim(1, 5); ax[1].set_xlim(2.5, 3.5); ax[1].set_xlabel('f (GHz)'); ax[1].set_ylabel('VSWR'); ax[1].legend(frameon=False, fontsize=10, loc='lower center', bbox_to_anchor=(.5, 1), ncol=3); fmt(ax[1]); out(fig, 'a4-26-halka')
    fig, a = canvas(10.6, 3.5, 136, 45); r = lambda x, y, w, h, c: a.add_patch(plt.Rectangle((x - w/2, y - h/2), w, h, fc=c, ec='none', alpha=.9)); P = '#9db4ff'
    x0, y0 = 17, 24; r(x0, y0, 9, 11, COB); [r(x0 + s*10, y0, 8, 11, P) for s in (-1, 1)]; [r(x0, y0 + s*11.3, 8.4, 10, P) for s in (-1, 1)]; dot(a, x0 + 3.6, y0, ACC); txt(a, x0, 2.5, T('dört kenar', 'four edges'), fs=12)
    x0 = 52; r(x0, 33, 8, 9, COB); [r(x0 + s*11, 33, 7.6, 9, P) for s in (-1, 1)]; [r(x0 + s*5.6, 33, 3.6, 1.6, BK) for s in (-1, 1)]; dot(a, x0 + 3, 33, ACC); a.text(x0, 25.7, T('şerit eni ayarlar', 'strip width sets it'), ha='center', fontsize=9.5, color=GR)
    r(x0, 14.5, 9, 6, COB); [r(x0 + s*11, 14.5, 9, 6, P) for s in ()]; [r(x0, 14.5 + s*7.6, 8.6, 6, P) for s in (-1,)]; r(x0 + 3, 10.7, 1.4, 2, BK); dot(a, x0 + 3.2, 14.5, ACC); a.text(x0 + 6.5, 11, T('şeridin yeri\nde ayarlar', 'strip position\nalso sets it'), ha='left', va='center', fontsize=9.5, color=GR); txt(a, x0, .6, T('doğrudan bağlı', 'direct coupled'), fs=12)
    C = lambda x, y, q, c: a.add_patch(plt.Circle((x, y), q, fc=c, ec='none', alpha=.9))
    x0 = 90; C(x0, 24, 5.4, COB); [C(x0 + s*10.6, 24, 4.9, P) for s in (-1, 1)]; dot(a, x0 + 3, 24, ACC); txt(a, x0, 2.5, T('daire, E düzlemi', 'circles, E-plane'), fs=12)
    x0 = 120; C(x0, 24, 5.4, COB); [C(x0 + s*7.5, 24 + t*7.5, 4.9, P) for s in (-1, 1) for t in (-1, 1)]; dot(a, x0 + 3, 24, ACC); txt(a, x0, 2.5, T('daire, 45°', 'circles, 45°'), fs=12); out(fig, 'a4-26-duzen', False)
    for s in (.05, .1, .2): y = np.sqrt(s*3.); print('daire aralık', s, 'aralığın 2 katına çıktığı genişlik', 2*y, 'çapa oranı', 2*y/6)
    print('1984 Fano sınırı oran', np.pi/np.log(3)/.75, '569/18%', .569/.18)
