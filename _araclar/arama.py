"""Site içi arama dizini: üretilmiş HTML sayfalarından ve proje listesinden assets/search.json üretir."""
import html
import json
import re

SKIP = {"404.html", "ara/index.html", "projeler/index.html", "index.html", "blog/index.html"}
TAG = re.compile(r"<[^>]+>")
DROP = re.compile(r"<(script|style|svg|nav|header|footer)\b.*?</\1>", re.S | re.I)


def _clean(s):
    return html.unescape(s).replace(" · Doruk Yıldön", "")


def _text(s):
    s = DROP.sub(" ", s)
    s = TAG.sub(" ", s)
    return re.sub(r"\s+", " ", html.unescape(s)).strip()


def build(root, projects, t_strip):
    out = []
    for f in sorted(root.rglob("*.html")):
        rel = f.relative_to(root).as_posix()
        if rel in SKIP or rel.startswith(("blog/etiket/", "crpa/", "_araclar/")) or (rel.startswith("araclar/") and rel != "araclar/index.html"):
            continue
        s = f.read_text(errors="ignore")
        m = re.search(r'data-title-tr="([^"]*)" data-title-en="([^"]*)"', s)
        if not m:
            continue
        main = re.search(r"<main>(.*)</main>", s, re.S)
        kind = "blog" if rel.startswith("blog/") else "ders" if rel.startswith("ders-notlari/") else "sayfa"
        out.append(dict(u=rel, k=kind, t=_clean(m.group(1)), e=_clean(m.group(2)),
                        x=_text(main.group(1) if main else s)[:3500]))
    for p in projects:
        items = " ".join(a + " " + b for a, b in p.get("items", []))
        out.append(dict(u="projeler/index.html#" + p["id"], k="proje", t=p["h"][0], e=p["h"][1],
                        x=t_strip(p.get("tag", "")) + " " + p["p"][0] + " " + p["p"][1] + " " + items))
    (root / "assets" / "search.json").write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")))
    return len(out)
