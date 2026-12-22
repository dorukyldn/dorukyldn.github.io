"""P6-41 şekilleri: akım ve gerilim denetimli halka, AC bağlaşımlı tampon. Halka p6_39 ile aynı."""
from ortak import *
from p4_24 import gnd, cap, src
from p6_39 import halka, frek, idm, evir, C0, VDD


def cco(I, Cd=300e-15, T=8e-9, dt=2e-13):
    """Tepeden akımla beslenen halka: x düğümleri ve sanal besleme v."""
    I = np.asarray(I); x = np.zeros((len(I), 3)); x[:, 1] = .7; v = np.full(len(I), .8); K = int(T/dt); X, V = np.zeros((K, len(I))), np.zeros((K, len(I)))
    for k in range(K): vi = np.roll(x, 1, 1); ip = idm(v[:, None] - vi, v[:, None] - x); x = x + dt*(ip - idm(vi, x))/C0; v = v + dt*(I - ip.sum(1))/Cd; X[k], V[k] = x[:, 0], v
    return np.arange(K)*dt, X, V


def tampon(Cac, w, Cp=5e-15, vh=1.2, T=4e-9, dt=1e-13, dogru=False):
    """vh beslemeli halka + Cac + öz kutuplu w genişliğinde evirici + VDD beslemeli evirici. dogru: tampon doğrudan bağlı."""
    m = len(Cac); x = np.zeros((m, 3)); x[:, 1] = vh; vx = np.full(m, .9); vb = np.zeros(m); K = int(T/dt); R = np.zeros((3, K, m)); D = (C0 + Cac)*(Cac + Cp) - Cac**2
    for k in range(K):
        i = evir(np.roll(x, 1, 1), x, vh); ix = w*evir(vx, vx, VDD); da = ((Cac + Cp)*i[:, 0] + Cac*ix)/D; dx = (Cac*i[:, 0] + (C0 + Cac)*ix)/D; vb = np.clip(vb + dt*evir(x[:, 0] if dogru else vx, vb, VDD)/C0, 0, VDD); x[:, 1:] += dt*i[:, 1:]/C0; x[:, 0] += dt*da; vx = vx + dt*dx; R[:, k] = x[:, 0], vx, vb
    return np.arange(K)*dt, R


if __name__ == '__main__':
    I = np.array([10, 20, 40, 80, 150, 250, 400])*1e-6; t, X, V = cco(I); h = len(t)//2; vm = V[h:].mean(0); fc = np.array([frek(t, X[:, i], vm[i]/2) for i in range(len(I))]); print('CCO I', I*1e6, 'V', vm, 'f', fc/1e9); t, Y = halka(vm, T=8e-9, dt=2e-13); fv = np.array([frek(t, Y[:, i, 0], v/2) for i, v in enumerate(vm)]); print('VCO f', fv/1e9)
    for i, v in enumerate(vm): y = Y[h:, i]; vi = np.roll(y, 1, 1); print('VCO akim', idm(v - vi, v - y).sum(1).mean()*1e6, 'C V f N', 3*C0*v*fv[i]*1e6)
    fig, ax = plt.subplots(1, 2, figsize=(9.2, 3.7)); ax[0].plot(I*1e6, fc/1e9, 'o-', color=COB, lw=2, label=T('akımla', 'with current')); ax[0].set_xlabel('$I_{VCO}$ (µA)'); ax[1].plot(vm, fv/1e9, 'o-', color=ACC, lw=2, label=T('gerilimle', 'with voltage')); ax[1].plot(vm, fc/1e9, 'x', color=COB, ms=9, mew=2, label=T('akımla (ölçülen gerilimde)', 'with current (at measured voltage)')); ax[1].set_xlabel('$V_{DD,VCO}$ (V)'); [(q.set_ylabel(T('frekans (GHz)', 'frequency (GHz)')), q.legend(frameon=False, fontsize=9.5)) for q in ax]; fmt(*ax); out(fig, 'p6-41-cco')
    Cc = np.array([1e-20, 2e-15, 5e-15, 10e-15, 20e-15, 50e-15, 200e-15])
    duty = lambda y: (y[len(y)//2:] > VDD/2).mean()
    for w in (.1, .4): 
        t, R = tampon(Cc, w); print('w', w)
        for i, c in enumerate(Cc): q = R[1][len(t)//2:, i]; print('Cac fF', round(c*1e15, 1), 'f', frek(t, R[0][:, i], .6)/1e9, 'Vx genlik tt', np.ptp(q), 'gorev', duty(R[2][:, i]))
        if w == .1: S = R
    t, G = tampon(np.array([1e-20]), .1, dogru=True); print('dogrudan gorev', duty(G[2][:, 0]), 'tepe', G[2][len(t)//2:, 0].max(), G[2][len(t)//2:, 0].min())
    fig, ax = plt.subplots(2, 1, figsize=(8.4, 4.8), sharex=True); s = slice(len(t) - 12000, None); tt = (t[s] - t[s][0])*1e12
    for q, a_, b_, l in ((ax[0], G[0][s, 0], G[2][s, 0], T('doğrudan (V)', 'direct (V)')), (ax[1], S[1][s, 4], S[2][s, 4], T('AC bağlaşım (V)', 'AC coupled (V)'))): q.plot(tt, a_, color=GR, lw=1.7, label=T('tampon girişi', 'buffer input')); q.plot(tt, b_, color=COB, lw=2, label=T('tampon çıkışı', 'buffer output')); q.axhline(.9, color=ACC, ls=':', lw=1.2); q.set_ylabel(l)
    ax[0].legend(frameon=False, loc='center left', bbox_to_anchor=(1, .5), fontsize=9.5); ax[1].set_xlabel(T('zaman (ps)', 'time (ps)')); fmt(*ax); out(fig, 'p6-41-tampon')
    fig, a = canvas(9, 2.7, 100, 30)
    def ev(x, y, s, c=BK): a.plot([x, x, x + 8, x], [y - 4, y + 4, y, y - 4], color=c, lw=1.6); a.add_patch(plt.Circle((x + 9, y), 1, fc='none', ec=c, lw=1.4)); txt(a, x + 4, y + 7, s, c, fs=9)
    L = lambda *p, c=BK: arr(a, *p, ok=False, c=c); y = 14; [ev(x, y, '$V_{DD,VCO}$' if i == 1 else '', COB) for i, x in enumerate((6, 20, 34))]; L((16, y), (20, y), c=COB); L((30, y), (34, y), c=COB); L((44, y), (52, y), c=COB); dot(a, 47, y, COB); L((47, y), (47, 4), (2, 4), (2, y), (6, y), c=COB); [a.plot([x, x], [y - 3, y + 3], color=BK, lw=1.9) for x in (52, 53.6)]; txt(a, 52.8, y - 5.5, '$C_{ac}$'); L((53.6, y), (63, y)); dot(a, 59, y, ACC); txt(a, 58, y + 3, '$V_x$', ACC, ha='right'); ev(63, y, '$V_{DD}$'); L((73, y), (81, y)); dot(a, 76, y); L((76, y), (76, 25), (59, 25), (59, y)); ev(81, y, '$V_{DD}$'); arr(a, (91, y), (97, y)); txt(a, 95, y + 4, T('saat', 'clock'), fs=9.5); out(fig, 'p6-41-devre', False)
