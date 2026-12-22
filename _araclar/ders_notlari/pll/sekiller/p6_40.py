"""P6-40 şekilleri: aynı frekanslı 3 ve 5 eviricili halka, frekansın besleme, yük ve akımla ayarı, akımı kısılmış evirici."""
from ortak import *
from p4_24 import gnd, cap, src
from p6_36 import nmos, pmos
from p6_39 import halka, frek, idm, C0, VDD


def guc(X, vdd, dt=1e-13):
    """İkinci yarıda beslemeden çekilen ortalama güç (tek parametre)."""
    x = X[len(X)//2:]; vi = np.roll(x, 1, 1); return vdd*idm(vdd - vi, vdd - x).sum(1).mean()


if __name__ == '__main__':
    V = np.array([.8, .9, 1, 1.2, 1.4, 1.6, 1.8]); t, X = halka(V, T=6e-9, dt=2e-13); fv = np.array([frek(t, X[:, i, 0], v/2) for i, v in enumerate(V)]); print('VDD', V, fv/1e9)
    K = np.array([1, 1.5, 2, 3, 4]); t, X = halka(np.full(5, VDD), C=C0*K, T=4e-9); print('yuk', K, [frek(t, X[:, i, 0], .9)/1e9 for i in range(5)])
    I = np.array([20, 40, 60, 100, 150, 200, 300, 600])*1e-6; t, X = halka(np.full(8, VDD), T=6e-9, dt=2e-13, I0=I); fi = np.array([frek(t, X[:, i, 0], .9) for i in range(8)]); print('akim', I*1e6, fi/1e9, 'I/(2 N C V)', I/6/C0/VDD/1e9*2)
    for n in (3, 5, 7, 9): t, X = halka(VDD, n, T=2.5e-9); print('guc', n, guc(X[:, 0], VDD)*1e6, 'uW', 'NCV2f', n*C0*VDD**2*frek(t, X[:, 0, 0], .9)*1e6)
    fig, ax = plt.subplots(1, 3, figsize=(10.4, 3.5)); ax[0].plot(V, fv/1e9, 'o-', color=COB, lw=2, ms=5); ax[0].set_xlabel('$V_{DD}$ (V)'); ax[0].set_ylabel(T('frekans (GHz)', 'frequency (GHz)')); N = [3, 5, 7, 9]; f = [frek(*(lambda q: (q[0], q[1][:, 0, 0]))(halka(VDD, n, T=2.5e-9)), .9)/1e9 for n in N]; ax[1].plot(N, f, 'o-', color=ACC, lw=2, ms=5); ax[1].set_xlabel(T('evirici sayısı $N$', 'number of inverters $N$')); ax[1].set_xticks(N); ax[2].plot(I*1e6, fi/1e9, 'o-', color='#2a9d5c', lw=2, ms=5); ax[2].set_xlabel(T('evirici başına akım sınırı (µA)', 'current limit per inverter (µA)')); [q.set_ylim(0, 5.5) for q in ax]; fmt(*ax); out(fig, 'p6-40-ayar')
    t, A = halka(VDD, 5, T=3e-9); f5 = frek(t, A[:, 0, 0], .9); t, B = halka(VDD, 3, T=1e-9); k = frek(t, B[:, 0, 0], .9)/f5; t, B = halka(VDD, 3, C=C0*k, T=3e-9); f3 = frek(t, B[:, 0, 0], .9); print('C carpani', k, 'f', f3/1e9, f5/1e9, 'guc', guc(B[:, 0], VDD)*1e6, guc(A[:, 0], VDD)*1e6); fig, ax = plt.subplots(2, 1, figsize=(8.4, 4.4), sharex=True)
    for q, D, n in ((ax[0], B, 3), (ax[1], A, 5)):
        y = D[:, 0, 0] - .9; z = np.nonzero((y[:-1] < 0) & (y[1:] >= 0))[0]; z = z[z > 15000][0]; s = slice(z - 500, z + 6500); [q.plot((t[s] - t[z])*1e12, D[s, 0, i], color=(COB, ACC, '#2a9d5c', '#a06cd5', GR)[i], lw=1.7) for i in range(n)]; w = D[z - 3000:z + 3000, 0, 0]; i9 = 3000 + np.argmax(w[3000:] > .9*VDD); i1 = np.nonzero(w[:3000] < .1*VDD)[0][-1]; print(n, '%10-90 ps', (i9 - i1)*.1, 'egim V/ns', np.gradient(D[:, 0, 0], 1e-13)[z]/1e9); q.set_ylabel(T(f'{n} evirici (V)', f'{n} inverters (V)'))
    ax[1].set_xlabel(T('zaman (ps)', 'time (ps)')); fmt(*ax); out(fig, 'p6-40-kenar')
    fig, a = canvas(8.6, 4.3, 100, 50); L = lambda *p: arr(a, *p, ok=False); L((8, 46), (94, 46)); txt(a, 4, 46, '$V_{DD}$'); L((8, 4), (94, 4)); gnd(a, 50, 4)
    pmos(a, 14, 38, s=-1); L((14, 42), (14, 46)); L((14, 34), (14, 16)); L((19, 38), (21, 38), (21, 33), (14, 33)); dot(a, 14, 33); nmos(a, 14, 12); L((14, 8), (14, 4)); txt(a, 8, 12, '$V_{ctrl}$', ha='right'); L((21, 38), (21, 44), (81, 44), (81, 38)); L((37, 44), (37, 38)); L((59, 44), (59, 38)); dot(a, 37, 44); dot(a, 59, 44)
    for i, x in enumerate((42, 64, 86)):
        c = GR; L((x, 46), (x, 42)); pmos(a, x, 38, c=ACC); L((x, 34), (x, 33.5)); pmos(a, x, 29.5); L((x, 25.5), (x, 24.5)); nmos(a, x, 20.5); L((x, 16.5), (x, 16)); nmos(a, x, 12, c=ACC); L((x, 8), (x, 4)); L((x - 5, 29.5), (x - 5, 20.5)); dot(a, x, 25); L((x, 25), (x + (17 if i < 2 else 7), 25))
        if i: dot(a, x - 5, 25)
    L((37, 25), (33, 25)); dot(a, 37, 25); txt(a, 95.5, 25, T('çıkış', 'out'), COB, ha='left', fs=9); txt(a, 31, 25, T('çıkıştan', 'from out'), COB, ha='right', fs=9); L((37, 12), (35, 12), (35, 7), (26, 7)); [L((x - 5, 12), (x - 7, 12), (x - 7, 7), (x - 29, 7)) for x in (64, 86)]; L((26, 7), (26, 9)); txt(a, 26, 10.6, '$V_{ctrl}$'); out(fig, 'p6-40-kisik', False)
