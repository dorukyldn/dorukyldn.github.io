"""P7-53 şekilleri: kapıdan anahtarlanan yük pompası; üç yapının akım darbeleri ve en düşük Vctrl. Modeller p7_51/p7_52 ile aynı; akım kaynağının kapı sığacı 2 fF/um (uzun kanal)."""
from ortak import *
from p4_24 import gnd
from p6_36 import nmos, pmos
from p7_51 import mos, kol, dusum, VDD, VT, I0, OV
from p7_52 import kold, dusumD


def kolg(W, vc=.9, Ws=6., ton=200e-12, son=900e-12, dt=2e-14):
    """DN kolu, kapı anahtarlı: kapı ideal Vbn'ye W um NMOS'la bağlanır, W um NMOS'la toprağa çekilir."""
    bs, bw = 2*I0/OV**2, 1.67e-3*W; vb = VT + OV; Cg = 2.6e-15*Ws; Cgd = .3e-15*Ws; g = 0.; n = int(son/dt); I = np.zeros(n)
    for k in range(n):
        d = dt*(mos(VDD, vb, g, bw) if k*dt < ton else -mos(VDD, g, 0., bw))/(Cg + Cgd); g += d; I[k] = mos(g, vc, 0., bs) - Cgd*d/dt
    return np.arange(n)*dt, I, I.sum()*dt - mos(vb, vc, 0., bs)*ton


def sure(t, i, son):
    """Son değerin %10'undan %90'ına çıkış (ps)."""
    return (t[np.nonzero(i > .9*son)[0][0]])*1e12


if __name__ == '__main__':
    fig, a = canvas(9, 4.7, 104, 55); L = lambda *p, c=BK: arr(a, *p, ok=False, c=c)
    def anah(x, y, n, c=ACC): dot(a, x, y); dot(a, x + 6, y); a.plot([x, x + 5.2], [y, y + 2.6], color=c, lw=1.8); txt(a, x + 3, y + 5, n, c, fs=10)
    L((14, 52), (88, 52)); txt(a, 94, 52, '$V_{DD}$'); L((74, 52), (74, 42)); pmos(a, 74, 38); L((74, 34), (74, 22)); nmos(a, 74, 18); L((74, 14), (74, 5)); gnd(a, 74, 5); dot(a, 74, 28); arr(a, (74, 28), (87, 28)); txt(a, 93, 28, '$V_{ctrl}$')
    L((20, 52), (20, 42)); pmos(a, 20, 38, s=-1); L((20, 34), (20, 31)); dot(a, 20, 32); L((20, 32), (28, 32), (28, 38)); dot(a, 28, 38); L((25, 38), (42, 38)); anah(42, 38, 'UP'); L((48, 38), (69, 38)); dot(a, 58, 38); txt(a, 64.5, 41, '$V_x$', GR); txt(a, 34, 40.8, '$V_{bp}$'); L((58, 52), (58, 49)); dot(a, 58, 49); dot(a, 58, 43); a.plot([58, 55.6], [43, 48.2], color=ACC, lw=1.8); L((58, 43), (58, 38)); txt(a, 53, 46, r'$\overline{UP}$', ACC, fs=10)
    a.add_patch(plt.Circle((20, 27.8), 2.6, fc='none', ec=BK, lw=1.5)); arr(a, (20, 29.5), (20, 26.1)); L((20, 32), (20, 30.4)); L((20, 25.2), (20, 22)); txt(a, 13.5, 27.8, '$I_{CP}$'); a.plot([20, 20, 22], [22, 19.8, 19.8], color=BK, lw=1.6); arr(a, (22, 16.2), (20, 16.2), lw=1.3); a.plot([20, 20], [16.2, 14], color=BK, lw=1.6); a.plot([22, 22], [15.4, 20.6], color=BK, lw=2); a.plot([22.9]*2, [15.8, 20.2], color=BK, lw=2); L((20, 14), (20, 5)); gnd(a, 20, 5); L((22.9, 18), (42, 18)); dot(a, 28, 18); dot(a, 20, 23.4); L((20, 23.4), (28, 23.4), (28, 18)); anah(42, 18, 'DN'); L((48, 18), (69, 18)); dot(a, 58, 18); txt(a, 34, 20.6, '$V_{bn}$'); txt(a, 64.5, 21, '$V_y$', GR); L((58, 18), (58, 13)); dot(a, 58, 13); dot(a, 58, 7); a.plot([58, 55.6], [7, 12.2], color=ACC, lw=1.8); L((58, 7), (58, 5)); gnd(a, 58, 5); txt(a, 53, 10, r'$\overline{DN}$', ACC, fs=10); out(fig, 'p7-53-devre', False)
    fig, ax = plt.subplots(1, 2, figsize=(9.2, 3.8)); D = ((kol, COB, T('kaynaktan', 'source switched')), (kold, ACC, T('savaktan', 'drain switched')), (kolg, GR, T('kapıdan', 'gate switched')))
    for f, c, n in D: t, i, q, *_ = f(2.); ax[0].plot(t*1e12, i*1e6, color=c, lw=2, label=n); print(n, 'fazla fC', q*1e15, '%90 ps', sure(t, i, 100e-6), 'min/max', i.min()*1e6, i.max()*1e6)
    ax[0].set_xlim(0, 500); ax[0].set_xlabel(T('zaman (ps)', 'time (ps)')); ax[0].set_ylabel(T('DN akımı (µA)', 'DN current (µA)')); ax[0].legend(frameon=False, fontsize=9.5); W = np.geomspace(.2, 10, 60); ax[1].plot(W, OV + dusum(W), color=COB, lw=2); ax[1].plot(W, [OV + dusumD(w) for w in W], color=ACC, lw=2); ax[1].plot(W, W*0 + OV, color=GR, lw=2); ax[1].set_ylim(.15, .6); ax[1].set_xscale('log')
    from matplotlib.ticker import FixedLocator, NullLocator
    ax[1].xaxis.set_major_locator(FixedLocator([.2, .5, 1, 2, 5, 10])); ax[1].xaxis.set_minor_locator(NullLocator()); ax[1].xaxis.set_major_formatter(FMT); ax[1].set_xlabel(T('anahtar genişliği (µm)', 'switch width (µm)')); ax[1].set_ylabel(T('en düşük $V_{ctrl}$ (V)', 'lowest $V_{ctrl}$ (V)')); fmt(*ax); out(fig, 'p7-53-uclu')
    for w in (.5, 1, 2, 4, 10): t, i, q = kolg(w); print('kapi W', w, sure(t, i, 100e-6), q*1e15, 'yuk/anahtarlama fC', 2.9*6*.65)
