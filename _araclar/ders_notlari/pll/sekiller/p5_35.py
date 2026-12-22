"""P5-35 şekilleri: kapılanmış (örneklenmiş) pompa gürültüsü, güç yoğunluğunun tov/TR ile azalması; benzetim."""
from ortak import *
from p5_32 import psd
if __name__ == '__main__':
    M = 200; n = M*2**14; fs = float(M); g = np.random.default_rng(1).normal(0, 1, n); g *= np.sqrt(fs/2); k = np.arange(n) % M; R = []; fig, ax = plt.subplots(1, 2, figsize=(9.4, 3.8), gridspec_kw=dict(width_ratios=[1.1, 1])); t = np.arange(4*M)/M
    ax[0].plot(t, np.where(k[:4*M] < 20, g[:4*M], 0), color=ACC, lw=.9); ax[0].set_xlabel(T('zaman / $T_R$', 'time / $T_R$')); ax[0].set_ylabel(T('süzgece giren gürültü akımı', 'noise current into the filter')); ax[0].set_yticks([])
    for D in (.02, .05, .1, .2, .5, 1): f, P = psd(np.where(k < round(D*M), g, 0), fs, M*64); m = (f > .02) & (f < .5); R.append((D, P[m].mean())); print(D, P[m].mean())
    R = np.array(R); ax[1].loglog(R[:, 0], R[:, 0], color=GR, lw=1.6, label=r'$t_{ov}/T_R$'); ax[1].loglog(R[:, 0], R[:, 1], 'o', color=COB, ms=7, label=T('benzetim', 'simulation')); ax[1].set_xlabel('$t_{ov}/T_R$'); ax[1].set_ylabel(T('güç yoğunluğu / sürekli açıkken', 'power density / always on')); ax[1].legend(frameon=False); fmt(*ax); ax[0].set_yticks([]); out(fig, 'p5-35-kapi')
