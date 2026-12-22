"""A2-10 şekilleri: çapa göre dipol bandı, katlanmış dipol oranı; dipol biçimleri ve balun çizimi."""
from ortak import *
from mom import Tel, dipol, C0
F0 = 3e8; l = C0/F0


def kok(g, a, b):
    s = g(a) > 0
    for _ in range(18): m = (a + b)/2; a, b = (m, b) if (g(m) > 0) == s else (a, m)
    return (a + b)/2


def gir(t, f=F0): return t.Zg(f, t.dugum((0, 0, 0)))


def kat(L, d, a1, a2, n=30): return Tel([([(0, 0, 0), (0, 0, L/2)], n//2, a1), ([(0, 0, 0), (0, 0, -L/2)], n//2, a1), ([(0, 0, L/2), (d, 0, L/2)], 1, a1), ([(0, 0, -L/2), (d, 0, -L/2)], 1, a1), ([(d, 0, -L/2), (d, 0, L/2)], n, a2)])


if __name__ == '__main__':
    fig, ax = plt.subplots(1, 2, figsize=(10, 3.9)); f = np.linspace(.8, 1.25, 91)
    for d, c in ((1e-4, BK), (1e-3, GR), (1e-2, COB), (2e-2, ACC)):
        n = min(40, int(.48/(1.5*d))//2*2); L = kok(lambda x: gir(dipol(x*l, d*l/2, n)).imag, .4, .5); t = dipol(L*l, d*l/2, n); R = gir(t).real; g = np.array([abs((gir(t, q*F0) - R)/(gir(t, q*F0) + R)) for q in f]); b = f[g < 1/3]; print(d, 'L', L, 'L+d', L + d, 'R', R, 'BW', b.max() - b.min()); ax[0].plot(f, (1 + g)/(1 - np.minimum(g, .98)), color=c, lw=2.1, label=(f'{d:g}λ'.replace('1e-04', '0.0001')).replace('.', ',' if LANG == 'tr' else '.'))
    ax[0].axhline(2, color=GR, ls='--', lw=1.1); ax[0].set_ylim(1, 5); ax[0].set_xlabel(T('frekans / rezonans', 'frequency / resonance')); ax[0].set_ylabel('VSWR'); ax[0].legend(frameon=False, fontsize=9.5, title=T('çap', 'diameter'), loc='upper center')
    d = .01; r = np.geomspace(.2, 5, 9); K = []
    for q in r: a1, a2 = 1e-3/q**.5, 1e-3*q**.5; L = kok(lambda x: gir(kat(x*l, d*l, a1*l, a2*l)).imag, .42, .49); K.append(gir(kat(L*l, d*l, a1*l, a2*l)).real/72.); print('a2/a1', round(q, 3), 'oran', K[-1], 'formül', (1 + np.log(d/a1)/np.log(d/a2))**2)
    s = np.geomspace(.2, 5, 60); ax[1].semilogx(s, [(1 + np.log(d*q**.5/1e-3)/np.log(d/1e-3/q**.5))**2 for q in s], color=GR, lw=1.5, ls='--', label=T('formül', 'formula')); ax[1].semilogx(r, K, 'o', color=COB, ms=6, label=T('sayısal', 'numerical')); ax[1].axhline(4, color=ACC, lw=1, ls=':'); ax[1].plot(1, 4, 'o', color=ACC, ms=8, zorder=0); ax[1].set_xticks([.2, .5, 1, 2, 5]); ax[1].set_xticklabels([T(q.replace('.', ','), q) for q in ('0.2', '0.5', '1', '2', '5')]); ax[1].minorticks_off(); ax[1].set_xlabel(T('beslenmeyen tel / beslenen tel (yarıçap)', 'passive wire / driven wire (radius)')); ax[1].set_ylabel(T('empedans çarpanı', 'impedance ratio')); ax[1].legend(frameon=False, fontsize=9.5); fmt(ax[0]); out(fig, 'a2-10-hesap')
    fig, a = canvas(10.4, 4.3, 130, 53.75); y = 27
    def besle(x): dot(a, x, y - 1, ACC); dot(a, x, y + 1, ACC)
    for x, n in ((12, T('kalın', 'thick')), (36, T('üstten yüklü', 'top loaded')), (61, T('üçgen', 'triangular')), (87, T('katlanmış', 'folded')), (114, T('kılıf balun', 'sleeve balun'))): txt(a, x, 50, n, fs=11.5)
    a.plot([12, 12], [y + 1.5, y + 18], color=COB, lw=9, solid_capstyle='butt'); a.plot([12, 12], [y - 18, y - 1.5], color=COB, lw=9, solid_capstyle='butt'); besle(12)
    for s in (1, -1): a.plot([36, 36], [y + s*1, y + s*14], color=COB, lw=3); a.plot([29, 43], [y + s*14]*2, color=COB, lw=3); a.fill([61, 54, 68], [y + s*1, y + s*16, y + s*16], color=COB)
    besle(36); besle(61); a.plot([84, 84, 90, 90, 84, 84], [y + 1, y + 18, y + 18, y - 18, y - 18, y - 1], color=COB, lw=3); besle(84); txt(a, 87, 5, r'$Z\approx N^2 Z_{dipol}$' if LANG == 'tr' else r'$Z\approx N^2 Z_{dipole}$', fs=10.5)
    a.plot([112.9, 112.9], [8, 38], color=BK, lw=2); a.plot([115.1, 115.1], [8, 38], color=BK, lw=2); a.plot([114, 114], [8, 40], color=ACC, lw=1.6); a.plot([112.9, 102], [38, 38], color=COB, lw=3); a.plot([114, 114, 126], [38, 40, 40], color=COB, lw=3); a.plot([109, 109, 112.9], [36, 16, 16], color=GR, lw=2.4); a.plot([119, 119, 115.1], [36, 16, 16], color=GR, lw=2.4); arr(a, (123, 26), (123, 36), c=GR); arr(a, (123, 26), (123, 16), c=GR); txt(a, 126, 26, 'λ/4', fs=10.5); txt(a, 114, 5, T('koaksiyel', 'coax'), fs=10); out(fig, 'a2-10-bicimler', False)
