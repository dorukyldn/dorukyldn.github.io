"""Blog yazısındaki dizi faktörü grafiğini (SVG) üretir.

16 elemanlı düzgün doğrusal dizi, uniform genlik, 45° tarama.
d = 0.5λ ve d = 0.7λ için normalize dizi faktörü (dB).
Kullanım: python3 web/_araclar/dizi_faktoru_svg.py > web/assets/dizi-faktoru.svg
"""
import numpy as np

N = 16
theta0 = np.deg2rad(45.0)
th = np.linspace(-90, 90, 721)
t = np.deg2rad(th)


def af_db(d):
    psi = 2 * np.pi * d * (np.sin(t) - np.sin(theta0))
    num = np.sin(N * psi / 2)
    den = N * np.sin(psi / 2)
    af = np.where(np.abs(den) < 1e-9, 1.0, np.abs(num / np.where(den == 0, 1, den)))
    return np.clip(20 * np.log10(np.maximum(af, 1e-6)), -40, 0)


W, H = 720, 360
ml, mr, mt, mb = 56, 20, 20, 44
pw, ph = W - ml - mr, H - mt - mb


def x(v):
    return ml + (v + 90) / 180 * pw


def y(v):
    return mt + (-v) / 40 * ph


def path(vals):
    return "M" + " L".join(f"{x(a):.1f},{y(b):.1f}" for a, b in zip(th, vals))


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" '
       'aria-label="16 elemanlı dizide 45 derece taramada dizi faktörü">',
       '<style>text{font:12px ui-monospace,Menlo,monospace;fill:currentColor}'
       '.g{stroke:currentColor;stroke-opacity:.15}.a{stroke:currentColor;stroke-opacity:.6}</style>']
for v in range(-90, 91, 30):
    out.append(f'<line class="g" x1="{x(v)}" y1="{mt}" x2="{x(v)}" y2="{mt+ph}"/>')
    out.append(f'<text x="{x(v)}" y="{H-mb+18}" text-anchor="middle">{v}°</text>')
for v in range(0, -41, -10):
    out.append(f'<line class="g" x1="{ml}" y1="{y(v)}" x2="{ml+pw}" y2="{y(v)}"/>')
    out.append(f'<text x="{ml-8}" y="{y(v)+4}" text-anchor="end">{v}</text>')
out.append(f'<rect class="a" x="{ml}" y="{mt}" width="{pw}" height="{ph}" fill="none"/>')
out.append(f'<text x="{ml+pw/2}" y="{H-6}" text-anchor="middle">θ (derece)</text>')
out.append(f'<text transform="translate(14 {mt+ph/2}) rotate(-90)" text-anchor="middle">|AF| (dB)</text>')
out.append(f'<path d="{path(af_db(0.5))}" fill="none" stroke="#2b7a78" stroke-width="2"/>')
out.append(f'<path d="{path(af_db(0.7))}" fill="none" stroke="#d1495b" stroke-width="2" stroke-dasharray="6 4"/>')
out.append(f'<g transform="translate({ml+12} {mt+16})"><line x1="0" y1="0" x2="24" y2="0" stroke="#2b7a78" stroke-width="2"/>'
           '<text x="30" y="4">d = 0.5λ</text>'
           '<line x1="0" y1="18" x2="24" y2="18" stroke="#d1495b" stroke-width="2" stroke-dasharray="6 4"/>'
           '<text x="30" y="22">d = 0.7λ</text></g>')
out.append('</svg>')
print("\n".join(out))
