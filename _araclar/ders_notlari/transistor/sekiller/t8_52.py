"""T8-52 şekilleri: Smith abağında hat eklemek; uyumsuzluk kaybı."""
from t8_51 import *


def abak(a, y=False):
    """Smith abağı ızgarası."""
    t = np.linspace(0, 2*np.pi, 300)
    a.plot(np.cos(t), np.sin(t), color=BK, lw=1.4); a.plot([-1, 1], [0, 0], color=GR, lw=.9)
    x = np.r_[-np.logspace(2.5, -2.5, 200), 0, np.logspace(-2.5, 2.5, 200)]; r = np.r_[0, np.logspace(-3, 3, 300)]
    for s in ((1, -1) if y else (1,)):
        for q in (.2, .5, 1, 2, 5):
            g = (q + 1j*x - 1)/(q + 1j*x + 1)*s; a.plot(g.real, g.imag, color=GR, lw=.7, alpha=.75 if s == 1 else .35)
            for u in (1, -1): g = (r + 1j*u*q - 1)/(r + 1j*u*q + 1)*s; a.plot(g.real, g.imag, color=GR, lw=.7, alpha=.75 if s == 1 else .35)
    a.set_aspect('equal'); a.axis('off'); a.set_xlim(-1.08, 1.08); a.set_ylim(-1.08, 1.08)


G = lambda z: (z - 1)/(z + 1)
if __name__ == '__main__':
    fig, a = plt.subplots(figsize=(5.6, 5.6)); abak(a); g = G(.2 + .6j); p = g*np.exp(-1j*np.linspace(0, 1.2*np.pi, 100)); a.plot(p.real, p.imag, color=ACC, lw=2.6)
    for q, t, d in ((p[0], 'A', (-.1, .06)), (p[-1], 'B', (-.02, -.13))): a.plot(q.real, q.imag, 'o', color=BK, ms=8); txt(a, q.real + d[0], q.imag + d[1], t, BK, 14)
    g2 = p[-1]; print('A', abs(g), np.degrees(np.angle(g)), 'B', np.degrees(np.angle(g2)), 'z', (1 + g2)/(1 - g2), 'donus', 1.2*180); out(fig, 't8-52-abak')
    m = np.linspace(0, .95, 100); fig, a = plt.subplots(figsize=(7.8, 3.6)); a.plot(m, -10*np.log10(1 - m*m), color=COB, lw=2.4); a.set_ylim(0, 8); a.set_xlabel(T('yansıma katsayısı |Γ|', 'reflection coefficient |Γ|')); a.set_ylabel(T('uyumsuzluk kaybı (dB)', 'mismatch loss (dB)')); fmt(a); out(fig, 't8-52-kayip')
    for q in (.1, .2, .33, .5, .7, .9): print(q, 'RL', -20*np.log10(q), 'VSWR', (1 + q)/(1 - q), 'kayip', -10*np.log10(1 - q*q))
