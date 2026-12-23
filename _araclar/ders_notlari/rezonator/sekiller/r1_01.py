"""R1-01 şekilleri: rezonatörün görevleri, LC salınımı ve sönümü, paralel/seri RLC, enerji dengesi."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "pll/sekiller"))
import ortak
from ortak import *
ortak.IMG = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/rezonator/img"
F0, Z0 = 6e9, 50.0
W0 = 2*np.pi*F0
L, C = Z0/W0, 1/(W0*Z0)


def zpar(d, Q): return 1/(1/(Q*Z0) + 1j*(d - 1/d)/Z0)


def zser(d, Q): return Z0/Q + 1j*Z0*(d - 1/d)


def bobin(a, x, y, w, c=BK, dik=False):
    """Merkezi (x, y), boyu w olan bobin; dik=True ise düşey."""
    t = np.linspace(0, 1, 240); n = 4
    u = -w/2 + w*t; v = np.abs(np.sin(n*np.pi*t))*w*.17
    a.plot(*((x + v, y + u) if dik else (x + u, y + v)), color=c, lw=1.6)


def direnc(a, x, y, w, c=BK, dik=False):
    u = np.array([-.5, -.417, -.25, -.083, .083, .25, .417, .5])*w; v = np.array([0, 1, -1, 1, -1, 1, 0, 0])*w*.13
    v[-2] = -w*.13; v[-1] = 0
    a.plot(*((x + v, y + u) if dik else (x + u, y + v)), color=c, lw=1.6)


def kap(a, x, y, w, c=BK, dik=False):
    g, p = w*.09, w*.27
    for s in (-1, 1):
        if dik:
            a.plot([x, x], [y + s*w/2, y + s*g], color=c, lw=1.6); a.plot([x - p, x + p], [y + s*g]*2, color=c, lw=2)
        else:
            a.plot([x + s*w/2, x + s*g], [y, y], color=c, lw=1.6); a.plot([x + s*g]*2, [y - p, y + p], color=c, lw=2)


if __name__ == '__main__':
    # 1) rezonatörün üç görevi
    fig, a = canvas(9.2, 3.3, 100, 36.5)
    box(a, 50, 20, 26, 10, T('süperiletken\nrezonatör', 'superconducting\nresonator'), COB, 11.5)
    box(a, 13, 31, 22, 8, T('kübit', 'qubit')); box(a, 13, 9, 22, 8, T('gelen foton', 'incoming photon'))
    box(a, 87, 31, 22, 8, T('okuma hattı', 'readout line')); box(a, 87, 9, 22, 8, T('ikinci kübit', 'second qubit'))
    arr(a, (24, 31), (41, 31), (41, 25)); arr(a, (59, 25), (59, 31), (76, 31))
    arr(a, (59, 15), (59, 9), (76, 9)); arr(a, (24, 9), (41, 9), (41, 15))
    txt(a, 50, 34.5, T('durumu frekansa çevirir', 'turns state into frequency'), GR, 9.5)
    txt(a, 67.5, 5.5, T('kuantum yolu', 'quantum bus'), GR, 9.5); txt(a, 32.5, 5.5, T('algılayıcı', 'detector'), GR, 9.5)
    out(fig, 'r1-01-gorev')

    # 2) kayıpsız salınım ve sönüm
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.4, 3.8)); t = np.linspace(0, .4e-9, 500)
    a.plot(t*1e9, np.cos(W0*t), color=COB, lw=2, label=T('gerilim', 'voltage')); a.plot(t*1e9, np.sin(W0*t), color=ACC, lw=2, label=T('akım', 'current'))
    a.fill_between(t*1e9, np.cos(W0*t)**2, color=COB, alpha=.14, lw=0, label=T('C’deki enerji', 'energy in C'))
    a.set_ylim(-1.15, 1.75); a.set_yticks([-1, 0, 1]); a.legend(frameon=False, ncol=2, fontsize=9.5, loc='upper center')
    a.set_title(T('kayıpsız LC', 'lossless LC'), fontsize=11.5); a.set_ylabel(T('tepe değere oran', 'relative to peak'))
    t = np.linspace(0, 3e-9, 3000)
    for Q, c in ((10, ACC), (50, COB)):
        b.plot(t*1e9, np.exp(-W0*t/(2*Q))*np.cos(W0*t*np.sqrt(1 - 1/(4*Q*Q))), color=c, lw=1.1, alpha=.75)
        b.plot(t*1e9, np.exp(-W0*t/(2*Q)), color=c, lw=2, label=f'Q = {Q}')
    b.set_title(T('kayıplı LC', 'lossy LC'), fontsize=11.5); b.set_ylim(-1.15, 1.35); b.set_yticks([-1, 0, 1]); b.legend(frameon=False, fontsize=10, loc='upper right', ncol=2)
    for x in (a, b): x.set_xlabel(T('zaman (ns)', 'time (ns)')); x.axhline(0, color=GR, lw=.7); x.margins(x=0)
    fmt(a, b); out(fig, 'r1-01-salinim')

    # 3) paralel ve seri RLC: devre + |Z|
    fig, ax = plt.subplots(2, 2, figsize=(9.4, 6.4), height_ratios=[1, 1.5]); Q = 10; d = np.linspace(.7, 1.3, 1201)
    for x in ax[0]: x.axis('off'); x.set_aspect('equal'); x.set_xlim(0, 60); x.set_ylim(0, 27)
    p, s = ax[0]
    p.plot([5, 53], [22, 22], color=BK, lw=1.6); p.plot([5, 53], [4, 4], color=BK, lw=1.6)
    for x, f, n in ((23, direnc, 'R'), (38, bobin, 'L'), (53, kap, 'C')):
        p.plot([x, x], [4, 8], color=BK, lw=1.6); p.plot([x, x], [18, 22], color=BK, lw=1.6); f(p, x, 13, 10, BK, True); txt(p, x - 4.4, 13, n, fs=12)
    s.plot([5, 11], [22, 22], color=BK, lw=1.6); s.plot([5, 53, 53], [4, 4, 22], color=BK, lw=1.6)
    for x, f, n in ((16, direnc, 'R'), (31, bobin, 'L'), (46, kap, 'C')):
        f(s, x, 22, 10); txt(s, x, 15.8, n, fs=12)
    for u, v in ((21, 26), (36, 41), (51, 53)): s.plot([u, v], [22, 22], color=BK, lw=1.6)
    for x, n in ((p, T('paralel RLC', 'parallel RLC')), (s, T('seri RLC', 'series RLC'))):
        for y in (4, 22): x.add_patch(plt.Circle((4.2, y), .9, fc='none', ec=BK, lw=1.4))
        arr(x, (4, 13), (12, 13), c=COB); txt(x, 7, 16.2, r'$Z_{in}$', COB, 12); x.set_title(n, fontsize=12)
    for x, z, R in ((ax[1, 0], zpar(d, Q), Q*Z0), (ax[1, 1], zser(d, Q), Z0/Q)):
        x.plot(d, abs(z), color=COB, lw=2.2); x.plot([1], [R], 'o', color=ACC, ms=7); x.set_ylim(0); x.margins(x=0)
        x.set_xlabel(T('frekans / rezonans frekansı', 'frequency / resonant frequency')); x.set_ylabel(r'$|Z_{in}|$ (Ω)')
    ax[1, 0].annotate('R = 500 Ω', (1, 500), (1.09, 470), fontsize=10.5, color=BK, arrowprops=dict(arrowstyle='-', color=GR))
    ax[1, 1].annotate('R = 5 Ω', (1, 5), (.95, 13), fontsize=10.5, color=BK, arrowprops=dict(arrowstyle='-', color=GR))
    ax[1, 0].set_ylim(0, 540); fmt(*ax[1]); out(fig, 'r1-01-rlc')

    # 4) enerji dengesi ve reaktans (paralel, 1 mA tepe akım, Q = 100)
    Q, I = 100, 1e-3; d = np.linspace(.97, 1.03, 1201); Z = zpar(d, Q); V = I*abs(Z)
    We, Wm = C*V**2/4, V**2/(4*(d*W0)**2*L); P = V**2/(2*Q*Z0)
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.4, 3.9))
    a.plot(d, Wm*1e12, color=ACC, lw=2, label=T('L’de $W_m$', '$W_m$ in L')); a.plot(d, We*1e12, color=COB, lw=2, ls='--', label=T('C’de $W_e$', '$W_e$ in C'))
    a.plot(d, (Wm - We)*1e14, color=GR, lw=1.8, label=T('fark × 100', 'difference × 100')); a.set_ylabel(T('ortalama enerji (pJ)', 'average energy (pJ)')); a.set_ylim(-2, 5.6); a.legend(frameon=False, fontsize=9.5, loc='upper center', ncol=3, columnspacing=1, handlelength=1.5)
    b.plot(d, Z.real/1e3, color=COB, lw=2, label=T('gerçel kısım', 'real part')); b.plot(d, Z.imag/1e3, color=ACC, lw=2, label=T('sanal kısım', 'imaginary part'))
    b.set_ylabel(r'$Z_{in}$ (kΩ)'); b.set_ylim(-3, 6.4); b.legend(frameon=False, fontsize=9.5, loc='upper center', ncol=2)
    for x in (a, b): x.axhline(0, color=GR, lw=.7); x.set_xlabel(T('frekans / rezonans frekansı', 'frequency / resonant frequency')); x.margins(x=0); x.set_xticks([.97, .98, .99, 1, 1.01, 1.02, 1.03])
    fmt(a, b); out(fig, 'r1-01-enerji')
    Zp = (P + 2j*d*W0*(Wm - We))/(.5*I*I); print('en büyük fark', abs(Zp - Z).max())
