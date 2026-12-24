"""T7-45 şekilleri: katkılı eğimin iç alanı ve band daralması; akımın emetör kenarına yığılması."""
from t7_44 import *


def surucu(dE):
    """Bazda dE (eV) eğim: geçiş süresinin alansız süreye oranı."""
    n = dE/VT; return 2/n*(1 - (1 - np.exp(-n))/n)


def yigil(W, J=1e-3, b=100, Rs=4160, n=400):
    """İki yandan beslenen W µm emetörde bağıl akım yoğunluğu; J A/µm² ortalama."""
    y = np.linspace(0, W/2, n); h = y[1] - y[0]

    def coz(Jm):
        V, s, r = 0., 0., []
        for _ in y:
            j = Jm*np.exp(V/VT); r.append(j); s += Rs*j/b*h; V += s*h
            if V > .3: r += [np.nan]*(n - len(r)); break
        return np.array(r)
    lo, hi = -9., np.log10(J)
    for _ in range(50):
        m = (lo + hi)/2; r = coz(10**m); lo, hi = (lo, m) if np.isnan(r[-1]) or r.mean() > J else (m, hi)
    r = coz(10**lo); return y, r/J


if __name__ == '__main__':
    W = np.linspace(0, 1, 100); Na = 5e18*10**(-W); k = VT*np.log(Na[0]/Na)*1e3; dg = 18*np.log(Na[0]/Na); fig, a = plt.subplots(figsize=(7.8, 3.7)); a.plot(W*100, k, color=COB, lw=2.3, label=T('katkı eğimi', 'doping slope')); a.plot(W*100, -dg, color=MOR, lw=2.3, label=T('band daralması', 'band-gap narrowing')); a.plot(W*100, k - dg, color=ACC, lw=2.6, label=T('net', 'net')); a.plot(W*100, 100*W, color=GR, lw=2, ls='--', label=T('SiGe eğimi (örnek)', 'SiGe grading (example)')); a.legend(frameon=False, loc='upper left', fontsize=9); a.set_xlabel(T('bazda yer (nm)', 'position in the base (nm)')); a.set_ylabel(T('elektrona yardım (meV)', 'help to the electron (meV)')); fmt(a); out(fig, 't7-45-egim'); print('meV', k[-1], dg[-1], k[-1] - dg[-1], 'kV/cm', (k[-1] - dg[-1])/100*10, [(q, round(surucu(q), 2)) for q in (.0181, .0595, .1, .15)])
    fig, a = plt.subplots(figsize=(7.8, 3.7))
    for w, c in ((.25, COB), (2, MOR), (5, ACC)): y, r = yigil(w); a.plot(np.r_[-y[::-1], y]/w*2, np.r_[r[::-1], r], color=c, lw=2.4, label=f'{dec(w)} µm'); print(w, 'kenar', r[-1], 'orta', r[0])
    a.legend(frameon=False, title=T('emetör eni', 'emitter width'), loc='upper center'); a.set_ylim(0, 7); a.set_xlabel(T('emetör boyunca yer (kenar ±1)', 'position across the emitter (edge ±1)')); a.set_ylabel(T('akım yoğunluğu (bağıl)', 'current density (relative)')); fmt(a); out(fig, 't7-45-yigilma')
    Rs = 1/(Q*150*1e18*1e-5); print('Rs', Rs, 'Rbi', [(w, Rs*w/12/10) for w in (.25, 2)], 'derin fark: 5000+-5%', 250, '100nm+-5%', (10**2 + 5**2)**.5)
