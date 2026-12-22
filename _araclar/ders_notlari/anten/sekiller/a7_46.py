"""A7-46 şekilleri: H düzlemi örüntüsü; aynı kazanç için boy ve ağız alanı."""
from ortak import *
from horn import *

if __name__ == '__main__':
    fig, ax = plt.subplots(1, 2, figsize=(10.4, 3.8)); a, b = ax; th = np.radians(np.linspace(0, 90, 1801)); f = np.cos(np.pi*u/2)
    for t, c, k in ((1/64, GR, '6°'), (1/8, BK, '45°'), (1/4, COB, '90°'), (3/8, ACC, T('135° (kitap)', '135° (textbook)'))): d = desen(5, t, th, f); a.plot(5*np.sin(th), 20*np.log10(d/d[0] + 1e-4), color=c, lw=2.2, label=k)
    a.set_xlim(0, 4); a.set_ylim(-40, 0); a.set_xlabel('(a₁ / λ) sin θ'); a.set_ylabel(T('H düzlemi (dB)', 'H plane (dB)')); a.legend(frameon=False, fontsize=10, title=T('kenarda faz hatası', 'phase error at the edge'), title_fontsize=10)
    L, S = [], []
    for s, t in ((.25, .375), (.125, .25), (.125, .125)): e = ET*verim(s)*verim(t, 'H'); S.append(1/e); L.append(1/(e*np.sqrt(s*t)))
    x = np.arange(3); L, S = np.array(L)/L[0], np.array(S)/S[0]; print(L, S); b.bar(x - .19, L, .36, color=COB, label=T('boy', 'length')); b.bar(x + .19, S, .36, color=ACC, label=T('ağız alanı', 'aperture area'))
    for i in range(3):
        for y, q in ((L[i], -.19), (S[i], .19)): b.text(i + q, y + .03, dec(round(y, 2)), ha='center', fontsize=10.5)
    b.set_xticks(x); b.set_xticklabels(['90° / 135°', '45° / 90°', '45° / 45°']); b.set_xlabel(T('E / H düzlemi faz hatası', 'E / H plane phase error')); b.set_ylabel(T('kitap tasarımına göre', 'relative to textbook design')); b.set_ylim(0, 2.1); b.legend(frameon=False, fontsize=10, loc='upper left'); fmt(a); fmt(b); b.set_xticks(x); b.set_xticklabels(['90° / 135°', '45° / 90°', '45° / 45°']); fig.subplots_adjust(wspace=.27); out(fig, 'a7-46-faz')
