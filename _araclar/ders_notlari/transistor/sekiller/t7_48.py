"""T7-48 şekilleri: HBT gecikme bütçesi; emetör eniyle fT ve fmax."""
from t7_47 import *


def gecikme(J=8e-3, WB=30, XC=80, Cje=10e-15, W=.13, rE=3., v=1e7, gen=4., D=12., eg=.35):
    """(taban) birim: J A/µm², nm, F/µm², rE Ω·µm². gen: toplam/etkin kolektör alanı. Süreler ps."""
    Cbc = ES*1e-4/(XC*1e-3)*(1 + gen*.13/W); r = {'Cje': VT/J*Cje, 'Cbc': VT/J*Cbc, 'baz': (WB*1e-7)**2/2/D*eg + WB*1e-7/v*.5, 'kol': XC*1e-7/2/v, 'RC': (rE + 3.)*Cbc}; return {k: x*1e12 for k, x in r.items()}, Cbc


if __name__ == '__main__':
    r, C = gecikme(); s = sum(r.values()); print(r, s, 'fT', 1e3/2/np.pi/s, 'Cbc', C*1e15)
    ad = {'Cje': T('baz–emetör sığası', 'base–emitter cap.'), 'Cbc': T('baz–kolektör sığası', 'base–collector cap.'), 'baz': T('baz geçişi', 'base transit'), 'kol': T('kolektör geçişi', 'collector transit'), 'RC': T('parazitik RC', 'parasitic RC')}
    fig, a = plt.subplots(figsize=(7.8, 3.4)); k = list(r); a.barh(range(5), [r[q] for q in k], color=[COB, COB, ACC, ACC, MOR], alpha=.85); a.set_yticks(range(5)); a.set_yticklabels([ad[q] for q in k]); a.invert_yaxis(); a.set_xlabel(T('gecikme (ps)', 'delay (ps)')); a.xaxis.set_major_formatter(lambda q, p: dec(round(q, 2)))
    for i, q in enumerate(k): a.text(r[q] + .004, i, dec(round(r[q], 2)), va='center', fontsize=11, color=BK)
    a.set_xlim(0, max(r.values())*1.18); out(fig, 't7-48-gecikme')
    W = np.linspace(.06, 1, 100); f, g = [], []
    for w in W:
        r, C = gecikme(W=w); ft = 1/2/np.pi/sum(r.values())/1e-12; Rb = 3000*w/12 + 800*.06/2 + 20.; f.append(ft/1e9); g.append(np.sqrt(ft/8/np.pi/Rb/(C*w))/1e9)
    fig, a = plt.subplots(figsize=(7.8, 3.7)); a.plot(W, f, color=COB, lw=2.4, label='fT'); a.plot(W, g, color=ACC, lw=2.4, label='fmax'); a.legend(frameon=False); a.set_ylim(0, None); a.set_xlabel(T('emetör eni (µm)', 'emitter width (µm)')); a.set_ylabel(T('frekans (GHz)', 'frequency (GHz)')); fmt(a); out(fig, 't7-48-genislik'); print([(w, round(np.interp(w, W, f)), round(np.interp(w, W, g))) for w in (.09, .13, .25, .5, 1)])
