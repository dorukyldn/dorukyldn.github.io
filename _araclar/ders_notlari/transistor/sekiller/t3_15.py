"""T3-15 şekilleri: MESFET kesiti ve fakirleşme biçimi, akım-gerilim eğrileri, iki kuramın farkı."""
from t2_14 import *

H, ND, VBI, EPS, MU, VS = 200e-7, 1.4e17, .8, 12.9*8.854e-14, 4500., 1e7
VPO = q0*ND*H**2/2/EPS if q0 > 1e-20 else 0


def wd(V):
    """Kapı altındaki fakirleşme (cm); V kapı ile kanal arası toplam ters gerilim."""
    return H*np.sqrt(np.clip(np.asarray(V, float), 0, None)/VPO)


def gca(Vg, Vd, L=1e-4, W=1e-2):
    """Uzun kanal (dereceli kanal) akımı, A; doymada sabit."""
    vs = np.minimum(Vd, max(VPO - VBI + Vg, 0)); G = q0*ND*MU*W*H/L; f = lambda u: u - 2/3*u**1.5/VPO**.5
    return G*(f(vs + VBI - Vg) - f(VBI - Vg)) if Vg > VBI - VPO else 0*np.asarray(Vd, float)


def kanal(Vg, Vd, L=1e-4, W=1e-2):
    """Hız doymalı kanal: v = µE/(1+µE/vs); akım (A) en büyük değerinde doyar."""
    u = np.linspace(0, max(Vd, 1e-6), 600); G = q0*ND*MU*W*H/L; f = lambda u: u - 2/3*u**1.5/VPO**.5; I = G*(f(u + VBI - Vg) - f(VBI - Vg))/(1 + MU*u/VS/L); return float(np.maximum.accumulate(np.where(u + VBI - Vg < VPO, I, 0))[-1])


if __name__ == '__main__':
    print('VPO', VPO, 'Vt', VBI - VPO, 'w0 nm', wd(VBI)*1e7); fig, ax = plt.subplots(1, 2, figsize=(9.6, 3.9))
    for a, Vd, Vg, l in ((ax[0], .1, -1, T('küçük $V_{DS}$', 'small $V_{DS}$')), (ax[1], VPO - VBI - 1, -1, T('doyma başlangıcı', 'onset of saturation'))):
        L = 1.; Vx = np.linspace(0, Vd, 400); f = lambda u: u - 2/3*u**1.5/VPO**.5; x = (f(Vx + VBI - Vg) - f(VBI - Vg)); x = x/x[-1]; w = wd(Vx + VBI - Vg)*1e7; a.fill_between([-.6, 1.6], -200, 0, color=COB, alpha=.25, lw=0); a.fill_between([-.6, 1.6], -290, -200, color=GR, alpha=.18, lw=0); th = np.linspace(0, np.pi/2, 30); X = np.r_[-w[0]/500*np.cos(th), x, 1 + w[-1]/500*np.sin(th)]; Y = np.r_[-w[0]*np.sin(th), -w, -w[-1]*np.cos(th)]; a.fill_between(X, Y, 0, color='#ffffff', lw=0); a.fill_between(X, Y, 0, color=ACC, alpha=.22, lw=0); a.plot(X, Y, color=ACC, lw=1.8)
        for x0, x1, c, n in ((-.6, -.42, BK, 'S'), (0, 1, GR, 'G'), (1.42, 1.6, BK, 'D')): a.fill_between([x0, x1], 0, 34, color=c, lw=0); a.text((x0 + x1)/2, 44, n, ha='center', color=BK, fontsize=12)
        a.text(.5, -max(w[200]/2, 40), T('fakirleşmiş', 'depleted'), ha='center', va='center', color=ACC, fontsize=10.5); a.text(-.55, -178, T('n kanalı', 'n channel'), color=COB, fontsize=10.5); a.text(.5, -252, T('yarı yalıtkan taban', 'semi-insulating substrate'), ha='center', color=GR, fontsize=10.5); a.set_title(l, fontsize=11.5); a.set_xlim(-.6, 1.6); a.set_ylim(-290, 75); a.axis('off')
    out(fig, 't3-15-kesit'); fig, ax = plt.subplots(1, 2, figsize=(9.6, 4)); V = np.linspace(0, 5, 160)
    for Vg, c in zip((0, -1, -2), (COB, MOR, ACC)): ax[0].plot(V, [10*1e3*kanal(Vg, v) for v in V], color=c, lw=2.2); y = 1e4*kanal(Vg, 5.); ax[0].text(4.95, y + 7, f'$V_{{GS}}$ = {dec(Vg)} V'.replace('-', '−'), color=c, ha='right', fontsize=10.5); print(Vg, 'mA/mm', y, 'uzun kuram', float(gca(Vg, 5.))*1e4)
    g = np.linspace(-3.4, .2, 100); I = np.array([1e4*kanal(z, 5.) for z in g]); gm = np.gradient(I, g); ax[1].plot(g, I, color=COB, lw=2.3); b = ax[1].twinx(); b.plot(g, gm, color=ACC, lw=2.3); b.set_ylim(0, 140); b.set_ylabel('$g_m$ (mS/mm)', color=ACC); ax[1].text(-1.9, 110, '$I_D$', color=COB); b.text(-1.0, 72, '$g_m$', color=ACC); print('gm', gm[::15])
    ax[0].set_xlabel('$V_{DS}$ (V)'); ax[1].set_xlabel('$V_{GS}$ (V)'); [z.set_ylabel('$I_D$ (mA/mm)') for z in ax]; ax[0].set_ylim(0, 290); ax[1].set_ylim(0, 290); fmt(*ax); b.spines['top'].set_visible(False); out(fig, 't3-15-egri')
    Ls = np.logspace(-1, 1.7, 40); fig, a = plt.subplots(figsize=(7.4, 4)); a.plot(Ls, [1e4*float(gca(0, 9., l*1e-4)) for l in Ls], color=GR, lw=2, ls='--', label=T('sabit hareketlilik', 'constant mobility')); y = [1e4*kanal(0, 9., l*1e-4) for l in Ls]; a.plot(Ls, y, color=COB, lw=2.4, label=T('hız doyması ile', 'with velocity saturation')); a.axhline(1e1*1e3*q0*ND*VS*(H - float(wd(VBI)))*1e-2, color=ACC, lw=1.4, ls=':'); a.text(12, 1.12e4*q0*ND*VS*(H - float(wd(VBI)))*1e-2, T('hız sınırı', 'velocity limit'), color=ACC); a.set_xscale('log'); a.set_yscale('log'); a.set_ylim(10, 2e4); a.legend(frameon=False); a.set_xlabel(T('kapı boyu (µm)', 'gate length (µm)')); a.set_ylabel(T('doyma akımı (mA/mm)', 'saturation current (mA/mm)')); fmt(a); out(fig, 't3-15-boy')
    for l in (.25, .5, 1, 5, 20): print(l, float(gca(0, 9., l*1e-4))*1e4, kanal(0, 9., l*1e-4)*1e4)
    print('sinir', 1e4*q0*ND*VS*(H - float(wd(VBI)))*1e-2, 'aciklik 20um nm', kanal(0, 9., 20e-4)/(q0*ND*VS*1e-2)*1e7)
