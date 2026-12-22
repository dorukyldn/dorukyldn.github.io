"""PD-02 şekilleri: paralel RC hedefi ve reaktif uyum, birleştirici toleransı, sürüş denetimli outphasing."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/pa/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GR = '#888888'
import matplotlib.pyplot as plt
import schemdraw, schemdraw.elements as elm
from matplotlib.ticker import FuncFormatter
def dec(v, p=None):
    s = f'{v:g}'; return s.replace('.', ',') if LANG == 'tr' else s
FMT = FuncFormatter(dec)
from pc_02 import smith
from pc_04 import adm
RP, CP, F0 = 40., .6e-12, 8.5e9; F = np.linspace(6e9, 12e9, 61)
def target(f): return 1/(1/RP - 2j*np.pi*f*CP)
def net(x, f):
    """50 Ω yükten transistöre: şönt L3, şönt C3, seri L2-C2, şönt L1 (nH, pF)."""
    w = 2*np.pi*f; L1, L2, C2, L3, C3 = np.exp(x)
    y = 1/50 + 1/(1j*w*L3*1e-9) + 1j*w*C3*1e-12; z = 1/y + 1j*w*L2*1e-9 + 1/(1j*w*C2*1e-12); return 1/(1/z + 1/(1j*w*L1*1e-9))
def gam(z, zt): return abs((z - zt)/(z + np.conj(zt)))
def fit(zt, seed=1, n=6000):
    r = np.random.default_rng(seed); best = None
    for s in range(6):
        x = r.normal(np.log([1., 1., .8, 1., .4]), .5); c = gam(net(x, F), zt).max(); st = .3
        for _ in range(n):
            y = x + st*r.standard_normal(5)*(r.random(5) < .5); d = gam(net(y, F), zt).max()
            if d < c: x, c, st = y, d, min(st*1.3, .5)
            else: st = max(st*.985, 1e-4)
        if best is None or c < best[1]: best = (x, c)
    return best
if __name__ == '__main__':
    xa, ca = fit(np.full(len(F), target(F0))); xb, cb = fit(target(F)); fig, ax = plt.subplots(1, 2, figsize=(10, 4.6)); a = ax[0]; smith(a); g = lambda z: (z/50 - 1)/(z/50 + 1)
    for z, c, l in ((target(F), '#111111', T('transistörün istediği', 'wanted by transistor')), (net(xa, F), ACC, T('sabit hedefe göre ağ', 'network for fixed target')), (net(xb, F), COB, T('RC hedefine göre ağ', 'network for RC target'))): q = g(z); a.plot(q.real, q.imag, color=c, lw=2.2, label=l); a.plot(q.real[0], q.imag[0], 'o', color=c, ms=6)
    a.legend(frameon=False, fontsize=9.5, loc='lower left', bbox_to_anchor=(-.14, -.1)); b = ax[1]; fg = F/1e9
    for x, zt, c, s, l in ((xa, np.full(len(F), target(F0)), ACC, '--', T('sabit hedefle beklenen', 'expected with fixed target')), (xa, target(F), ACC, '-', T('aynı ağ, gerçek transistör', 'same network, real transistor')), (xb, target(F), COB, '-', T('RC hedefli ağ', 'network with RC target'))): b.plot(fg, 20*np.log10(gam(net(x, F), zt)), color=c, ls=s, lw=2.2, label=l)
    b.set_ylim(-62, 0); b.set_xlabel(T('frekans (GHz)', 'frequency (GHz)')); b.set_ylabel(T('hedefe göre yansıma (dB)', 'reflection relative to target (dB)')); b.legend(frameon=False, fontsize=9.5, loc='lower left'); fig.tight_layout(); save_mpl(fig, str(OUT / f'pd-02-uyum{SUF}.svg'))
    p = np.linspace(.03, np.pi/2, 300); bo = 20*np.log10(np.sin(p)); fig, a = plt.subplots(figsize=(7.6, 3.8)); et = lambda y: 60*y.real/abs(y)
    for x, c, s in ((1.04, GR, '-'), (1.3, COB, '-'), (1.56, ACC, '-')): a.plot(bo, et(adm(p, x)), color=c, ls=s, lw=2.3, label=T(f'reaktans {round(100*x/1.3 - 100):+d} %'.replace('-', '−'), f'reactance {round(100*x/1.3 - 100):+d}%'.replace('-', '−')) if x != 1.3 else T('tasarım değeri', 'design value'))
    a.set_xlim(-14, 0); a.set_ylim(0, 66); a.set_xlabel(T('tepe güce göre çıkış (dB)', 'output relative to peak power (dB)')); a.set_ylabel(T('verim (%)', 'efficiency (%)')); a.legend(frameon=False, fontsize=10, loc='lower right'); fig.tight_layout(); save_mpl(fig, str(OUT / f'pd-02-tolerans{SUF}.svg'))
    y = adm(p, 1.3); G0 = 10**(1.2); po = np.sin(p)**2; ym = abs(y).max(); pin = (abs(y)/ym)**2; e = et(y); pc = e*(1 - 1/(G0*po)); pt = e*(1 - pin/(G0*po)); cb_ = 60*np.sin(p)*(1 - 1/G0); fig, a = plt.subplots(figsize=(7.6, 3.8))
    for q, c, s, l in ((pt, COB, '-', T('faz ve sürüş birlikte', 'phase and drive together')), (pc, ACC, '-', T('yalnız faz, sabit sürüş', 'phase only, constant drive')), (cb_, GR, '--', T('B sınıfı', 'class B'))): a.plot(bo, np.maximum(q, 0), color=c, ls=s, lw=2.3, label=l)
    a.set_xlim(-14, 0); a.set_ylim(0, 66); a.set_xlabel(T('tepe güce göre çıkış (dB)', 'output relative to peak power (dB)')); a.set_ylabel('PAE (%)'); a.legend(frameon=False, fontsize=10, loc='upper left'); fig.tight_layout(); save_mpl(fig, str(OUT / f'pd-02-surus{SUF}.svg'))
    if LANG == 'tr':
        print('A', np.exp(xa), 20*np.log10(ca), 'gercek', 20*np.log10(gam(net(xa, F), target(F)).max()), 'B', np.exp(xb), 20*np.log10(cb), 'BodeFano', 20*np.log10(np.exp(-1/(2*6e9*RP*CP))))
        for i in (0, 25, 60): print(F[i]/1e9, target(F[i]))
        for d in (0, 3, 6, 8, 10):
            i = abs(bo + d).argmin(); print(d, 'tol', [round(float(et(adm(p[i:i+1], x))[0]), 1) for x in (1.04, 1.3, 1.56)], 'sabit', round(pc[i], 1), 'izleyen', round(pt[i], 1), 'B', round(cb_[i], 1), 'surus dB', round(10*np.log10(pin[i]), 1))
        m = 1 - gam(net(xa, F), target(F))**2; print('en kotu uyum kaybi dB', 10*np.log10(m.min()))
