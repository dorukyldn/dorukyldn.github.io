"""K2-09 şekilleri: çalışma noktası ve kırpılma, MOS yapısında bant bükülmesi, C–V eğrisi."""
from k2_08 import *
e0 = 8.854e-12; eS, eO = 11.7*e0, 3.9*e0


def qs(psi, NA, T=300, ni=1e10, eleman=True):
    """Yüzey potansiyeli psi (V) için yarı iletken yükünün büyüklüğü (C/m2), p tipi; işaret psi ile ters."""
    vt = k*T/q; p0 = NA*1e6; n0 = (ni*1e6)**2/p0; u = psi/vt; F = np.exp(-u) + u - 1
    if eleman: F = F + n0/p0*(np.exp(u) - u - 1)
    return np.sign(psi)*np.sqrt(2*eS*q*p0*vt*np.maximum(F, 0))


def cv(NA=1e16, tox=10e-9, T=300, ni=1e10):
    """(Vg-VFB, C_düşük, C_yüksek, C_derin)/Cox."""
    cox = eO/tox; s = np.linspace(-.35, .95, 6001); Q = qs(s, NA, T, ni); cs = np.gradient(Q, s); vg = s + Q/cox; lf = 1/(1 + cox/cs); Qd = qs(s, NA, T, ni, False); cd = np.gradient(Qd, s); hf = 1/(1 + cox/cd); pf = k*T/q*np.log(NA/ni); lim = 1/(1 + cox/np.interp(2*pf, s, cd)); hf = np.where(s > 2*pf, lim, hf); s2 = np.linspace(-.35, 4, 6001); q2 = qs(s2, NA, T, ni, False); return vg, lf, hf, s2 + q2/cox, 1/(1 + cox/np.gradient(q2, s2)), lim


if __name__ == '__main__':
    # 1) çalışma noktası
    fig, ax = plt.subplots(1, 2, figsize=(9.8, 4), gridspec_kw=dict(width_ratios=[1.15, 1])); a = ax[0]; v = np.linspace(0, 1.8, 400); R = 4000.; VDD = 1.8
    for vg in (.6, .8, 1., 1.2): a.plot(v, ids(vg, v)*1e6, color=GR, lw=1.3); a.text(1.82, ids(vg, 1.8)*1e6, dec(vg) + ' V', color=GR, fontsize=9.5, va='center')
    a.plot(v, (VDD - v)/R*1e6, color=BK, lw=1.4, ls='--'); def_ = lambda vg: v[np.argmin(abs(ids(vg, v) - (VDD - v)/R))]
    for vg, c in ((.9, ACC), (.5, COB)): x = def_(vg); a.plot([x], [(VDD - x)/R*1e6], 'o', color=c, ms=8)
    a.set_ylim(0, 450); a.set_xlabel('$V_{DS}$ (V)'); a.set_ylabel(r'$I_D$ (µA)'); fmt(a); a = ax[1]; t = np.linspace(0, 2, 500)
    for vg, c, l in ((.9, ACC, T('iyi seçilmiş nokta', 'well-chosen point')), (.5, COB, T('kesime yakın nokta', 'point near cutoff'))): a.plot(t, [def_(vg + .15*np.sin(2*np.pi*x)) for x in t], color=c, lw=2, label=l)
    a.set_ylim(.4, 2.25); a.set_xlabel(T('zaman (periyot)', 'time (periods)')); a.set_ylabel(T('çıkış gerilimi (V)', 'output voltage (V)')); a.legend(frameon=False, fontsize=10, loc='upper right'); fmt(a); out(fig, 'k2-09-nokta')
    # 2) bantlar
    fig, ax = plt.subplots(1, 4, figsize=(10.4, 3.9), sharey=True); x = np.linspace(0, 1, 300); pf = .35
    for a, s, w, l in zip(ax, (-.18, 0, .35, .7), (.18, 1, .55, .78), (T('birikim\n$V_G<0$', 'accumulation\n$V_G<0$'), T('düz bant', 'flat band'), T('tükenim', 'depletion'), T('evirtim eşiği', 'onset of inversion'))):
        b = -s*np.clip(1 - x/w, 0, None)**2 if s else 0*x; Ei = pf
        for y0, c, st in ((pf + .56, ACC, '-'), (pf, GR, ':'), (pf - .56, COB, '-')): a.plot(x, y0 + b, color=c, lw=2 if st == '-' else 1.4, ls=st)
        a.axhline(0, color=BK, lw=1.2, ls='--'); a.set_title(l, fontsize=11); a.set_xticks([]); a.set_xlabel(T('derinlik', 'depth')); [a.spines[z].set_visible(False) for z in ('top', 'right')]
    ax[0].set_yticks([pf + .56, pf, 0, pf - .56]); ax[0].set_yticklabels(['$E_C$', '$E_i$', '$E_F$', '$E_V$']); ax[0].set_xlim(0, 1); out(fig, 'k2-09-bant')
    # 3) C-V
    vg, lf, hf, v2, dd, lim = cv(); fig, a = plt.subplots(figsize=(8.4, 4.1)); a.plot(vg, lf, color=ACC, lw=2.4, label=T('düşük frekans, ya da kaynak/savak varken', 'low frequency, or with source/drain')); a.plot(vg, hf, color=COB, lw=2, label=T('yüksek frekans, yalnız kapasitör', 'high frequency, capacitor only')); m = v2 > np.interp(.0, v2, v2); m = v2 > .95; a.plot(v2[m], dd[m], color=GR, lw=1.8, ls='--', label=T('derin tükenim (elektron gelemezse)', 'deep depletion (no electrons arrive)'))
    a.set_xlim(-2, 3); a.set_ylim(0, 1.32); a.set_xlabel('$V_G - V_{FB}$ (V)'); a.set_ylabel('$C/C_{ox}$'); a.legend(frameon=False, fontsize=10, loc='upper center', ncol=1); fmt(a); out(fig, 'k2-09-cv'); print('Cmin/Cox', lim, lf.min(), 'Cox fF/um2', eO/10e-9*1e3, eO/2e-9*1e3)
    print('Wm', np.sqrt(4*eS*k*300/q*np.log(1e6)/(q*1e22))*1e6)
