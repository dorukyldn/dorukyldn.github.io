"""T6-36 şekilleri: hız doymalı MOSFET akımı; kapı direnci ve fmax."""
from t6_35 import *


def idv(V, L=60., Ec=6e4, C=1.7e-6, v=1e7):
    """Aşma gerilimi V (V): akım (mA/µm); hız doyması ile."""
    E = Ec*L*1e-7; return C*v*V**2/(V + E)*1e3*1e-4


def rkapi(W, Wf, L=.06, Rs=10., cift=False, Rk=8.):
    """Kapı direnci (ohm): toplam en W, parmak eni Wf (µm), Rk parmak başına değme."""
    N = W/Wf; return Rs*Wf/L/(12 if cift else 3)/N + Rk/N/(2 if cift else 1)


def fmaks(W, Wf, cift=False, ft=200e9, gm=1.2e-3, gds=.12e-3, cgd=.35e-15, Ri=60.):
    """fmax (Hz); gm, gds, cgd µm başına."""
    R = rkapi(W, Wf, cift=cift)*W + Ri; return ft/2/np.sqrt(R*(gds + 2*np.pi*ft*cgd))


if __name__ == '__main__':
    V = np.linspace(0, .8, 200); fig, a = plt.subplots(figsize=(7.6, 3.9)); E = 6e4*60e-7; k = 1.7e-6*1e7*.1/E; a.plot(V, k*V**2, color=GR, lw=1.8, ls='--', label=T('karesel yasa', 'square law')); a.plot(V, idv(V), color=COB, lw=2.5, label=T('hız doymalı', 'velocity saturated')); a.set_ylim(0, 1); a.axvspan(0, .1*E/.9, color=ACC, alpha=.12, lw=0); a.legend(frameon=False); a.set_xlabel(T('aşma gerilimi (V)', 'overdrive (V)')); a.set_ylabel(T('akım (mA/µm)', 'current (mA/µm)')); fmt(a); out(fig, 't6-36-akim'); print('EcL', E, '10% sinir', .1*E/.9, 'oran', [(q, round(idv(q)/(k*q*q), 2)) for q in (.05, .1, .2, .4)])
    fig, a = plt.subplots(figsize=(7.6, 3.9)); w = np.linspace(.4, 8, 200)
    for c, q, l in ((ACC, False, T('tek uçtan', 'one side')), (COB, True, T('iki uçtan', 'both sides'))): a.plot(w, fmaks(40., w, q)/1e9, color=c, lw=2.4, label=l); print(q, [(u, round(rkapi(40, u, cift=q), 2), round(fmaks(40., u, q)/1e9)) for u in (.5, 1, 2, 4, 8)])
    a.legend(frameon=False); a.set_ylim(0, None); a.set_xlabel(T('parmak eni (µm)', 'finger width (µm)')); a.set_ylabel('$f_{max}$ (GHz)'); fmt(a); out(fig, 't6-36-fmax')
    for e in (1.2, 4.): s = e + 1./3 + 1.5/3; print('CET', e, s, 'sigada kayip', 1 - e/s)
