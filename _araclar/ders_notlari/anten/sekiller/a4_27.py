"""A4-27 şekilleri: üst üste ve açıklık bağlaşımlı yapıların kesiti; 900 MHz örneğinin iki rezonatörlü modeli."""
from ortak import *
from bagli import *
import yama as Y


def tas9(h, L, t=.002): e = L + 2*t; return Y.C0/2/(e + 1.8*h), Y.Q(1., e, e, h, Y.C0/2/(e + 1.8*h))


if __name__ == '__main__':
    fig, a = canvas(10.6, 3.2, 136, 40); S = '#c9cfda'; r = lambda x, y, w, h, c: a.add_patch(plt.Rectangle((x, y), w, h, fc=c, ec='none')); q = lambda y, t, c=BK, x=66: a.text(x, y, t, color=c, fontsize=10, va='center', ha='left')
    r(4, 6, 40, 1, BK); r(4, 7, 40, 5, S); r(12, 12, 24, 1.1, COB); r(4, 24, 40, 5, S); r(13.5, 22.9, 21, 1.1, COB); a.plot([33, 33], [1, 12], color=ACC, lw=2.6); txt(a, 24, 36, T('elektromanyetik bağlı', 'electromagnetically coupled'), fs=12)
    for y, t, c in ((26.5, T('taban (radom olur)', 'substrate (radome)'), GR), (22.3, T('üst yama', 'top patch'), COB), (17.6, T('hava, Δ', 'air, Δ'), GR), (12.6, T('alt yama', 'bottom patch'), COB), (8.8, T('taban', 'substrate'), GR), (5, T('toprak', 'ground'), BK)): q(y, t, c, 46)
    x = 76; r(x, 7, 40, 4, S); r(x, 11, 17, 1, BK); r(x + 23, 11, 17, 1, BK); r(x, 5.9, 29, 1.1, ACC); r(x, 24, 40, 5, S); r(x + 8, 22.9, 24, 1.1, COB); a.annotate('', xy=(x + 20, 21.5), xytext=(x + 20, 8), arrowprops=dict(arrowstyle='-|>', color=BK, lw=1.4)); a.plot([x + 20, x + 20], [1.5, 5], color=GR, lw=1); a.plot([x + 29, x + 29], [1.5, 5], color=GR, lw=1); txt(a, x + 24.7, 2.6, 'λ/4', GR, 10); txt(a, x + 20, 36, T('açıklık bağlaşımlı', 'aperture coupled'), fs=12)
    for y, t, c in ((26.5, T('taban', 'substrate'), GR), (22.3, T('yama', 'patch'), COB), (17, T('hava', 'air'), GR), (11.6, T('toprak + yarık', 'ground + slot'), BK), (8.7, T('taban', 'substrate'), GR), (5, T('besleme hattı', 'feed line'), ACC)): q(y, t, c, x + 42)
    out(fig, 'a4-27-kesit', False)
    f1, q1 = tas9(.011, .152); f2, q2 = tas9(.013, .128); f2b, q2b = tas9(.026, .128); print('alt', f1/1e6, q1, 'üst (1,3 cm)', f2/1e6, q2, 'üst toplam', f2b/1e6, q2b, 'ölçülen bant %', 128/936*100)
    f = np.linspace(.78, 1.08, 1200)*1e9; fig, a = plt.subplots(figsize=(7.6, 3.7)); a.axvspan(890, 960, color=COB, alpha=.12, lw=0); a.plot([872, 1000], [1.06]*2, color=BK, lw=6, solid_capstyle='butt', label=T('ölçülen bant (iki yama)', 'measured band (two patches)')); k = 2*np.pi*.925e9/Y.C0
    for h, w, c, l, n in ((.011, 1, GR, '-', T('tek yama, h = 11 mm', 'single patch, h = 11 mm')), (.026, 0, COB, '--', T('h = 26 mm, pim yok sayılırsa', 'h = 26 mm, pin ignored')), (.026, 1, ACC, '-', T('h = 26 mm, pim dahil', 'h = 26 mm, pin included'))):
        L = Y.C0/2/.925e9 - 1.8*h; q0, _, Re = Y.Q(1., L, L, h, .925e9)[:3]; X = 60*k*h*(np.log(2/k/.0015) - .5772); e = (0,)
        for R in np.linspace(1, Re/50, 51):
            for f1 in np.linspace(.8, 1.02, 90)*1e9: s = vswr(zgir(f, R, f1, q0, (), 1.) + w*1j*X/50*f/.925e9); b = band(f, s); e = max(e, (b[1] - b[0], b, R, f1), key=lambda u: u[0])
        s = vswr(zgir(f*(e[1][0] + e[1][1])/2/.925e9, e[2], e[3], q0, (), 1.) + w*1j*X/50*f/.925e9); print(n, 'Q', q0, 'X', X, 'R', e[2]*50, 'f1/f', e[3]*2/sum(e[1]), 'band %', 200*e[0]/sum(e[1]), 'MHz', 1850*e[0]/sum(e[1])); a.plot(f/1e6, s, color=c, lw=2.2, ls=l, label=n)
    a.axhline(2, color=BK, lw=1, ls=':'); a.set_ylim(1, 5); a.set_xlim(800, 1060); a.set_xlabel('f (MHz)'); a.set_ylabel('VSWR'); a.legend(frameon=False, fontsize=10, loc='lower center', bbox_to_anchor=(.5, 1), ncol=2, columnspacing=1.2, handlelength=1.6); a.text(925, 4.5, T('istenen\nbant', 'required\nband'), ha='center', fontsize=10, color=COB); fmt(a); out(fig, 'a4-27-band')
    for d in (.1, .3, .4):  # taban 1,59 + hava d + taban 1,59 (üst yama tabanın altında): seri kapasite
        h = .159 + d; e = h/(.159/2.22 + d); q_ = Y.Q(e, .025, .025, h/100, 3.95e9); print('Δ', d, 'eş εr', e, 'Q', q_[0], 'tek band %', q_[3]*100)
