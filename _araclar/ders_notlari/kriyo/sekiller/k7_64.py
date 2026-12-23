from k7_63 import *


def vtT(T_, k=.55e-3, ts=55.): return .30 - k*((T_**4 + ts**4)**.25 - 300)


def muT(T_, r=.35): return 1/((1 - r)*(T_/300)**1.5 + r)


def idl(v, T_): n = 1.05*kb*(T_**4 + 95.**4)**.25/q0; return muT(T_)*n*np.log1p(np.exp((v - vtT(T_))/n))


def ztc(a_, b_):
    v = np.linspace(.32, 1.2, 40000); d = idl(v, a_) - idl(v, b_); i = np.where(np.diff(np.sign(d)))[0]; return v[i[0]] if len(i) else np.nan


if __name__ == '__main__':
    v = np.linspace(.1, .9, 400); fig, a = plt.subplots(figsize=(8, 4.2)); s0 = idl(.9, 300)
    for t, c in ((473, ACC), (300, BK), (77, MOR), (4, COB)): a.plot(v, idl(v, t)/s0, color=c, lw=2.3, label=f'{t} K')
    z = ztc(300, 473); print('ztc 300-473', z, 'orta', [(t, round(float(ztc(300, t)), 3)) for t in (425, 350, 250, 200, 150, 100, 77, 30, 4)]); a.plot(z, idl(z, 300)/s0, 'o', color=ACC, ms=8); fmt(a); a.set_ylim(0, 1.9); a.set_xlabel(T('kapı gerilimi (V)', 'gate voltage (V)')); a.set_ylabel(T('akım (oransal)', 'current (relative)')); a.legend(frameon=False, fontsize=10.5); out(fig, 'k7-64-ztc')
    t = np.r_[np.linspace(4, 280, 60), np.linspace(320, 473, 30)]; fig, a = plt.subplots(figsize=(8, 3.9)); a.plot(t, [ztc(300, x) for x in t], color=COB, lw=2.4); a.axvspan(298, 473, color=GR, alpha=.14, lw=0); a.text(385, .385, T('derste ölçülen bölge', 'range measured in the lecture'), ha='center', fontsize=10); fmt(a); a.set_xlabel(T('300 K ile karşılaştırılan sıcaklık (K)', 'temperature compared with 300 K (K)')); a.set_ylabel(T('kesişme gerilimi (V)', 'crossing voltage (V)')); a.set_ylim(.36, .62); out(fig, 'k7-64-kayma')
    print('Weff', 2*22*2*(15 + 11)/1e3, 'gm/ID max 300', 1/(1.05*kb*300/q0), '4K', 1/(1.05*kb*95/q0))
