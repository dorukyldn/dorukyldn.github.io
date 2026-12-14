"""İdeal simetrik Doherty ve tek kat sınıf-B dren verimi, çıkış geri çekilmesine (back-off) göre.

Kullanım: python3 _araclar/doherty_svg.py > assets/doherty-verim.svg

Model (ideal, kayıpsız, sınıf-B akım, sabit Vdd):
  v = normalize giriş genliği (0..1), Pout ∝ v², back-off = 20·log10(v)
  sınıf-B:  η = (π/4)·v
  Doherty:  v ≤ 0.5 → η = (π/4)·2v ;  v > 0.5 → η = (π/2)·v² / (3v − 1)
"""
import math

W, H = 720, 360
L, R, T, B = 56, 700, 20, 316
X0, X1 = -14.0, 0.0      # dB
Y0, Y1 = 0.0, 90.0       # %


def x(db):
    return L + (db - X0) / (X1 - X0) * (R - L)


def y(eta):
    return B - (eta - Y0) / (Y1 - Y0) * (B - T)


def eta_b(v):
    return 100 * math.pi / 4 * v


def eta_d(v):
    return 100 * (math.pi / 4 * 2 * v if v <= 0.5 else math.pi / 2 * v * v / (3 * v - 1))


def path(f):
    pts = []
    n = 400
    for i in range(n + 1):
        db = X0 + (X1 - X0) * i / n
        v = 10 ** (db / 20)
        pts.append(f"{x(db):.1f},{y(f(v)):.1f}")
    return "M" + " L".join(pts)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="İdeal Doherty ve sınıf-B verimi, çıkış geri çekilmesine göre">',
       '<style>text{font:12px ui-monospace,Menlo,monospace;fill:currentColor}.g{stroke:currentColor;stroke-opacity:.15}</style>']
for db in range(-14, 1, 2):
    out.append(f'<line class="g" x1="{x(db):.1f}" y1="{T}" x2="{x(db):.1f}" y2="{B}"/>')
    out.append(f'<text x="{x(db):.1f}" y="{B + 18}" text-anchor="middle">{db}</text>')
for e in range(0, 91, 10):
    out.append(f'<line class="g" x1="{L}" y1="{y(e):.1f}" x2="{R}" y2="{y(e):.1f}"/>')
    out.append(f'<text x="{L - 8}" y="{y(e) + 4:.1f}" text-anchor="end">{e}</text>')
out.append(f'<line x1="{x(-6.02):.1f}" y1="{T}" x2="{x(-6.02):.1f}" y2="{B}" stroke="currentColor" stroke-opacity=".5" stroke-dasharray="3 4"/>')
out.append(f'<text x="{x(-6.02) + 6:.1f}" y="{T + 14}">−6 dB</text>')
out.append(f'<path d="{path(eta_d)}" fill="none" stroke="#1240e0" stroke-width="2.5"/>')
out.append(f'<path d="{path(eta_b)}" fill="none" stroke="#ff4a1c" stroke-width="2" stroke-dasharray="6 4"/>')
out.append(f'<text x="{(L + R) / 2:.1f}" y="{H - 6}" text-anchor="middle">Çıkış geri çekilmesi (dB)</text>')
out.append(f'<text transform="translate(14 {(T + B) / 2:.1f}) rotate(-90)" text-anchor="middle">Dren verimi (%)</text>')
out.append(f'<g transform="translate({L + 16} {T + 18})"><line x1="0" y1="0" x2="24" y2="0" stroke="#1240e0" stroke-width="2.5"/><text x="30" y="4">Doherty</text>'
           f'<line x1="0" y1="18" x2="24" y2="18" stroke="#ff4a1c" stroke-width="2" stroke-dasharray="6 4"/><text x="30" y="22">Sınıf-B</text></g>')
out.append('</svg>')
print("\n".join(out))
