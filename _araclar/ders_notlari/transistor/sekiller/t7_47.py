"""T7-47 şekilleri: iki parmaklı HBT'de kazanç çökmesi; sıcaklıkla beta: Si ve GaAs."""
from t7_46 import *


def cok(V, IB, Re, Rt=1000., ph=1.1e-3, b0=100, T0=120., as_=.02):
    """İki parmak: (I1, I2) A; toplam baz akımı sabit, 1. parmak %2 daha dirençli ısıyla."""
    bt = lambda I, r: b0*np.exp(-I*V*Rt*r/T0)

    def iki(I1):
        k = IB - I1/bt(I1, 1 + as_)
        if k <= 0: return None
        lo, hi = 0., .2
        for _ in range(45):
            m = (lo + hi)/2; lo, hi = (m, hi) if m/bt(m, 1) < k else (lo, m)
        return lo
    F = lambda I, r: VT*np.log(I) + I*Re - ph*Rt*r*V*I
    g = np.linspace(1e-4, .05, 900); r = [(x, iki(x)) for x in g]; r = [(x, y, F(x, 1 + as_) - F(y, 1)) for x, y in r if y and y > 1e-13]
    w = lambda p, q: p[2]/(p[2] - q[2] + 1e-30); k = [(p[0] + w(p, q)*(q[0] - p[0]), p[1] + w(p, q)*(q[1] - p[1])) for p, q in zip(r[:-1], r[1:]) if p[2]*q[2] <= 0 and p[0] >= p[1]*.98]; return k[-1] if k else (np.nan, np.nan)


if __name__ == '__main__':
    fig, a = plt.subplots(figsize=(7.8, 3.9)); V = np.linspace(.5, 9, 60)
    for Re, c in ((0, COB), (3, MOR), (6, ACC)):
        s = np.array([cok(v, 4e-4, Re) for v in V]); ok = np.isfinite(s[:, 0]); a.plot(V[ok], s[ok].sum(1)*1e3, color=c, lw=2.3, label=f'{Re} Ω'); i = np.argmax(s[:, 0] > 1.5*s[:, 1]); print(Re, 'esik V', V[i], 'basit', (VT/s[max(i-1, 0)].mean() + Re)/1.1, [(round(v, 1), np.round(q*1e3, 1)) for v, q in zip(V[::12], s[::12])])
    a.legend(frameon=False, title=T('emetör balastı', 'emitter ballast')); a.set_ylim(0, 45); a.set_xlabel(T('kolektör–emetör gerilimi (V)', 'collector–emitter voltage (V)')); a.set_ylabel(T('toplam akım (mA)', 'total current (mA)')); fmt(a); out(fig, 't7-47-cokme')
    t = np.linspace(300, 450, 60); fig, a = plt.subplots(figsize=(7.8, 3.7)); z = lambda d, q: np.exp(-d/8.617e-5*(1/q - 1/300))
    a.plot(t - 273, z(.06, t), color=COB, lw=2.3, label=T('Si BJT (emetör bandı 60 meV dar)', 'Si BJT (emitter gap 60 meV narrower)')); a.plot(t - 273, z(-.06, t), color=ACC, lw=2.3, label=T('HBT (emetör bandı 60 meV geniş, etkin)', 'HBT (emitter gap 60 meV wider, effective)')); a.axhline(1, color=GR, ls='--'); a.set_ylim(0, 2.8); a.legend(frameon=False, loc='upper left', fontsize=9); a.set_xlabel(T('sıcaklık (°C)', 'temperature (°C)')); a.set_ylabel(T('kazanç (27 °C’ye göre)', 'gain (relative to 27 °C)')); fmt(a); out(fig, 't7-47-sicak'); print('127C', z(.06, 400), z(-.06, 400), 'yuzey', [(w, round(100/(1 + 100*2*(1/w + .1)*.01), 0)) for w in (.5, 1, 2, 10)])
