"""T2-12 şekilleri: IMPATT güç sınırları (elektronik ve ısıl), malzeme karşılaştırması."""
from t2_11 import *
# Em (V/cm), vs (cm/s), kapa (W/cm·K, sıcak), bağıl dielektrik
IM = {'Si': (5e5, 1e7, .8, 11.7), 'GaAs': (5e5, 7e6, .3, 12.9), 'GaN': (3e6, 1.5e7, 1.3, 8.9), 'SiC': (3e6, 1.2e7, 2.5, 9.7)}


def gucler(k, f, X=10., dT=200., eta=.1):
    """Elektronik sınır ve ısıl sınır (W, çıkış)."""
    E, v, K, e = IM[k]; return (E*v)**2/(4*np.pi**2*X*f**2), K*dT/(2*np.pi*f*e*8.854e-14*X)*eta/(1 - eta)


if __name__ == '__main__':
    fig, ax = plt.subplots(1, 2, figsize=(9.6, 4), sharey=True); f = np.logspace(10, 11.7, 200); a = ax[0]; p, t = gucler('Si', f); a.loglog(f/1e9, p, color=COB, lw=1.6, ls='--', label=T('elektronik, 1/f²', 'electronic, 1/f²')); a.loglog(f/1e9, t, color=ACC, lw=1.6, ls='--', label=T('ısıl, 1/f', 'thermal, 1/f')); a.loglog(f/1e9, np.minimum(p, t), color=BK, lw=2.6, label=T('gerçekleşebilen', 'achievable')); a.set_title('Si', fontsize=11.5); a.legend(frameon=False, fontsize=10); a.set_ylabel(T('sürekli çıkış gücü (W)', 'continuous output power (W)'))
    for k, c in zip(IM, (COB, ACC, MOR, GR)): p, t = gucler(k, f); ax[1].loglog(f/1e9, np.minimum(p, t), color=c, lw=2.2, label=k); fc = f[np.argmin(abs(np.log(p/t)))]; print(k, 'kose GHz', gucler(k, 1.)[0]/gucler(k, 1.)[1]/1e9, [(g, *np.round([float(z) for z in gucler(k, g*1e9)], 2)) for g in (10, 30, 100, 200)])
    ax[1].legend(frameon=False, fontsize=10); [a.set_xlabel(T('frekans (GHz)', 'frequency (GHz)')) for a in ax]; fmt(*ax); [(a.xaxis.set_major_formatter(FMT), a.set_ylim(.05, 1e3)) for a in ax]; ax[0].yaxis.set_major_formatter(FMT); out(fig, 't2-12-guc')
    print([(g, 1e7/2/g/1e9*1e4) for g in (10, 30, 94, 140)])
    fig, a = canvas(9.4, 3.4, 120, 43); P = lambda x, y, w, h, c, al=.5: a.add_patch(plt.Rectangle((x, y), w, h, fc=c, alpha=al, lw=0))
    P(8, 4, 40, 12, ACC, .45); txt(a, 28, 10, T('bakır ısı alıcı', 'copper heat sink')); P(20, 16, 16, 2, BK, .6); P(20, 18, 16, 3, ACC, .8); P(20, 21, 16, 9, COB, .25); P(20, 30, 16, 2, BK, .6); a.plot([28, 28], [32, 38], color=BK, lw=1.6); arr(a, (55, 19.5), (37, 19.5), c=ACC); txt(a, 56, 19.5, T('eklem: ısının kaynağı', 'junction: heat source'), ACC, ha='left'); txt(a, 56, 26, T('sürüklenme bölgesi', 'drift region'), COB, ha='left'); txt(a, 56, 31, T('diyot baş aşağı', 'diode upside down'), GR, ha='left'); out(fig, 't2-12-isi')
