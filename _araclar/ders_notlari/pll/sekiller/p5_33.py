"""P5-33: gürültü aktarım işlevleri ve çıkış faz gürültüsü. Model: fR 40 MHz, N 64, KVCO 1 GHz/V, en düz tasarım. Bütün spektrumlar tek yanlı."""
from ortak import *
from p4_28 import tasar, Lg
FR, N, KV, KT = 40e6, 64, 1e9, 1.380649e-23*300
FO = N*FR


class PLL:
    """Kaynak varsayımları: referans -148, bölücü -155 dBc/Hz (düz); pompa gamma=1, Vov=0,2 V, örtüşme 0,5 ns; VCO 1 MHz'de Lv dBc/Hz, 1/f^3 köşesi 200 kHz."""
    def __init__(s, fu=1e6, PM=60, R=2e3, Lv=-112, tov=.5e-9): s.kc, s.C1, s.C2, s.I = tasar(fu, PM, R, KV, N); s.R, s.Lv, s.tov = R, Lv, tov
    def L(s, f): return Lg(f, s.R, s.C1, s.C2, s.I, KV, N)
    def ntf(s, f):
        L = s.L(f); H = L/(1 + L); w = 2j*np.pi*f; vr = s.C1/(s.C1 + s.C2)/(1 + w*s.R*s.C1*s.C2/(s.C1 + s.C2)); return dict(ref=N*H, cp=2*np.pi*N/s.I*H, R=vr*2*np.pi*KV/w/(1 + L), vco=1/(1 + L), div=N*H)
    def kaynak(s, f): o = np.ones_like(f); g = 2*s.I/.2; return dict(ref=2*10**(-14.8)*o, cp=s.tov*FR*2*4*KT*g*o, R=4*KT*s.R*o, vco=2*10**(s.Lv/10)*(1e6/f)**2*(1 + 2e5/f), div=2*10**(-15.5)*o)
    def cikis(s, f): H, S = s.ntf(f), s.kaynak(f); return {k: S[k]*abs(H[k])**2 for k in H}
    def sigma(s, f1=1e3, f2=FR/2):
        f = np.logspace(np.log10(f1), np.log10(f2), 3000); D = s.cikis(f); q = {k: np.sqrt(((v[1:] + v[:-1])/2*np.diff(f)).sum())/2/np.pi/FO for k, v in D.items()}; q['top'] = np.sqrt(sum(v*v for v in q.values())); return q


AD = dict(ref=T('referans', 'reference'), cp=T('yük pompası', 'charge pump'), R=T('direnç', 'resistor'), vco='VCO', div=T('bölücü', 'divider'))
RN = dict(ref=GR, cp=ACC, R='#2a9d5c', vco=COB, div='#a06cd5')
if __name__ == '__main__':
    p = PLL(); f = np.logspace(3.5, np.log10(FR/2), 800); H = p.ntf(f); print('ICP uA', p.I*1e6, 'C1 pF', p.C1*1e12, 'C2', p.C2*1e12); db = lambda x: 20*np.log10(abs(x))
    fig, ax = plt.subplots(1, 3, figsize=(10.4, 3.5)); ax[0].semilogx(f, db(H['ref']), color=RN['ref'], lw=2.2); ax[1].semilogx(f, db(H['R']), color=RN['R'], lw=2.2); ax[2].semilogx(f, db(H['vco']), color=RN['vco'], lw=2.2)
    for a, t in zip(ax, (T('referans, bölücü (pompa aynı biçimde)', 'reference, divider (pump: same shape)'), T('direnç (rad/V)', 'resistor (rad/V)'), 'VCO')): a.set_title(t, fontsize=10); a.set_xlabel(T('kayma frekansı (Hz)', 'offset frequency (Hz)')); a.axvline(1e6, color=GR, ls='--', lw=1)
    ax[0].set_ylabel(T('|aktarım| (dB)', '|transfer| (dB)')); fmt(*ax); out(fig, 'p5-33-ntf')
    print('ref 0', db(H['ref'][0]), 'tepe', db(H['ref']).max(), 'R tepe', db(H['R']).max(), f[np.argmax(abs(H['R']))], 'vco tepe', db(H['vco']).max())
    D = p.cikis(f); fig, a = plt.subplots(figsize=(8.4, 4.4)); [a.semilogx(f, 10*np.log10(v/2), color=RN[k], lw=1.8, label=AD[k]) for k, v in D.items()]; a.semilogx(f, 10*np.log10(sum(D.values())/2), color=BK, lw=2.6, label=T('toplam', 'total')); a.semilogx(f, 10*np.log10(p.kaynak(f)['vco']/2), ':', color=COB, lw=1.5, label=T('VCO, tek başına', 'VCO, free running')); a.set_ylim(-150, -75); a.set_xlabel(T('kayma frekansı (Hz)', 'offset frequency (Hz)')); a.set_ylabel(T('çıkış faz gürültüsü (dBc/Hz)', 'output phase noise (dBc/Hz)')); a.legend(frameon=False, ncol=2, fontsize=9.5); fmt(a); out(fig, 'p5-33-cikis')
    S = p.sigma(); print({k: round(v*1e15) for k, v in S.items()}); print('ust sinir 1 GHz', {k: round(v*1e15) for k, v in p.sigma(f2=1e9).items()})
    # zaman benzetimi ile direnç NTF denetimi: kT/C
    g = np.logspace(1, 11, 200000); w = 2j*np.pi*g; vr = p.C1/(p.C1 + p.C2)/(1 + w*p.R*p.C1*p.C2/(p.C1 + p.C2)); print('Vc direnc gurultusu uV', np.sqrt(np.trapezoid(4*KT*p.R*abs(vr)**2, g))*1e6, np.sqrt(KT*p.C1/p.C2/(p.C1 + p.C2))*1e6)
