"""A7-49 şekilleri: oluklu yüzeyin tepkinliği ve oluklu/düz horn örüntüsü; sırtlı kılavuzun tek kip bandı ve sabit ağızda frekansa göre yönlülük."""
from ortak import *
from horn import *

def sirt(nx, ny, sx, g):
    """Çift sırtlı kılavuz (b = 0,45a, sırt genişliği sx·a, aralık g·b): TE kesim dalga sayıları, sonlu fark, çeyrek kesit."""
    N = -np.ones((ny, nx), int); k = 0
    for j in range(ny):
        for i in range(nx):
            if i < sx*nx and j >= g*ny: continue
            N[j, i] = k; k += 1
    hx, hy, o = .5/nx, .225/ny, []
    for tek in (1, 0):
        M = np.zeros((k, k))
        for j in range(ny):
            for i in range(nx):
                p = N[j, i]
                if p < 0: continue
                for dj, di, h in ((0, 1, hx), (1, 0, hy)):
                    if j + dj < ny and i + di < nx and N[j + dj, i + di] >= 0: q = N[j + dj, i + di]; w = 1/h/h; M[p, p] += w; M[q, q] += w; M[p, q] -= w; M[q, p] -= w
                if i == 0 and tek: M[p, p] += 2/hx/hx
        v = np.linalg.eigvalsh(M); o.append(np.sqrt(v[v > 1e-6])[:2]/np.pi)
    return o[0][0], min(o[0][1], o[1][0])

if __name__ == '__main__':
    fig, ax = plt.subplots(1, 2, figsize=(10.4, 3.8)); a, b = ax; x = np.linspace(.4, 2.2, 900); y = np.tan(np.pi/2*x); y[abs(y) > 30] = np.nan; a.axvspan(1, 2, color=COB, alpha=.12, lw=0); a.plot(x, y, color=COB, lw=2.4); a.axhline(0, color=GR, lw=1); a.set_ylim(-6, 6); a.set_xlim(.4, 2.2); a.text(1.5, 4.8, T('sığal: E düzlemi alanı\nkenarda söner', 'capacitive: E-plane field\nvanishes at the wall'), ha='center', va='center', fontsize=9.5); a.text(.66, -4.2, T('endüktif:\nkullanılmaz', 'inductive:\nnot used'), ha='center', fontsize=9.5, color=GR); a.set_xlabel(T('oluk derinliği / (λ/4)', 'groove depth / (λ/4)')); a.set_ylabel(T('yüzey tepkinliği / 377 Ω', 'surface reactance / 377 Ω'))
    th = np.radians(np.linspace(0, 50, 126)); g = np.degrees(th); (e, h), _ = daire(agiz('TE11'), 4, 0, th); (e1, h1), _ = daire(agiz('HE11'), 4, 0, th); b.plot(g, e, color=GR, lw=2.2, label=T('düz, E', 'smooth, E')); b.plot(g, h, color=GR, lw=1.8, ls='--', label=T('düz, H', 'smooth, H')); b.plot(g, e1, color=COB, lw=2.6, label=T('oluklu, E ve H', 'corrugated, E and H')); b.set_ylim(-40, 0); b.set_xlim(0, 50); b.legend(frameon=False, fontsize=10); b.set_xlabel(T('eksenden açı (°)', 'angle from the axis (°)')); b.set_ylabel(T('örüntü (dB)', 'pattern (dB)')); fmt(*ax); fig.subplots_adjust(wspace=.25); out(fig, 'a7-49-oluk')
    fig, ax = plt.subplots(1, 2, figsize=(10.4, 3.8)); a, b = ax; G = np.array([1, .8, .6, .4, .3, .2, .1]); K = np.array([sirt(40, 20, .3, q) for q in G]); print(np.c_[G, K, K[:, 1]/K[:, 0]].round(2)); a.plot(G, K[:, 0]/K[0, 0], 'o-', color=COB, lw=2.3, label=T('ilk kip', 'first mode')); a.plot(G, K[:, 1]/K[0, 0], 'o-', color=ACC, lw=2.3, label=T('sonraki kip', 'next mode')); a.set_ylim(0, 3); a.set_xlabel(T('sırtlar arası açıklık / b', 'gap between ridges / b')); a.set_ylabel(T('kesim frekansı (sırtsıza göre)', 'cutoff (relative to no ridge)')); a.legend(frameon=False, fontsize=10, loc='center right')
    f = np.linspace(1, 18, 200); p = [piramit(24, 16, 1e-6, 1e-6, 20, 29.979/q)[3] for q in f]; b.plot(f, 10*np.log10(4*np.pi*24*16/(29.979/f)**2*ET), color=GR, lw=1.6, ls='--', label=T('faz hatası yok', 'no phase error')); b.plot(f, 10*np.log10(p), color=COB, lw=2.4, label=T('boy 20 cm', '20 cm long')); p = [piramit(24, 16, 1e-6, 1e-6, 60, 29.979/q)[3] for q in f]; b.plot(f, 10*np.log10(p), color=ACC, lw=2, label=T('boy 60 cm', '60 cm long')); print([(q, round(10*np.log10(piramit(24, 16, 1e-6, 1e-6, 60, 29.979/q)[3]), 1)) for q in (6, 12, 18)]); b.set_ylim(5, 32); b.set_xlabel(T('frekans (GHz)', 'frequency (GHz)')); b.set_ylabel(T('yönlülük (dB)', 'directivity (dB)')); b.legend(frameon=False, fontsize=10, loc='upper left'); fmt(*ax); fig.subplots_adjust(wspace=.25); out(fig, 'a7-49-genis')
