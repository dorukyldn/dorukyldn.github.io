"""Ortak şekil yardımcıları: SVG'yi temaya uyumlu (currentColor) yapar."""
import re, io
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'svg.fonttype':'path','font.family':'DejaVu Sans','mathtext.fontset':'dejavusans','font.size':12})
ACC='#ff4a1c'; COB='#1240e0'
def themify(svg):
    svg = re.sub(r'<\?xml.*?\?>\s*','',svg,flags=re.S)
    svg = re.sub(r'<!DOCTYPE.*?>\s*','',svg,flags=re.S)
    svg = re.sub(r'<metadata>.*?</metadata>\s*','',svg,flags=re.S)
    svg = re.sub(r'#000000\b|\bblack\b','currentColor',svg)
    svg = re.sub(r'(fill|stroke):\s*#ffffff','\\1: none',svg)
    svg = re.sub(r'<svg ([^>]*?)width="[^"]*" height="[^"]*"', r'<svg \1', svg)
    svg = svg.replace('<svg ', '<svg fill="currentColor" ', 1)
    return svg
def prefix_ids(svg, p):
    ids=set(re.findall(r'id="([^"]+)"',svg))
    for i in sorted(ids,key=len,reverse=True):
        svg=svg.replace(f'id="{i}"',f'id="{p}-{i}"').replace(f'#{i})',f'#{p}-{i})').replace(f'"#{i}"',f'"#{p}-{i}"')
    return svg
def save_mpl(fig, path):
    b=io.StringIO(); fig.savefig(b, format='svg', transparent=True, bbox_inches='tight'); plt.close(fig)
    open(path,'w').write(prefix_ids(themify(b.getvalue()),path.split('/')[-1][:-4]))
def save_sd(d, path):
    open(path,'w').write(prefix_ids(themify(d.get_imagedata('svg').decode()),path.split('/')[-1][:-4]))
