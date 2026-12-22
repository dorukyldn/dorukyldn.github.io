"""A5-33 şekilleri: ışıyan kenara yakın iki yarıkla TM10 ve TM30'un yaklaşması; genlik ve faz hatasına göre eksen oranı."""
from ortak import *
from oyuk import *
from a5_29 import harita
import yama as Ym
ER, H = 2.55, .00159


def cift(ly, xs, L0=.04, W0=.03, d=.0005, w=.001, n=2):
    """Çeyrek bölge: x = 0 kısa (tek bakışım), y = 0 manyetik duvar. Yarık: |x| = xs (fiziksel kenardan içeri), boy ly."""
    dl = Ym.dLb(ER, W0, H); a, b = L0/2 + dl, W0/2 + dl; nx, ny = int(round(a/d)), int(round(b/d)); X, Y = np.meshgrid((np.arange(nx) + .5)*d, (np.arange(ny) + .5)*d); M = ~((abs(X - (L0/2 - xs)) < w/2) & (Y < ly/2)); K = M & (X < d)
    k, V = coz(M, K, d, n); return X, Y, M, V, k*C0/2/np.pi/np.sqrt(Ym.ee(ER, W0, H))


def eksen(g, faz):
    """Genlik farkı g (dB) ve faz (derece) → eksen oranı (dB)."""
    a = 10**(g/20); p = np.radians(faz); s = np.sqrt(1 + a**4 + 2*a*a*np.cos(2*p)); return 10*np.log10((1 + a*a + s)/np.maximum(1 + a*a - s, 1e-9))


if __name__ == '__main__':
    for xs in (.001, .002, .003, .004): print('yarık kenardan', xs*1e3, 'mm', [np.round(cift(l, xs)[4]/1e9, 2) for l in (0, .028)])
    xs = .002; ls = np.arange(0, .0291, .002); F = []; onc = None
    for l in ls:  # üçüncü kipler TM12 ile karışmasın: TM30'u alan benzerliğiyle izle
        X, Y, M, V, f = cift(l, xs, n=4); W = [np.nan_to_num(v) for v in V]; h = np.sin(3*np.pi*X/2/X.max())*M if onc is None else onc
        r = [abs((w*h).sum())/np.sqrt((w*w).sum()*(h*h).sum()) for w in W]; j = 1 + int(np.argmax(r[1:])); onc = W[j]; F.append((f[0]/1e9, f[j]/1e9)); print('kip', j, np.round(f/1e9, 2), np.round(r, 2))
    F = np.array(F); print(np.c_[ls*1e3, F, F[:, 1]/F[:, 0]].round(2)); fig, ax = plt.subplots(1, 2, figsize=(10.4, 3.7)); a = ax[0]
    a.plot(ls*100, F[:, 0], color=COB, lw=2.4, label='TM₁₀'); a.plot(ls*100, F[:, 1], color=ACC, lw=2.4, label='TM₃₀'); a.set_ylim(0, 7.5); a.set_xlabel(T('yarık boyu (cm)', 'slot length (cm)')); a.set_ylabel('f (GHz)'); a.legend(frameon=False, fontsize=10, loc='lower left')
    b = ax[1]; p = np.linspace(-40, 40, 321)
    for g, c in ((0, COB), (1, BK), (2, ACC)): b.plot(p, eksen(g, 90 + p), color=c, lw=2.3, label=f'{g} dB')
    b.axhline(3, color=GR, lw=1, ls='--'); b.set_ylim(0, 7); b.set_xlabel(T('90°\'den faz hatası (°)', 'phase error from 90° (°)')); b.set_ylabel(T('eksen oranı (dB)', 'axial ratio (dB)')); b.legend(frameon=False, fontsize=10, loc='upper center', title=T('genlik farkı', 'amplitude error'), title_fontsize=10); fmt(*ax); fig.subplots_adjust(wspace=.25); out(fig, 'a5-33-ikibant')
    for g in (0, .5, 1, 2, 3): q = np.linspace(0, 40, 4001); r = eksen(g, 90 + q); print('AR', g, 'faz 0:', r[0], '3 dB sınır faz', q[np.argmax(r > 3)])
    print('kazanç farkı', 20*np.log10(3.48/2.22), 'dual', 1/np.sqrt(2))
