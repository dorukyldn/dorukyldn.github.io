"""Yönsüz elemanlı diziler için ortak hesaplar: dizi çarpanı, tam yönlülük, hüzme genişliği, yan hüzme."""
import numpy as np


def yon(r, w, u):
    """r: (N,3) konum (λ), w: karmaşık ağırlık, u: (...,3) yön → yönlülük (çift integral kapalı biçimde)."""
    r = np.asarray(r, float); w = np.asarray(w, complex); R = np.linalg.norm(r[:, None] - r[None], axis=2)
    return np.abs(np.exp(2j*np.pi*(np.asarray(u) @ r.T)) @ w)**2/(w.conj() @ np.sinc(2*R) @ w).real


def dog(w, d, delta=0., phi=None):
    """Eksen x boyunca doğrusal dizi; phi eksenden ölçülür (derece), delta elemanlar arası faz (rad)."""
    n = np.arange(len(w)); phi = np.linspace(0, 180, 18001) if phi is None else np.asarray(phi, float); p = np.radians(phi)
    return phi, yon(np.c_[n*d, 0*n, 0*n], np.asarray(w)*np.exp(1j*n*delta), np.stack([np.cos(p), np.sin(p), 0*p], -1))


def olc(phi, D):
    """Ana hüzme açısı, en büyük D, 3 dB genişlik, en yüksek yan hüzme (dB)."""
    k = D.argmax(); a = b = k
    while a > 0 and D[a] > D[k]/2: a -= 1
    while b < len(D) - 1 and D[b] > D[k]/2: b += 1
    i, j = a, b
    while i > 0 and D[i - 1] < D[i]: i -= 1
    while j < len(D) - 1 and D[j + 1] < D[j]: j += 1
    s = max(D[:i].max() if i else 0, D[j + 1:].max() if j < len(D) - 1 else 0)
    return phi[k], D[k], (phi[b] - phi[a])*(2 if k in (0, len(D) - 1) else 1), 10*np.log10(s/D[k] + 1e-12)
