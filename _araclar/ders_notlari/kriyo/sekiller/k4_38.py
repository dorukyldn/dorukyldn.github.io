"""K4-38 şekilleri: MOS kapasitörünün üç kipi ve ideal alçak frekans C-V eğrisi."""
from k4_37 import *
eoxs = 3.9*8.854e-12


def cv(NA, tox, T, ps, hf=False):
    """Boltzmann, tam iyonlaşma: VG-VFB (V), C (F/m²), Cs."""
    b = q/(k*T); f = pF(NA, T); u = b*ps; A = np.sqrt(2*q*NA*1e6*eS/b); mn = np.exp(np.clip(u - 2*b*f, -700, 600)); F2 = np.exp(np.clip(-u, -700, 600)) + u - 1 + mn - np.exp(-2*b*f)*(u + 1); F2 = np.maximum(F2, 1e-14); Q = -np.sign(ps)*A*np.sqrt(F2); d = 1 - np.exp(np.clip(-u, -700, 600)) + mn
    if hf: g2 = np.maximum(np.exp(np.clip(-u, -700, 600)) + u - 1, 1e-14); us = 2*b*f + np.log(max(4*b*f, 1.1)); u2 = np.minimum(u, us); g2 = np.exp(np.clip(-u2, -700, 600)) + u2 - 1; Cs = A*b*np.abs(1 - np.exp(np.clip(-u2, -700, 600)))/(2*np.sqrt(np.maximum(g2, 1e-14)))
    else: Cs = A*b*np.abs(d)/(2*np.sqrt(F2))
    cox = eoxs/tox; return ps - Q/cox, 1/(1/cox + 1/Cs), Cs


def tara(NA, T, a=-.35, son=None): f = pF(NA, T); s = 2*f + 12*k*T/q + .02; x = np.concatenate((np.linspace(-12*k*T/q - .02, 1.5*f, 4000), np.linspace(1.5*f, s, 6000)[1:])); return x[np.abs(x) > 1e-5]


if __name__ == '__main__':
    ps = tara(1e17, 300); cox = eoxs/5e-9; fig, a = plt.subplots(figsize=(8.2, 4.3)); v, c, _ = cv(1e17, 5e-9, 300, ps); vh, ch, _ = cv(1e17, 5e-9, 300, ps, True); a.plot(v, c/cox, color=COB, lw=2.5, label=T('alçak frekans', 'low frequency')); a.plot(v, ch/cox, color=ACC, lw=2.2, ls='--', label=T('yüksek frekans', 'high frequency')); a.axhline(1, color=GR, lw=1, ls=':'); a.set_xlim(-2, 2.6); a.set_ylim(0, 1.15); f = pF(1e17, 300); vt = 2*f + np.sqrt(4*eS*q*1e23*f)/cox; i = c.argmin(); cfb = np.interp(0, v, c)/cox; print('Cox', cox*1e3, 'vt', vt, 'CFB', cfb, 'Cmin', c[i]/cox, '@', v[i], 'HF min', ch[-1]/cox, 'Wm nm', np.sqrt(4*eS*f/(q*1e23))*1e9, 'C(2.5)', np.interp(2.5, v, c)/cox, 'C(-2)', np.interp(-2, v, c)/cox)
    dot(a, 0, cfb); a.text(.12, cfb + .02, '$C_{FB}$', fontsize=11); a.axvline(vt, color=GR, lw=1, ls=':'); a.text(vt + .05, .06, '$V_T$', fontsize=11)
    for x, s in ((-1.2, T('birikim', 'accumulation')), (.45, T('tükenim', 'depletion')), (1.95, T('evirtim', 'inversion'))): a.text(x, 1.06, s, ha='center', fontsize=10.5)
    a.set_xlabel('$V_G-V_{FB}$ (V)'); a.set_ylabel('$C/C_{ox}$'); a.legend(frameon=False, loc='lower left'); fmt(a); out(fig, 'k4-38-cv')
    fig, a = canvas(9.6, 3.9, 108, 44)
    for j, (nm, vv) in enumerate(((T('Birikim', 'Accumulation'), '$V_G<V_{FB}$'), (T('Tükenim', 'Depletion'), '$V_{FB}<V_G<V_T$'), (T('Evirtim', 'Inversion'), '$V_G>V_T$'))):
        x0 = 4 + 35*j; a.add_patch(plt.Rectangle((x0, 32), 30, 4, fc='none', ec=BK, lw=1.4)); a.add_patch(plt.Rectangle((x0, 28), 30, 4, fc='#8884', ec=BK, lw=1.2)); a.add_patch(plt.Rectangle((x0, 6), 30, 22, fc='none', ec=BK, lw=1.4)); txt(a, x0 + 15, 41, nm, fs=12); txt(a, x0 + 15, 2.5, vv, fs=10.5); g = '−' if j == 0 else '+'
        for m in range(6): txt(a, x0 + 3 + 4.8*m, 34, g, fs=11)
        if j == 0:
            for m in range(6): txt(a, x0 + 3 + 4.8*m, 26, '+', ACC, 13)
        else:
            d = 15 if j == 1 else 22
            a.plot([x0, x0 + 30], [28 - d + 3]*2, color=GR, lw=1.3, ls='--')
            for m in range(5):
                for r in range(2 + (j == 2)): txt(a, x0 + 4 + 5.4*m, 23 - 4.6*r - (1. if j == 2 else 0), '⊖', GR, 11)
            if j == 2:
                for m in range(6): txt(a, x0 + 3 + 4.8*m, 26.2, '−', COB, 14)
    out(fig, 'k4-38-kipler')
