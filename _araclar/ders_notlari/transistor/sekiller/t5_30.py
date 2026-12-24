"""T5-30 şekilleri: katmanlar ve sanal kapı; darbeli akım-gerilim eğrileri."""
from t5_29 import *


def bosal(E, sig=1e-15, Tk=300.):
    """Tuzaktan salınma süresi (s), GaN: E eV."""
    v = 2.6e7*np.sqrt(Tk/300); N = 2.3e18*(Tk/300)**1.5; return np.exp(E/(8.617e-5*Tk))/(sig*v*N)


if __name__ == '__main__':
    fig, a = canvas(9.2, 4.6, 120, 60); K = ((4, 11, GR, T('SiC taban', 'SiC substrate')), (11, 14, MOR, T('AlN çekirdek', 'AlN nucleation')), (14, 25, COB, T('GaN tampon (Fe)', 'GaN buffer (Fe)')), (25, 35, COB, T('GaN kanal', 'GaN channel')), (35, 40, MOR, 'AlGaN'))
    for i, (u, v, c, t) in enumerate(K): kat(a, 4, 88, u, v, c, (.45, .6, .4, .18, .4)[i]); txt(a, 105, (u + v)/2, t, BK, 10.5)
    a.plot([4, 88], [34, 34], color=ACC, lw=1.8, ls='--'); a.plot([43, 60], [34, 34], color='#ffffff', lw=4); kat(a, 4, 18, 34, 46, BK, .75); kat(a, 74, 88, 34, 46, BK, .75); kat(a, 34, 42, 40, 50, ACC, .85); kat(a, 18, 34, 40, 43, GR, .3); kat(a, 42, 74, 40, 43, GR, .3); txt(a, 105, 42.5, T('SiN örtü', 'SiN passivation'), BK, 10.5)
    for x, t in ((11, 'S'), (81, 'D')): txt(a, x, 40, t, '#ffffff', 12)
    txt(a, 38, 45, 'G', '#ffffff', 12); [txt(a, x, 41.4, '−', ACC, 14) for x in (44, 48, 52, 56, 60)]; txt(a, 54, 53, T('yakalanan elektronlar: sanal kapı', 'captured electrons: virtual gate'), ACC, 10.5); a.annotate('', (52, 44), (52, 51), arrowprops=dict(arrowstyle='-|>', color=ACC)); a.set_ylim(2, 56); out(fig, 't5-30-katman')
    fig, a = plt.subplots(figsize=(7.8, 4.1)); v = np.linspace(0, 30, 200)
    for l, c, I, R, s in ((T('soğuk (0, 0)', 'cold (0, 0)'), COB, 1., 2.6, '-'), (T('kapı gecikmesi (−6, 0)', 'gate lag (−6, 0)'), MOR, .9, 3., '--'), (T('savak gecikmesi (−6, 28)', 'drain lag (−6, 28)'), ACC, .7, 5.6, '-')):
        for k, g in enumerate((1, .7, .4, .15)): a.plot(v, I*g*np.tanh(v/(R*I*g*1.3 + .6)), color=c, lw=2, ls=s, label=l if k == 0 else None)
    a.plot([4, 52], [1., 0], color=GR, lw=1.3, ls=':'); a.set_xlim(0, 30); a.set_ylim(0, 1.35); a.legend(frameon=False, ncol=3, fontsize=9.5, loc='upper left', columnspacing=1.2, handlelength=1.5); a.set_xlabel('$V_{DS}$ (V)'); a.set_ylabel('$I_D$ (A/mm)'); fmt(a); out(fig, 't5-30-darbe')
    for V in (28, 50): p0 = guc(V, 1, 4)[0]; p1 = guc(V, .7, 7)[0]; print(V, p0, p1, 10*np.log10(p1/p0))
    print('bosalma', [(E, T0, bosal(E, Tk=T0)) for E in (.2, .4, .6) for T0 in (300, 400)]); print('Ron', 1 + .3*3, 'yuzey elektronu/10x10nm', 1e13*1e-12)
