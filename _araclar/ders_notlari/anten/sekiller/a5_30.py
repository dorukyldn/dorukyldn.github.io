"""A5-30 şekilleri: C, H ve halka yamaların gerilimi; küçültme yöntemlerinin bant ve verim bedeli (hepsi 1 GHz)."""
from ortak import *
from oyuk import *
from a5_29 import harita, Ym, daire


def yarik(tip, l=.03, w=.01, LL=.06, WW=.04, d=.0019, er=2.33, h=.00159, kisa=False):
    dl = Ym.dLb(er, WW, h); L, W = LL + 2*dl, WW + 2*dl; X, Y = izgara(L, W, d); M = np.ones(X.shape, bool); s = abs(X) < w/2
    if tip: M &= ~(s & dict(C=Y > WW/2 - l, H=abs(Y) > WW/2 - l, R=abs(Y) < l/2)[tip])
    K = np.zeros(M.shape, bool)
    if kisa: M &= X > -1e-9; K = M & (X < .6*d)
    k, V = coz(M, K, d, 1); f = k[0]*C0/2/np.pi/np.sqrt(Ym.ee(er, WW, h)); return X, Y, M, K, V[0], f, isi(M, V[0], X, Y, d, f, h, er, .001)


def olcekli(X, Y, M, V, f, er, F=1e9, h=.00318):
    """Aynı biçimi F'de rezonansa getirir → (alan cm², band %, verim)."""
    s = f/F; d = (X[0, 1] - X[0, 0])*s; I = isi(M, V, X*s, Y*s, d, F, h, er, .001); return M.sum()*d*d*1e4, 100*I['bant'], 100*I['eta'], I['dik']


if __name__ == '__main__':
    fig, ax = plt.subplots(1, 4, figsize=(11, 2.9)); S = {}
    for a, t, l, w, n in zip(ax, ('', 'C', 'H', 'R'), (0, .03, .015, .01), (0, .01, .01, .03), (T('yarıksız', 'no slot'), 'C', 'H', T('halka', 'ring'))):
        r = yarik(t, l, w); print(n, r[5]/1e9, {q: round(float(r[6][q]), 4) for q in ('D', 'eta', 'bant')}); harita(a, *r[:3], r[4]); a.set_title(n, fontsize=12); a.text(0, -.0275, dec(round(r[5]/1e9, 2)) + ' GHz', ha='center', fontsize=11); S[n] = olcekli(r[0], r[1], r[2], r[4], r[5], 2.33)
    print('C derinlik', [(l, round(yarik('C', l)[5]/1e9, 3), round(yarik('C', l)[6]['eta'], 2)) for l in (.01, .02, .03)], 'halka enine', yarik('R', .03, .01)[5]/1e9)
    out(fig, 'a5-30-yarik'); L = [(T('yarıksız', 'no slot'), S[T('yarıksız', 'no slot')], BK), ('C', S['C'], ACC), ('H', S['H'], ACC)]
    r = yarik('', kisa=True, d=.0019); L.append((T('kısa devre', 'shorted'), olcekli(r[0], r[1], r[2], r[4], r[5], 2.33), COB)); r = yarik('C', .02, .01, kisa=True); L.append((T('L: yarık + kısa', 'L: slot + short'), olcekli(r[0], r[1], r[2], r[4], r[5], 2.33), COB)); print('L f', r[5]/1e9)
    r = yarik('', er=9.8); L.append(('εᵣ = ' + dec(9.8), olcekli(r[0], r[1], r[2], r[4], r[5], 9.8), GR)); r = daire('ceyrek'); L.append((T('90° dilim', '90° sector'), olcekli(r[0], r[1], r[2], r[4], r[5], 2.33), COB)); r = yarik('', er=1., kisa=True); q = olcekli(r[0], r[1], r[2], r[4], r[5], 1.); L.append((T('kısa devre, hava', 'shorted, air'), q, COB))
    fig, a = plt.subplots(figsize=(7.6, 4))
    for n, q, c in L: print(n, [round(float(x), 2) for x in q]); a.plot(q[0], q[1], 'o', color=c, ms=8); a.annotate(n, (q[0], q[1]), xytext=(9, dict(H=4).get(n, 9 if n.startswith('L') else -4)), textcoords='offset points', fontsize=10, color=c)
    a.set_xlabel(T('1 GHz için yama alanı (cm²)', 'patch area for 1 GHz (cm²)')); a.set_ylabel(T('band, VSWR < 2 (%)', 'bandwidth, VSWR < 2 (%)')); a.set_ylim(0, None); a.set_xlim(0, None); fmt(a); out(fig, 'a5-30-bedel')
    for pin in (50, 80):  # kenarında tek pim olan daire
        ae = .03 + .00159/np.sqrt(2.33); d = 2*ae/pin; X, Y = izgara(2*ae + 2*d, 2*ae + 2*d, d); M = X**2 + Y**2 <= ae**2; K = np.zeros(M.shape, bool); i = np.argmin((X + .03)**2 + Y**2 + 1e9*~M); K.ravel()[i] = True
        if M.sum() > 5200: continue
        k, V = coz(M, K, d, 1); print('tek pim daire f/f_daire', k[0]*ae/1.84118, '1/π', 1/np.pi, 'pim yarıçapı mm', .2*d*1e3)
