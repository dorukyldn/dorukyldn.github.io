"""A5-34 şekilleri: dallı kuplörün frekans yanıtı (genlik, faz, eksen oranı) ve neredeyse kare yamada tek beslemeyle dairesel polarizasyon."""
from ortak import *
from a5_33 import eksen
from a4_25 import smith


def kuplor(x, Z0=50., dal=1):
    """İki kollu (dal=1) ya da üç kollu (dal=2 kesim) dallı kuplör; x = f/f0. → S11, S21 (düz), S31 (bağlaşık), S41 (yalıtık). Tek-çift kip."""
    t = np.pi/2*x; s2 = np.sqrt(2)
    if dal == 1: seri, kol = [Z0/s2], [Z0, Z0]
    else: seri, kol = [Z0/s2]*2, [Z0*(1 + s2), Z0/s2, Z0*(1 + s2)]
    r = []
    for e in (1, -1):
        M = np.eye(2, dtype=complex)
        for i, zk in enumerate(kol):
            y = 1j*np.tan(t/2)/zk if e == 1 else -1j/np.tan(t/2)/zk; M = M@np.array([[1, 0], [y, 1]])
            if i < len(seri): z = seri[i]; M = M@np.array([[np.cos(t), 1j*z*np.sin(t)], [1j*np.sin(t)/z, np.cos(t)]])
        A, B, C, D = M.ravel(); n = A + B/Z0 + C*Z0 + D; r.append(((A + B/Z0 - C*Z0 - D)/n, 2/n))
    (ge, te), (go, to) = r; return (ge + go)/2, (te + to)/2, (te - to)/2, (ge - go)/2


def kip(f, fr, Q): return 1/(1 + 1j*Q*(f/fr - fr/f))


def tek(f, f1, f2, Q):
    """Köşegen besleme: iki dik kip seri bağlı. → toplam (birim R), eksen oranı."""
    a, b = kip(f, f1, Q), kip(f, f2, Q); r = b/a; return a + b, eksen(20*np.log10(abs(r)), np.degrees(np.angle(r)))


if __name__ == '__main__':
    x = np.linspace(.7, 1.3, 1201); R = {}
    for d in (1, 2):
        S = np.array([kuplor(q, dal=d) for q in x]); a = 20*np.log10(abs(S[:, 1]/S[:, 2])); p = np.degrees(np.angle(S[:, 1]/S[:, 2])); ar = eksen(a, p); R[d] = ar; m = abs(x - 1) < 1e-6; print(d, 'merkez', abs(S[m]).round(3), a[m], p[m]); g = x[(ar < 3)]; print('AR<3', g.min(), g.max(), 'AR<1', x[ar < 1].min(), x[ar < 1].max(), 'S11<-15', x[20*np.log10(abs(S[:, 0]) + 1e-9) < -15][[0, -1]], 'S41', x[20*np.log10(abs(S[:, 3]) + 1e-9) < -15][[0, -1]]); i = np.argmin(abs(x - .9)); print('0.9: a,p,ar', a[i], p[i], ar[i], abs(S[i]))
    Q = 60.; f = np.linspace(.96, 1.04, 8001); fig, ax = plt.subplots(1, 2, figsize=(10.4, 4.1)); a = ax[0]; smith(a)
    for k, c in ((.6, GR), (1., COB), (1.8, ACC)):
        o = k/Q; z, ar = tek(f, 1 - o/2, 1 + o/2, Q); R0 = 1/abs(z[np.argmin(abs(ar))]).real; g = (z*R0 - 1)/(z*R0 + 1); a.plot(g.real, g.imag, color=c, lw=2.2, label=f'{fmt_(k)}/Q' if 0 else str(k).replace('.', ',' if LANG == 'tr' else '.') + ' / Q'); v = (1 + abs(g))/(1 - abs(g)); b2 = f[v < 2]; ar3 = f[ar < 3]; print('k', k, 'min AR', ar.min(), 'VSWR bant·Q', (b2.max() - b2.min())*Q, 'AR bant·Q', (ar3.max() - ar3.min())*Q if len(ar3) else 0, 'zmax', abs(z).max()); ax[1].plot((f - 1)*Q, ar, color=c, lw=2.3)
    a.legend(frameon=False, fontsize=10, loc='upper left', bbox_to_anchor=(-.28, 1.1), title=T('frekans farkı', 'frequency split'), title_fontsize=10); b = ax[1]; b.set_ylim(0, 12); b.set_xlim(-1.5, 1.5); b.axhline(3, color=GR, lw=1, ls='--'); b.set_xlabel(T('Q · (f/f₀ − 1)', 'Q · (f/f₀ − 1)')); b.set_ylabel(T('eksen oranı (dB)', 'axial ratio (dB)')); fmt(b); fig.subplots_adjust(wspace=.25); out(fig, 'a5-34-tek')
    fig, b = plt.subplots(figsize=(6.4, 3.5)); b.plot(x, R[1], color=COB, lw=2.4, label=T('iki kol', 'two branches')); b.plot(x, R[2], color=ACC, lw=2.4, label=T('üç kol', 'three branches')); b.axhline(3, color=GR, lw=1, ls='--'); b.set_ylim(0, 8); b.set_xlabel('f / f₀'); b.set_ylabel(T('eksen oranı (dB)', 'axial ratio (dB)')); b.legend(frameon=False, fontsize=10); fmt(b); out(fig, 'a5-34-kuplor')
