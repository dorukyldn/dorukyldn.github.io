"""R1-06 şekilleri: süperiletkenin kalıntı kaybı, sürekli/kuantumlu enerji, çalışma penceresi, kinetik endüktans."""
from r1_05 import *
hP, kB, qe = 6.62607e-34, 1.380649e-23, 1.602177e-19


def K0(x):
    t = np.linspace(0, 12, 4001); return np.trapezoid(np.exp(-np.multiply.outer(x, np.cosh(t))), t, axis=-1)


def q_qp(Tk, f, Tc, a):
    """Isıl kırık çiftlerin sınırladığı Q (Mattis-Bardeen, kT ve hf << aralık); a: kinetik endüktans payı."""
    D = 1.764*kB*Tc; hw = hP*f; x = hw/(2*kB*Tk)
    s1 = 4*D/hw*np.exp(-D/(kB*Tk))*np.sinh(x)*K0(x); s2 = np.pi*D/hw*(1 - 2*np.exp(-D/(kB*Tk) - x)*np.i0(x))
    return s2/s1/a


if __name__ == '__main__':
    # 1) süperiletkende iletken kaybının sıcaklıkla kaybolması
    fig, a = plt.subplots(figsize=(8.6, 4)); al = .02
    for Tc, c, n, t in ((1.2, COB, T('alüminyum, $T_c$ = 1,2 K', 'aluminium, $T_c$ = 1.2 K'), np.linspace(.055, .5, 300)), (9.2, ACC, T('niyobyum, $T_c$ = 9,2 K', 'niobium, $T_c$ = 9.2 K'), np.linspace(.5, 4.2, 300))):
        q = q_qp(t, F0, Tc, al); a.loglog(t, q, color=c, lw=2.3, label=n); print(n, 'Q=1e6 T:', np.interp(-6, -np.log10(q), t), 'Q=1e8 T:', np.interp(-8, -np.log10(q), t))
    a.axhline(1e6, color=GR, lw=1, ls='--'); a.text(.021, 1.5e6, T('hedef $Q_i$ = 10⁶', 'target $Q_i$ = 10⁶'), color=GR, fontsize=10)
    a.axhspan(1e-2, 200, color=GR, alpha=.12, lw=0); a.text(.021, 3, T('ince film, normal metal', 'thin film, normal metal'), color=GR, fontsize=10)
    a.axvspan(.02, .04, color=COB, alpha=.09, lw=0); a.text(.0283, 2e10, T('seyreltmeli\nsoğutucu', 'dilution\nrefrigerator'), ha='center', fontsize=9.5)
    a.set_ylim(1e-2, 1e12); a.set_xlim(.02, 10); a.set_xticks([.02, .05, .1, .2, .5, 1, 2, 5, 10]); a.xaxis.set_major_formatter(FMT); a.xaxis.set_minor_formatter(lambda *_: ''); a.set_xlabel(T('sıcaklık (K)', 'temperature (K)')); a.set_ylabel(T('iletken kaybının sınırladığı Q', 'Q limited by conductor loss')); a.legend(frameon=False, loc='upper right', fontsize=10); fmt(a); out(fig, 'r1-06-kayip')

    # 2) sürekli ve kuantumlu enerji
    fig, ax = plt.subplots(1, 2, figsize=(9.2, 4), sharey=True); x = np.linspace(-3.4, 3.4, 300)
    for a, t in zip(ax, (T('sürekli enerji', 'continuous energy'), T('kuantumlu enerji', 'quantised energy'))):
        a.plot(x, x*x/2, color=COB, lw=2.4); a.set_title(t, fontsize=11.5); a.set_ylim(0, 5.4); a.set_xlim(-3.6, 3.6); a.set_xticks([0]); a.set_xlabel(T('bobin akımı', 'inductor current'))
    E = 3.6; xm = np.sqrt(2*E); ax[0].plot([-xm, xm], [E, E], color=BK, lw=1.4, ls='--'); x0 = 1.5; e = x0*x0/2
    ax[0].plot([x0]*2, [0, e], color=COB, lw=5, solid_capstyle='butt'); ax[0].plot([x0]*2, [e, E], color=ACC, lw=5, solid_capstyle='butt'); ax[0].text(x0 + .2, .32, T('bobinde', 'in L'), fontsize=10); ax[0].text(x0 - .18, 2.4, T('kondansatörde', 'in C'), fontsize=10, ha='right'); ax[0].text(0, E + .15, T('toplam', 'total'), ha='center', fontsize=10)
    for n in range(5):
        E = n + .5; xm = np.sqrt(2*E); ax[1].plot([-xm, xm], [E, E], color=ACC, lw=2); ax[1].text(xm + .12, E, str(n), va='center', fontsize=10.5) if n < 4 else None
    ax[1].annotate('', (0, 2.5), (0, 1.5), arrowprops=dict(arrowstyle='<->', color=BK, lw=1.3, shrinkA=0, shrinkB=0)); ax[1].text(.15, 2, r'$hf_0$', va='center', fontsize=12)
    ax[0].set_ylabel(T('enerji ($hf_0$ birimiyle)', 'energy (in units of $hf_0$)')); fmt(*ax); out(fig, 'r1-06-enerji')

    # 3) çalışma penceresi
    fig, a = plt.subplots(figsize=(8.6, 4.1)); t = np.logspace(-2.2, 1, 300); fm = 5*kB*t/hP/1e9
    a.loglog(t, fm, color=BK, lw=2); a.fill_between(t, fm, 1e4, color=COB, alpha=.09, lw=0); a.text(.0075, 230, T('kuantum bölge', 'quantum region'), fontsize=11, color=COB); a.text(1.2, 6, T('ısıl foton var', 'thermal photons'), fontsize=11, color=GR)
    a.text(.115, 5.5, r'$hf = 5kT$', fontsize=12)
    for Tc, c, n in ((1.2, COB, T('alüminyum', 'aluminium')), (9.2, ACC, T('niyobyum', 'niobium'))):
        g = 2*1.764*kB*Tc/hP/1e9; print(n, '2D/h GHz', g); a.plot([t[0], Tc], [g, g], color=c, lw=1.8, ls='--'); a.text(.0068, g*1.12, T(f'{n}: çift kırılma {g:.0f} GHz', f'{n}: pair breaking {g:.0f} GHz'), color=c, fontsize=10)
    a.add_patch(plt.Rectangle((.02, 4), .02, 4, fc=ACC, alpha=.45, ec='none')); a.text(.0195, 4.6, T('tipik', 'typical'), ha='right', fontsize=10, color=ACC)
    a.set_xlim(t[0], 10); a.set_ylim(.7, 3000); a.set_xticks([.01, .1, 1, 10]); a.xaxis.set_major_formatter(FMT); a.xaxis.set_minor_formatter(lambda *_: ''); a.set_yticks([1, 10, 100, 1000]); a.yaxis.set_major_formatter(FMT)
    a.set_xlabel(T('sıcaklık (K)', 'temperature (K)')); a.set_ylabel(T('frekans (GHz)', 'frequency (GHz)')); fmt(a); out(fig, 'r1-06-pencere')

    # 4) kinetik endüktans: frekansın sıcaklıkla kayması
    fig, a = plt.subplots(figsize=(8.4, 3.8)); t = np.linspace(0, .97, 400)
    def kay(t, al): return 1/np.sqrt(1 - al + al/(1 - t**4)) - 1
    for al, c in ((.02, GR), (.2, COB), (.6, ACC)): a.plot(t, kay(t, al)*100, color=c, lw=2.2, label=T(f'kinetik pay %{al*100:.0f}', f'kinetic fraction {al*100:.0f}%')); print(al, kay(.5, al)*6000, 'MHz @T/Tc=.5', kay(.9, al)*100)
    a.set_ylim(-40, 2); a.margins(x=0); a.set_xlabel(r'$T/T_c$'); a.set_ylabel(T('frekans kayması (%)', 'frequency shift (%)')); a.legend(frameon=False, loc='lower left'); fmt(a); out(fig, 'r1-06-kinetik')
    print('f/T GHz/K', 5*kB/hP/1e9, 'n(5)', 1/np.expm1(5), 'Q niyob', np.pi*50/1600, 50/800, 'Rmax uOhm', np.pi*50/1e6*1e6, 'Cu', np.pi*50/(1.7e-10*1e-2/1e-12))
    for x in (.02, .04, 1): print(x, 5*kB*x/hP/1e9)
