"""M3-02 şekilleri: sonlu fark çözücüsünde boşluk bölgesi ve ızgara çözünürlüğü yakınsaması."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/mikrodalga/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GR = '#888888'

from m3_01 import microstrip

def dec(s): return s.replace('.', ',') if LANG == 'tr' else s
er, wh = 4.5, 2.0
sp = [0.5, 1, 2, 3, 5, 8]
Zs = [microstrip(er, wh, 10, wh + 2*s*wh, 1 + s*wh)[0] for s in sp]
nr = [2, 4, 6, 8, 12, 16]
Zr = [microstrip(er, wh, n, 2 + 16, 1 + 8)[0] for n in nr]
if __name__ == '__main__':
    print([round(z, 2) for z in Zs], [round(z, 2) for z in Zr])
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.6, 2.7))
a1.plot(sp, Zs, 'o-', color=COB, lw=1.6, ms=4)
a1.set_xlabel(T('boşluk bölgesi / W', 'spacer region / W')); a1.set_ylabel('Z₀ (Ω)')
a1.set_title(T('Δ = h/10', 'Δ = h/10'), fontsize=8.5)
a1.axvline(3, color=GR, lw=0.6, ls=':'); a1.text(3.2, 39, T('3W kuralı', '3W rule'), fontsize=7.5, color=GR)
a2.plot(np.array(nr)*wh, Zr, 'o-', color=ACC, lw=1.6, ms=4)
a2.set_xlabel(T('şerit genişliğindeki nokta sayısı', 'points across the strip width')); a2.set_title(T('boşluk = 4W', 'spacer = 4W'), fontsize=8.5)
for a in (a1, a2):
    a.set_ylim(36, 49); a.spines[['top', 'right']].set_visible(False)
    a.axhline(48.1, color=GR, lw=0.6, ls='--')
a2.text(31, 47.5, dec(T('≈ 48.1 Ω (Δ → 0, büyük kutu)', '≈ 48.1 Ω (Δ → 0, large box)')), fontsize=7, color=GR, ha='right')
if LANG == 'tr':
    for a in (a1, a2):
        a.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, p: f'{v:g}'.replace('.', ',')))
        a.xaxis.set_major_formatter(plt.FuncFormatter(lambda v, p: f'{v:g}'.replace('.', ',')))
fig.tight_layout()
save_mpl(fig, str(OUT / f"m3-02-yakinsama{SUF}.svg"))
