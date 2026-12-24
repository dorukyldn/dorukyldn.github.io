"""T8-54 şekilleri: deri derinliği ve hat direnci; mikroşeritte endüktans ve sığa."""
from t8_53 import *
ROM = dict(Au=2.44e-8, Cu=1.72e-8, Al=2.82e-8)
MU0 = 4e-7*np.pi


def deri(f, r=2.44e-8):
    """deri derinliği (m)"""
    return np.sqrt(r/np.pi/f/MU0)


def rhat(f, W, t, r=2.44e-8):
    """birim boy direnci (Ω/m): akım çepeçevre deri derinliğinde; ince filmde DC'ye yaklaşır"""
    d = deri(f, r); ic = np.maximum(W - 2*d, 0)*np.maximum(t - 2*d, 0); return r/(W*t - ic)


if __name__ == '__main__':
    f = np.logspace(8, 11, 200); fig, a = plt.subplots(figsize=(7.8, 3.8))
    for t, c in ((1, ACC), (3, COB), (6, MOR)): a.semilogx(f/1e9, rhat(f, 20e-6, t*1e-6)*1e-3, color=c, lw=2.3, label=f'{t} µm'); print(t, [(F, rhat(F*1e9, 20e-6, t*1e-6)*1e-3) for F in (.1, 1, 5, 10, 30, 100)])
    a.legend(frameon=False, title=T('metal kalınlığı', 'metal thickness')); a.set_ylim(0, 3); a.set_xlabel(T('frekans (GHz)', 'frequency (GHz)')); a.set_ylabel(T('direnç (Ω/mm)', 'resistance (Ω/mm)')); fmt(a); a.set_xticks([.1, 1, 10, 100]); a.set_xticklabels([dec(.1), '1', '10', '100']); out(fig, 't8-54-deri')
    for F in (1, 5, 10, 30, 100): print(F, 'deri um', {k: round(deri(F*1e9, r)*1e6, 2) for k, r in ROM.items()})
    u = np.logspace(-1, 1, 100); Z = np.array([mikro(q, 1, 12.9) for q in u]); L = Z[:, 0]*np.sqrt(Z[:, 1])/3e8; C = np.sqrt(Z[:, 1])/3e8/Z[:, 0]; fig, ax = plt.subplots(1, 2, figsize=(9.8, 3.6)); ax[0].semilogx(u, L*1e6, color=ACC, lw=2.3); ax[1].semilogx(u, C*1e9, color=COB, lw=2.3)
    ax[0].set_title(T('endüktans (nH/mm)', 'inductance (nH/mm)'), fontsize=11); ax[1].set_title(T('sığa (pF/mm)', 'capacitance (pF/mm)'), fontsize=11)
    for a in ax: a.set_xlabel(T('en / yükseklik', 'width / height')); a.set_ylim(0); fmt(a); a.set_xticks([.1, 1, 10]); a.set_xticklabels([dec(.1), '1', '10'])
    out(fig, 't8-54-hat')
    for w in (10, 73, 300): z, e = mikro(w, 100, 12.9); print('W', w, 'Z', z, 'e', e, 'nH/mm', z*np.sqrt(e)/3e8*1e6, 'pF/mm', np.sqrt(e)/3e8/z*1e9)
    z, e = mikro(73, 100, 12.9)
    for F in (5, 10, 30): R = rhat(F*1e9, 73e-6, 3e-6); print(F, 'kayip dB/mm', 8.686*R/2/z*1e-3, 'dB/lambda', 8.686*R/2/z*3e8/F/1e9/np.sqrt(e))
