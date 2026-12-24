"""T9-57 şekilleri: ölçme basamakları; Y matrisinden küçük işaret modeli ve doğrusallaştırma hatası."""
from t8_56 import *

if __name__ == '__main__':
    fig, a = canvas(9.6, 4, 100, 42); a.plot([6, 94], [8, 8], color=BK, lw=2.6)
    for x, t, c in ((28, 'Y₁₁', COB), (40, 'Y₁₂V₂', MOR), (60, 'Y₂₁V₁', ACC), (72, 'Y₂₂', COB)):
        a.plot([x, x], [8, 14], color=BK, lw=1.8); a.plot([x, x], [24, 32], color=BK, lw=1.8)
        if 'V' in t: a.add_patch(plt.Circle((x, 19), 5, fc='#ffffff', ec=c, lw=2)); a.annotate('', (x, 15.6), (x, 22.4), arrowprops=dict(arrowstyle='-|>', color=c, lw=1.8))
        else: a.add_patch(plt.Rectangle((x - 3, 14), 6, 10, fc='#ffffff', ec=c, lw=2))
        txt(a, x, 37, t, c, 12)
    a.plot([12, 40], [32, 32], color=BK, lw=1.8); a.plot([60, 88], [32, 32], color=BK, lw=1.8)
    for x, t in ((12, 'V₁'), (88, 'V₂')): a.plot([x], [32], 'o', color=BK); a.plot([x], [8], 'o', color=BK); txt(a, x, 20, t, BK, 14)
    txt(a, 50, 3, T('ortak uç (kaynak)', 'common terminal (source)'), BK, 11); out(fig, 't9-57-model')
    Vo = .5; fig, a = plt.subplots(figsize=(7.8, 3.7)); i = lambda q: np.log1p(np.exp((q)/.05))**2; h = 1e-4; g = (i(Vo + h) - i(Vo - h))/2/h
    A = np.linspace(.005, .4, 100); t = np.linspace(0, 2*np.pi, 2001)[:-1]; G1 = np.array([2*np.mean(i(Vo + q*np.sin(t))*np.sin(t))/q for q in A]); H2 = np.array([2*abs(np.mean(i(Vo + q*np.sin(t))*np.cos(2*t))) for q in A]); D = 100*H2/(G1*A); a.plot(A*1e3, D, color=ACC, lw=2.4); a.set_ylim(0); a.set_xlabel(T('kapıdaki tepe gerilim (mV)', 'peak gate voltage (mV)')); a.set_ylabel(T('ikinci harmonik (%)', 'second harmonic (%)')); fmt(a); out(fig, 't9-57-dogrusal')
    P = lambda dbm: np.sqrt(2*50*10**(dbm/10)*1e-3)*2
    for d in (-30, -20, -10, 0): print(d, 'dBm acik devre tepe mV', P(d)*1e3, 'H2 %', np.interp(P(d), A, D))
    om = 2*np.pi*10e9; print('gm50 Cgs.1 Cgd.02 gds2.5m Cds.03 @10G Y11 mS', om*.12e-12*1e3, 'Y12', -om*.02e-12*1e3, 'Y22', 2.5, om*.05e-12*1e3)
