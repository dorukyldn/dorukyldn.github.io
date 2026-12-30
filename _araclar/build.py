"""Kişisel siteyi (TR/EN) üretir. Kullanım: python3 web/_araclar/build.py

Her metin iki dilde yazılır; sayfa <html data-lang="tr|en"> ile birini gösterir.
Sayılar benzetim sonuçlarıdır (ölçüm değil); kaynakları repodaki proje klasörleridir.
Gizlilik: faz dizisi işlerinde frekans, ürün adı veya müşteri bilgisi yazılmaz.
"""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
EMAIL = "dorukyldn@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/doruk-y%C4%B1ld%C3%B6n/"
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap">')


def contact_links():
    li = (f'<a href="{LINKEDIN}">LinkedIn</a>' if LINKEDIN else '<span class="placeholder">LinkedIn</span>')
    return (f'<a href="mailto:{EMAIL}">{EMAIL}</a>{li}<a href="https://github.com/dorukyldn">GitHub</a>'
            f'<a href="https://dorukyldn.github.io/quantum/">{t("Kuantum Tezgahı", "Quantum Bench")}</a>')


def t(tr, en):
    """Satır içi iki dilli metin."""
    return f'<span class="tr">{tr}</span><span class="en">{en}</span>'


def b(tag, tr, en, attrs=""):
    """Blok düzeyinde iki dilli eleman."""
    a = f" {attrs}" if attrs else ""
    return f'<{tag} class="tr"{a}>{tr}</{tag}>\n<{tag} class="en"{a}>{en}</{tag}>'


LANG_BOOT = """<script>(function(){var l;try{l=localStorage.getItem('lang')}catch(e){}
try{var q=new URLSearchParams(location.search).get('lang');if(q==='tr'||q==='en'){l=q;localStorage.setItem('lang',q)}}catch(e){}
if(l!=='tr'&&l!=='en'){l=((navigator.language||'').toLowerCase().indexOf('tr')===0)?'tr':'en'}
document.documentElement.setAttribute('data-lang',l);document.documentElement.lang=l;
var th;try{th=localStorage.getItem('theme')}catch(e){}if(th==='dark'||th==='light')document.documentElement.setAttribute('data-theme',th);})();</script>"""

LANG_JS = """<script>{
const H=document.documentElement;
function set(l){H.setAttribute('data-lang',l);H.lang=l;try{localStorage.setItem('lang',l)}catch(e){}
document.title=H.getAttribute('data-title-'+l)||document.title;
for(const x of document.querySelectorAll('.lang button'))x.setAttribute('aria-pressed',x.dataset.l===l);document.dispatchEvent(new Event('langchange'))}
for(const x of document.querySelectorAll('.lang button'))x.addEventListener('click',()=>set(x.dataset.l));
set(H.getAttribute('data-lang'));
const tb=document.getElementById('theme');const mq=matchMedia('(prefers-color-scheme: dark)');
function cur(){return H.getAttribute('data-theme')||(mq.matches?'dark':'light')}
function mark(){const d=cur()==='dark';tb.setAttribute('aria-pressed',d);tb.title=H.lang==='en'?(d?'Switch to light theme':'Switch to dark theme'):(d?'Açık temaya geç':'Koyu temaya geç');tb.setAttribute('aria-label',tb.title)}
tb.addEventListener('click',()=>{const n=cur()==='dark'?'light':'dark';H.setAttribute('data-theme',n);try{localStorage.setItem('theme',n)}catch(e){}mark()});
for(const x of document.querySelectorAll('.lang button'))x.addEventListener('click',mark);
mq.addEventListener('change',mark);mark();
}</script>"""


SITE = "https://dorukyldn.github.io/"


def page(path, title, desc, body, current="", extra_head="", og="assets/og/site.png", og_type="website"):
    depth = path.count("/")
    url = SITE + (path[:-10] if path.endswith("index.html") else path)
    og_meta = (f'<meta property="og:type" content="{og_type}">\n<meta property="og:site_name" content="Doruk Yıldön">\n'
               f'<meta property="og:title" content="{title[0]}">\n<meta property="og:description" content="{desc}">\n'
               f'<meta property="og:url" content="{url}">\n<meta property="og:image" content="{SITE}{og}">\n'
               f'<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n'
               f'<meta name="twitter:card" content="summary_large_image">\n<link rel="canonical" href="{url}">\n'
               f'<link rel="alternate" type="application/rss+xml" title="Doruk Yıldön · Blog" href="{SITE}feed.xml">')
    r = "../" * depth

    def nav(href, tr, en, key):
        cur = ' aria-current="page"' if key == current else ""
        return f'<a href="{r}{href}"{cur}>{t(tr, en)}</a>'

    html = f"""<!DOCTYPE html>
<html lang="tr" data-lang="tr" data-title-tr="{title[0]}" data-title-en="{title[1]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title[0]}</title>
<meta name="description" content="{desc}">
{og_meta}
{LANG_BOOT}
<link rel="icon" href="{r}assets/favicon.svg" type="image/svg+xml">
{FONTS}
<meta name="theme-color" content="#1240e0">
<link rel="stylesheet" href="{r}assets/site.css?v=20261230a">
{extra_head}</head>
<body>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="{r}index.html">doruk<span>.</span>yıldön</a>
    <nav class="nav">
      {nav("projeler/index.html", "Projeler", "Projects", "projeler")}
      {nav("araclar/index.html", "Araçlar", "Tools", "araclar")}
      {nav("blog/index.html", "Blog", "Blog", "blog")}
      {nav("ders-notlari/index.html", "Ders Notları", "Notes", "ders")}
      {nav("hakkimda.html", "Hakkımda", "About", "hakkimda")}
      <a class="theme srch" href="{r}ara/index.html" aria-label="Ara / Search"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5 21 21"/></svg></a>
      <button id="theme" class="theme" type="button"><svg viewBox="0 0 24 24" aria-hidden="true"><circle class="sun" cx="12" cy="12" r="4.5"/><g class="rays"><path d="M12 2v2.5M12 19.5V22M2 12h2.5M19.5 12H22M4.9 4.9l1.8 1.8M17.3 17.3l1.8 1.8M4.9 19.1l1.8-1.8M17.3 6.7l1.8-1.8"/></g><path class="moon" d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/></svg></button>
      <span class="lang" role="group" aria-label="Dil / Language"><button data-l="tr">TR</button><button data-l="en">EN</button></span>
    </nav>
  </div>
</header>
<main>
<div class="wrap">
{body}
</div>
</main>
<footer class="site-footer">
  <div class="wrap">
    <div>
      <p class="big"><a href="mailto:{EMAIL}">{t("Birlikte bir şey yapalım →", "Let's build something →")}</a></p>
      <div class="links">{contact_links()}</div>
      <div class="copy">© 2026 Sabahattin Doruk Yıldön · <a href="{r}feed.xml">RSS</a></div>
    </div>
  </div>
</footer>
{LANG_JS}
</body>
</html>
"""
    out = ROOT / path
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html)


# ---------------------------------------------------------------- içerik
AREAS = [
    ("rfic", "RFIC tasarımı", "RFIC design",
     "SiGe BiCMOS ve GaAs pHEMT ile mm-dalga güç yükselteci, anahtar, zayıflatıcı ve upconverter blokları; şematikten DRC temiz layout'a kadar.",
     "mm-wave power amplifiers, switches, attenuators and upconverter blocks in SiGe BiCMOS and GaAs pHEMT, from schematic to DRC-clean layout."),
    ("rf", "RF tasarımı", "RF design",
     "Kaskad kazanç/NF/doğrusallık bütçesi, frekans planı ve spur analizi, LO zinciri, kararlılık ve bias ağları.",
     "Cascaded gain/NF/linearity budgets, frequency planning and spur analysis, LO chains, stability and bias networks."),
    ("anten", "Anten ve faz dizisi", "Antennas & phased arrays",
     "Faz dizili anten sistemleri ve beamformer IC tabanlı alt sistemler: dizi geometrisi, ışın yönlendirme, kanal kalibrasyonu.",
     "Phased-array antenna systems and beamformer-IC based subsystems: array geometry, beam steering, channel calibration."),
    ("pcb", "PCB tasarımı", "PCB design",
     "RF kartlar: stackup ve kontrollü empedans, koaksiyel geçişler, ekranlama, DFM ve mekanik teslim (KiCad).",
     "RF boards: stackup and controlled impedance, coaxial transitions, shielding, DFM and mechanical hand-off (KiCad)."),
    ("olcum", "Ölçüm otomasyonu", "Test automation",
     "SCPI/pyvisa ile VNA, spektrum analizörü ve güç kaynağı sürücüleri; on-wafer TRL kalibrasyonu, de-embedding, belirsizlik bütçesi.",
     "VNA, spectrum analyser and supply drivers over SCPI/pyvisa; on-wafer TRL calibration, de-embedding, uncertainty budgets."),
    ("quantum", "Kuantum RF", "Quantum RF",
     "Süperiletken qubit donanımını RF mühendisinin diliyle anlatmak: rezonatör okuma, kriyostat link bütçesi, birkaç fotonluk alıcılar.",
     "Explaining superconducting qubit hardware in an RF engineer's language: resonator readout, cryostat link budgets, few-photon receivers."),
]


def card(tag, h, p, href=None):
    head = f'<a href="{href}">{h}</a>' if href else h
    return f'<div class="card"><div class="tag">{tag}</div><h3>{head}</h3><p>{p}</p></div>'


# Projeler: (id, etiket, başlık tr/en, özet tr/en, maddeler [(tr,en)], görsel, bağlantı)
CAP = ("KiCad 3B görünüm · Rezona'da paylaşıldı", 'KiCad 3D view · shared on Rezona')

PROJECTS = [
    dict(id="pa24", area="rfic",
         tag="RFIC · GaAs → SiGe",
         h=("24 GHz sınıf-AB güç yükselteci", "24 GHz class-AB power amplifier"),
         p=("Lisans tezimdeki GaAs pHEMT güç yükseltecinin, IHP SG13G2 açık PDK ile ve yalnız açık kaynak araçlarla (ngspice, Xyce, openEMS, KLayout) SiGe HBT'ye taşınması. Dört kaskod hücre, toplu elemanlı Wilkinson ağıyla 4-yollu birleştirme.",
            "Porting the GaAs pHEMT power amplifier from my BSc thesis to SiGe HBTs in the IHP SG13G2 open PDK, using only open-source tools (ngspice, Xyce, openEMS, KLayout). Four cascode cells, four-way combining with a lumped Wilkinson network."),
         items=[("Tez (GaAs, AWR benzetimi): G 8.1 dB, P1dB 24.8 dBm, PAE %37.3",
                 "Thesis (GaAs, AWR simulation): G 8.1 dB, P1dB 24.8 dBm, PAE 37.3 %"),
                ("SG13G2 (EM'li benzetim): G 10.4 dB, OP1dB 22.2 dBm, Psat 25.0 dBm, PAE %19.0, K/μ > 1",
                 "SG13G2 (EM-backed simulation): G 10.4 dB, OP1dB 22.2 dBm, Psat 25.0 dBm, PAE 19.0 %, K/μ > 1"),
                ("Layout 1815 × 1627 µm = 2.95 mm², DRC temiz (yoğunluk dolgusu hariç)",
                 "Layout 1815 × 1627 µm = 2.95 mm², DRC clean (except density fill)"),
                ("Xyce harmonik denge ile bağımsız doğrulama: transient ile fark ≤ 0.03 dB",
                 "Independent check with Xyce harmonic balance: ≤ 0.03 dB from transient")],
         img="pa24-layout.webp",
         cap=("PA24 layout: (a) tek hücre, (b) 4-yollu PA.", "PA24 layout: (a) single cell, (b) four-way PA.")),
    dict(id="dsa50", area="rfic",
         tag="RFIC · SiGe BiCMOS",
         h=("DC–50 GHz 6-bit dijital adımlı zayıflatıcı", "DC–50 GHz 6-bit digital step attenuator"),
         p=("Beamformer kanalının genlik kontrol bloğu olarak tasarlanan, 0.5 dB adımlı 31.5 dB aralıklı DSA. Köprülü-T / Pi bit hücreleri, faz telafisi, bit başına dağıtık sürücü ve glitch bastırma.",
            "A 31.5 dB range, 0.5 dB step DSA intended as the amplitude-control block of a beamformer channel. Bridged-T / Pi bit cells, phase compensation, a distributed per-bit driver and glitch suppression."),
         items=[("EM-kalibreli model, pedli: referans kayıp 6.0 dB @ 50 GHz, RMS genlik hatası 0.35 dB, RMS faz hatası 5.3°, monoton",
                 "EM-calibrated model with pads: reference loss 6.0 dB @ 50 GHz, RMS amplitude error 0.35 dB, RMS phase error 5.3°, monotonic"),
                ("Geçişte glitch +8.9 dB'den ≤ +0.34 dB'e indirildi (gecikme zinciri + ölçekli kapı direnci)",
                 "Switching glitch reduced from +8.9 dB to ≤ +0.34 dB (delay chain + scaled gate resistance)"),
                ("Kalıp taslağı ≈ 2.36 × 0.52 mm; hücreler DRC/LVS kontrollü",
                 "Die draft ≈ 2.36 × 0.52 mm; cells DRC/LVS checked")],
         img="dsa50-layout.webp",
         cap=("DSA50 tam kalıp montajı ve bit hücreleri.", "DSA50 full-die assembly and bit cells.")),
    dict(id="spdt165", area="rfic",
         tag="RFIC · " + t("D-bant", "D-band"),
         h=("165 GHz SPDT anahtarının açık araçlarla yeniden üretimi", "Reproducing a 165 GHz SPDT switch with open tools"),
         p=("", ""),
         items=[("HBT karakterizasyonu: Ron 3.45 Ω / Coff 32.9 fF (makale 3.47 Ω / 32.7 fF)",
                 "HBT characterisation: Ron 3.45 Ω / Coff 32.9 fF (paper 3.47 Ω / 32.7 fF)"),
                ("openEMS 9-portlu pasif ağ, 5.45 M hücre; S21 @ 165 GHz −2.09 dB (makale ≈ −2.3 dB)",
                 "openEMS 9-port passive network, 5.45 M cells; S21 @ 165 GHz −2.09 dB (paper ≈ −2.3 dB)"),
                ("Duyarlılık analiziyle S11, S22 ve yalıtım farklarının kök nedenleri",
                 "Sensitivity analysis tracing the root causes of the S11, S22 and isolation gaps")],
         img="spdt165-layout.webp",
         cap=("SPDT165 pedli layout, 500 × 400 µm.", "SPDT165 layout with pads, 500 × 400 µm.")),
    dict(id="up44", area="rfic",
         tag="RFIC · SiGe BiCMOS",
         h=("24–44 GHz geniş bant I/Q upconverter", "24–44 GHz wideband I/Q upconverter"),
         p=("Ticari sınıftaki geniş bant upconverter'ların açık PDK karşılığı: LO çarpıcı zinciri, I/Q Gilbert mikser, VVA, sürücü yükselteç, bandgap/bias, kalibrasyon DAC'leri ve SPI register haritası (RTL). Çalışma sürüyor.",
            "An open-PDK counterpart of commercial wideband upconverters: LO multiplier chain, I/Q Gilbert mixer, VVA, driver amplifier, bandgap/bias, calibration DACs and an SPI register map (RTL). Work in progress."),
         items=[("Sürücü zinciri @ 40 GHz (şematik): G 29.7 dB, OP1dB 11.3 dBm, OIP3 22.0 dBm",
                 "Driver chain @ 40 GHz (schematic): G 29.7 dB, OP1dB 11.3 dBm, OIP3 22.0 dBm"),
                ("Brokaw bandgap 1.02 V, 18.9 ppm/K; 9-bit ofset DAC ile LO kaçağı kalibrasyonu",
                 "Brokaw bandgap 1.02 V, 18.9 ppm/K; LO-leakage calibration with a 9-bit offset DAC"),
                ("Kalıp planı 1.60 × 1.60 mm, 30 ped; hücreler DRC temiz",
                 "Floorplan 1.60 × 1.60 mm, 30 pads; cells DRC clean")]),
    dict(id="bfic", area="anten", scope=True,
         tag=t("Faz dizisi · gizli", "Phased array · confidential"),
         h=("Faz dizili anten için beamformer IC ve alt sistem", "Beamformer IC and subsystem for a phased array"),
         p=("Çok kanallı bir beamformer IC ve onu kullanan faz dizili anten alt sistemi üzerinde uçtan uca çalışma. Ayrıntılar ve frekans bilgisi gizlidir.",
            "End-to-end work on a multi-channel beamformer IC and the phased-array subsystem built around it. Details and frequency information are confidential."),
         items=[]),
    dict(id="xpa3", area="pcb",
         tag="PCB · RF",
         h=("XPA3: X-bant GaN güç yükselteci kartları", "XPA3: X-band GaN power amplifier boards"),
         p=("Aynı iki kollu GaN güç katını üç farklı bölme/birleştirme topolojisiyle kullanan üç kart: balanced, push-pull ve Wilkinson. Üçü de üretim paketine kadar götürüldü.",
            "Three boards that use the same two-arm GaN power stage with three different split/combine topologies: balanced, push-pull and Wilkinson. All three were taken through to a production package."),
         items=[("9–10 GHz, darbeli çalışma; RO4350B 0.254 mm, alt yüz metal taşıyıcıya oturur",
                 "9–10 GHz, pulsed operation; RO4350B 0.254 mm, back side sits on a metal carrier"),
                ("Bölücü/birleştirici EM (openEMS): araya girme kaybı 0.27–0.34 dB; Wilkinson dengesizliği 0.01–0.04 dB",
                 "Divider/combiner EM (openEMS): insertion loss 0.27–0.34 dB; Wilkinson imbalance 0.01–0.04 dB"),
                ("Benzetim (vekil model): ηD %46–50, PAE %36–42, ölçüm değil; ERC/DRC 0, Gerber/BOM/PnP hazır",
                 "Simulation (proxy model): ηD 46–50 %, PAE 36–42 %, not measured; ERC/DRC 0, Gerber/BOM/PnP ready")],
         img="pcb-xpa3.webp", cap=("KiCad 3B görünüm: PA-B balanced, PA-P push-pull, PA-W Wilkinson", "KiCad 3D view: PA-B balanced, PA-P push-pull, PA-W Wilkinson")),
    dict(id="gas4", area="pcb",
         tag="PCB · RF",
         h=("GAS-4: aktif 1×4 GNSS sinyal bölücü", "GAS-4: active 1×4 GNSS signal splitter"),
         p=("Tek GNSS antenini dört alıcıya dağıtan, 1.1–1.7 GHz bandında (GPS L1/L2/L5, GLONASS, Galileo) çalışan aktif bölücü kartı: LNA, iki kademeli Wilkinson ağacı ve çıkışlardan anten besleme seçimi.",
            "An active splitter that feeds one GNSS antenna to four receivers across 1.1–1.7 GHz (GPS L1/L2/L5, GLONASS, Galileo): LNA, a two-stage Wilkinson tree and antenna DC feed selection from the outputs."),
         items=[("Ayna simetrik RF ağacı, dört çıkış yolu eşit uzunlukta (sapma 0.008 mm); EM'li kaskadda faz dengesi 0.015°, genlik dengesi 0.002 dB (benzetim)",
                 "Mirror-symmetric RF tree with four equal-length output paths (0.008 mm deviation); EM-backed cascade gives 0.015° phase and 0.002 dB amplitude balance (simulation)"),
                ("Öncelik mantığıyla DC port seçimi, eFuse akım sınırlama, her portta TVS ve ters akım koruması",
                 "Priority-logic DC port selection, eFuse current limiting, TVS and reverse-current protection on every port"),
                ("57 × 54 mm, 4 katman FR-4, 50 Ω GCPW; openEMS + Qucs-S doğrulama; ERC/DRC 0, Rev A üretim paketi",
                 "57 × 54 mm, 4-layer FR-4, 50 Ω GCPW; openEMS + Qucs-S verification; ERC/DRC 0, Rev A production package")],
         img="pcb-gas4.webp", cap=("KiCad 3B görünüm, üst yüz", "KiCad 3D view, top side")),
    dict(id="hspa24", area="pcb",
         tag="PCB · RF",
         h=("HSPA24: 2.4 GHz harmonik enjeksiyonlu GaN PA", "HSPA24: 2.4 GHz harmonic-injection GaN PA"),
         p=("Ana GaN kolunun verimini, frekans katlayıcılı yardımcı koldan enjekte edilen ikinci harmonikle artıran 10 W sınıfı güç yükselteci kartı.",
            "A 10 W class power amplifier board that raises the efficiency of the main GaN arm with a second harmonic injected from a frequency-doubler auxiliary arm."),
         items=[("40–41 dBm çıkış, 14 dB kazanç, harmonikler ≤ −53 dBc (benzetim)",
                 "40–41 dBm output, 14 dB gain, harmonics ≤ −53 dBc (simulation)"),
                ("Diplexer 0.24 dB kayıp; 10 MHz–18 GHz koşulsuz kararlı", "Diplexer loss 0.24 dB; unconditionally stable 10 MHz–18 GHz"),
                ("120 × 80 mm RO4350B; üretim dosyaları hazır", "120 × 80 mm RO4350B; production files ready")],
         img="pcb-hspa24.webp", cap=CAP),
    dict(id="wpd2", area="pcb",
         tag="PCB · EM",
         h=("WPD-2: 10–40 GHz dört kademeli Wilkinson bölücü", "WPD-2: 10–40 GHz four-section Wilkinson divider"),
         p=("Geniş bantlı, dört kademeli Wilkinson güç bölücü; ince RO3003 üzerinde kontrollü empedanslı hatlar ve izolasyon dirençleri.",
            "A broadband four-section Wilkinson power divider: controlled-impedance lines and isolation resistors on thin RO3003."),
         items=[("VSWR ≤ 1.58, izolasyon ≥ 23.3 dB, fazla kayıp ≤ 1.20 dB (10–40 GHz, benzetim)",
                 "VSWR ≤ 1.58, isolation ≥ 23.3 dB, excess loss ≤ 1.20 dB (10–40 GHz, simulation)"),
                ("RO3003, 0.254 mm; via çitli topraklı yerleşim", "RO3003, 0.254 mm; grounded layout with via fences")],
         img="pcb-wpd2.webp", cap=CAP),
    dict(id="rfm3i2o", area="pcb",
         tag="PCB · RF",
         h=("RFM-3I2O: 3 giriş / 2 çıkış alıcı dağıtım modülü", "RFM-3I2O: 3-in / 2-out receive distribution module"),
         p=("3 GHz'e kadar çalışan, anahtarlı filtre bankalı ve aktif kazançlı alıcı dağıtım kartı.",
            "A receive distribution board up to 3 GHz with switched filter banks and active gain."),
         items=[("8 anahtarlı bant geçiren filtre, 14 dB aktif kazanç", "8 switched band-pass filters, 14 dB active gain"),
                ("210 × 90 mm, 4 katman; kanallar arası bölmeli ekranlama", "210 × 90 mm, 4 layers; partitioned shielding between channels")],
         img="pcb-rfm3i2o.webp", cap=CAP),
    dict(id="preselektor", area="pcb",
         tag="PCB · RF",
         h=("V/UHF preselektör", "V/UHF preselector"),
         p=("30–512 MHz bandını üç alt banda bölen, kazancı ayarlanabilir ön seçici: anahtarlı LNA → DSA → ayarlı bant geçiren filtre.",
            "A 30–512 MHz preselector split into three sub-bands with adjustable gain: switched LNA → DSA → tuned band-pass filter."),
         items=[("0–16 dB, 0.5 dB adım; SPI ile kontrol", "0–16 dB in 0.5 dB steps; SPI control"),
                ("Ana kart ve UHF alt kartı", "Main board plus a UHF sub-board")],
         img="pcb-preselektor.webp", cap=CAP),
    dict(id="vuhf-csf", area="pcb",
         tag="PCB · RF",
         h=("V/UHF ayarlanabilir cosite filtresi", "V/UHF tunable cosite filter"),
         p=("30–512 MHz bandında hızlı ayarlanan cosite filtresi; dört karttan oluşan bir sistemin filtre/alıcı kartı.",
            "A fast-tuning cosite filter for 30–512 MHz; the filter/receive board of a four-board system."),
         items=[("Ayar süresi hedefi < 100 µs; ±%5 açıklıkta ≥ 55 dB bastırma", "Tuning time target < 100 µs; ≥ 55 dB rejection at ±5 % offset"),
                ("Yoğun ayarlı LC ağları ve kontrol arayüzü", "Dense tunable LC networks and control interface")],
         img="pcb-vuhf-csf.webp", cap=CAP),
    dict(id="vuhf-ics", area="pcb",
         tag="PCB · RF",
         h=("V/UHF uyarlamalı girişim giderici", "V/UHF adaptive interference canceller"),
         p=("İki antenli uyarlamalı girişim giderme sistemi: RF ön uç, taşıyıcı kart ve kutu içi entegrasyon.",
            "A two-antenna adaptive interference cancellation system: RF front end, carrier board and in-enclosure integration."),
         items=[("92–106 dB bastırma (algoritma benzetimi), NF 5.9 dB", "92–106 dB cancellation (algorithm simulation), NF 5.9 dB"),
                ("14 LVDS çifti; bölmeli kutu, kablolama ve konnektör yerleşimi", "14 LVDS pairs; partitioned enclosure, cabling and connector layout")],
         img="pcb-vuhf-ics-kutu.webp", cap=("Kutu içi 3B montaj · Rezona'da paylaşıldı", "3D enclosure assembly · shared on Rezona")),
    dict(id="olcum", area="olcum",
         tag=t("Ölçüm · Python", "Test · Python"),
         h=("Ölçüm otomasyonu ve kalibrasyon araçları", "Test automation and calibration tooling"),
         p=("Laboratuvar cihazlarını tek bir Python test tezgahında toplayan, sanal DUT ile cihaz olmadan da koşabilen ölçüm altyapısı.",
            "A measurement framework that brings lab instruments into one Python test bench and can also run without hardware against a virtual DUT."),
         items=[("SCPI/pyvisa sürücüleri: VNA, spektrum analizörü, sinyal üreteci, güç ölçer, DC kaynak; güvenlik kilitleri",
                 "SCPI/pyvisa drivers: VNA, spectrum analyser, signal generator, power meter, DC supply; safety interlocks"),
                ("scikit-rf ile çok hatlı NIST TRL on-wafer kalibrasyonu ve IEEE P370 2×Thru de-embedding",
                 "Multiline NIST TRL on-wafer calibration and IEEE P370 2×Thru de-embedding with scikit-rf"),
                ("Ölçüm belirsizlik bütçesi, gereksinim izlenebilirliği ve otomatik test raporu",
                 "Measurement uncertainty budget, requirement traceability and automatic test reports")]),
    dict(id="crpa", area="anten",
         tag=t("Anten · Dizi işleme", "Antenna · Array processing"),
         h=("GNSS CRPA anti-jam araştırma hattı", "GNSS CRPA anti-jam research pipeline"),
         p=("Kontrollü alım örüntülü (CRPA) GNSS antenleri için tarayıcıda çalışan araştırma tezgahı: araştırmadan sonuca yedi istasyonda algoritma, dizilim ve senaryo karşılaştırması.",
            "An in-browser research bench for controlled reception pattern (CRPA) GNSS antennas: seven stations from research to result, comparing algorithms, array geometries and threat scenarios."),
         items=[("22 algoritmalık kütüphane: PI, MVDR/SMI, LCMV, GSC, LMS/NLMS/RLS, STAP ve diğerleri; kaynak ve karmaşıklık künyesiyle",
                 "A 22-algorithm library: PI, MVDR/SMI, LCMV, GSC, LMS/NLMS/RLS, STAP and more, each with sources and complexity"),
                ("Dizilim araştırması, patern stüdyosu ve adım adım hesap izi",
                 "Array geometry study, pattern studio and a step-by-step calculation trace"),
                ("Senaryo kurucu, güç muhasebesi ve algoritma × dizilim karşılaştırma matrisi",
                 "Scenario builder, power accounting and an algorithm × array comparison matrix")],
         link="https://dorukyldn.github.io/crpa/"),
    dict(id="crpa-lab", area="anten",
         tag=t("Anten · Dizi işleme", "Antenna · Array processing"),
         h=("CRPA anti-jam laboratuvarı", "CRPA anti-jam lab"),
         p=("Araştırma hattının ilk sürümü: CRPA algoritmalarını adım adım anlatan ve etkileşimli olarak benzeten eğitim laboratuvarı.",
            "The first version of the pipeline: a teaching lab that explains CRPA algorithms step by step and simulates them interactively."),
         items=[("Güç inversiyonu (PI), MVDR ve SMI ışın biçimlendirme", "Power inversion (PI), MVDR and SMI beamforming"),
                ("LMS / NLMS / RLS uyarlamalı algoritmalar, yakınsama karşılaştırması", "LMS / NLMS / RLS adaptive algorithms and convergence comparison"),
                ("Uzay-zaman uyarlamalı işleme (STAP) ve örüntü/sıfır görselleştirme", "Space-time adaptive processing (STAP) and pattern/null visualisation")],
         link="https://dorukyldn.github.io/crpa/lab/"),
    dict(id="quantum", area="quantum",
         tag="Quantum RF",
         h=("Kuantum Tezgahı", "Quantum Bench"),
         p=("Süperiletken qubit donanımını VNA, Smith abağı, spektrum analizörü ve osiloskop ekranlarında anlatan, tarayıcıda çalışan iki dilli eğitim portalı.",
            "A bilingual, in-browser teaching portal that explains superconducting qubit hardware on the screens of RF instruments: VNA, Smith chart, spectrum analyser and oscilloscope."),
         items=[("Qubit = doğrusal olmayan endüktörlü LC tankı; rezonatör S21'i ile dispersif okuma",
                 "A qubit as an LC tank with a nonlinear inductor; dispersive readout through a resonator's S21"),
                ("Smith abağında Qi/Qe ayrımı, 20 ns kapı dalga şekilleri, T1 = Q faktörü, T2 = faz gürültüsü",
                 "Separating Qi/Qe on the Smith chart, 20 ns gate waveforms, T1 as a Q factor, T2 as phase noise"),
                ("Kriyostat link bütçesi, birkaç fotonluk alıcı, frekans çoğullamalı okuma, kablolama darboğazı",
                 "Cryostat link budget, few-photon receivers, frequency-multiplexed readout, the wiring bottleneck")],
         link="https://dorukyldn.github.io/quantum/"),
    dict(id="jarvis", area="ai",
         tag=t("Yazılım · Yapay zeka", "Software · AI"),
         h=("Jarvis AI ve HoloJarvis", "Jarvis AI and HoloJarvis"),
         p=("Yerel çalışan, araç kullanabilen kişisel bir yapay zeka asistanı ve el hareketleriyle kontrol edilen 3B mühendislik modelleri.",
            "A locally running, tool-using personal AI assistant, and 3D engineering models controlled by hand gestures."),
         items=[("Jarvis AI: LangGraph ReAct ajanı, Qdrant vektör hafıza (RAG), FastMCP araç sistemi, Ollama ile yerel model",
                 "Jarvis AI: LangGraph ReAct agent, Qdrant vector memory (RAG), FastMCP tool system, local models via Ollama"),
                ("HoloJarvis: MediaPipe el takibi + Three.js; patlatılmış 3B modeller (faz dizisi, VNA, reflektör anten…)",
                 "HoloJarvis: MediaPipe hand tracking + Three.js; exploded 3D models (phased array, VNA, reflector antenna…)"),
                ("Faz dizisi modelinde gerçek dizi faktörüyle ışın yönlendirme ve grating lob gösterimi",
                 "Beam steering with the exact array factor, including grating lobes, in the phased-array model")]),
]

AREA_TITLES = {a[0]: (a[1], a[2]) for a in AREAS}
AREA_TITLES["ai"] = ("Yazılım ve yapay zeka", "Software & AI")

POST = dict(
    url="blog/faz-dizisi-grating-lob.html",
    title=("Faz dizili antenlerde eleman aralığı ve grating lob",
           "Element spacing and grating lobes in phased arrays"),
    date=("14 Aralık 2026", "14 December 2026"), read=("6 dk okuma", "6 min read"),
    lead=("Dizi tasarlarken eleman aralığını neden yarım dalga boyunun biraz altında tutarız? Tarama açısı, grating lob ve dizi faktörü üzerinden kısa bir bakış.",
          "Why do we keep element spacing just under half a wavelength? A short look at scan angle, grating lobes and the array factor."),
    tags=("phased-array", "antenna", "array-factor"),
)
sys.path.insert(0, str(ROOT / "_araclar"))
from yazilar import POSTS  # noqa: E402
import og as OG  # noqa: E402
OG.make("assets/og/site.png", "RF, mikrodalga ve RFIC tasarımı: dalgadan silikona", "Sabahattin Doruk Yıldön")
ALL_POSTS = POSTS + [POST]


def post_item(r="", P=POST):
    return f"""<li>
  <div class="meta">{t(*P["date"])} · {t(*P["read"])}</div>
  <a class="title" href="{r}{P["url"]}">{t(*P["title"])}</a>
  <p>{t(*P["lead"])}</p>
</li>"""


def post_list(r="", n=None):
    return "\n".join(post_item(r, P) for P in ALL_POSTS[:n])


SCOPE_HTML = f"""<div class="scope" role="img" aria-label="Canlı faz dizisi ışın örüntüsü / Live phased-array beam pattern">
  <div class="label">{t("16 ELEMAN · d = λ/2 · CANLI", "16 ELEMENTS · d = λ/2 · LIVE")}</div>
  <canvas id="beam"></canvas>
  <div class="readout"><div>{t("Tarama açısı", "Scan angle")}<b class="c" id="r-theta">0.0°</b></div><div>{t("Faz adımı", "Phase step")}<b id="r-phase">0.0°</b></div><div>{t("Örüntü", "Pattern")}<b>10 dB/{t("halka", "ring")}</b></div></div>
</div>"""


# IEEE yayınları (Crossref ile doğrulandı, 2026-12-14)
CO = '<b>S. D. Yıldön</b> ' + t("ve ortak yazarlar", "and co-authors")
PUBS = [
    ("A 3.3–3.8 GHz High-Efficiency Doherty Power Amplifier for Sub-6 GHz Air and Space Communication Transmitters",
     CO,
     "11th Int. Conf. on Recent Advances in Air and Space Technologies (RAST), 2026", "10.1109/RAST69551.2026.11672551"),
    ("Designing and Realization of Switched Filterbank for Transmit Systems at UHF/VHF",
     CO,
     "International Symposium ELMAR, Zadar, 2024", ""),
    ("Designing of Harmonics Filter for Radio Systems at 30–49 MHz",
     CO,
     "10th Int. Conf. on Recent Advances in Air and Space Technologies (RAST), 2023", "10.1109/RAST57548.2023.10197917"),
    ("High Attenuation Lumped Element Band-Stop Filter Design Using Resonator Tuning Method",
     CO,
     "IEEE 2nd Ukrainian Microwave Week (UkrMW), 2022", "10.1109/UkrMW58013.2022.10037173"),
    ("A 24 GHz RFIC Power Amplifier Design in 0.25-µm GaAs pHEMT Process",
     CO,
     "30th Signal Processing and Communications Applications Conf. (SIU), 2022", "10.1109/SIU55565.2022.9864767"),
]


def pubs_html():
    return '<ul class="pubs">' + "".join(
        f'<li><div class="pv">{v}</div><div class="pt">{f'<a href="https://doi.org/{d}">{ti}</a>' if d else ti}</div><div class="pa">{a}</div></li>'
        for ti, a, v, d in PUBS) + "</ul>"


def project_block(p, r=""):
    items = "".join(f"<li>{t(a, e)}</li>" for a, e in p["items"])
    fig = ""
    if p.get("img"):
        fig = (f'<figure><img src="{r}assets/img/{p["img"]}" alt="{p["h"][1]}" loading="lazy">'
               f'<figcaption>{t(*p["cap"])}</figcaption></figure>')
    link = ""
    if p["id"] in ("pa24", "dsa50", "spdt165"):
        link = f'<p class="detail-link"><a class="btn ghost" href="{p["id"]}.html">{t("Ayrıntılar, grafikler ve öğrendiklerim →", "Details, plots and lessons →")}</a></p>'
    if p.get("link"):
        link = f'<p style="margin-top:14px"><a class="btn ghost" href="{p["link"]}">{t("Portala git →", "Open the portal →")}</a></p>'
    if p.get("scope"):
        fig = SCOPE_HTML + SCOPE_JS
    cls = "project" if fig else "project noimg"
    return f"""<section class="{cls}" id="{p["id"]}">
<div>
<div class="tag">{p["tag"]}</div>
<h3>{t(*p["h"])}</h3>
{f"<p>{t(*p['p'])}</p>" if p["p"][0] else ""}
{f"<ul>{items}</ul>" if items else ""}
{link}
</div>
{fig}
</section>"""



def smith_svg():
    import cmath, math
    S = 200  # radius in px, centre at (S,S)
    def P(g): return f"{S + S*g.real:.1f},{S - S*g.imag:.1f}"
    out = [f'<svg class="smith" viewBox="-20 -20 {2*S+40} {2*S+40}" role="img" aria-label="Smith abağı / Smith chart">',
           f'<defs><clipPath id="uc"><circle cx="{S}" cy="{S}" r="{S}"/></clipPath></defs>',
           f'<circle cx="{S}" cy="{S}" r="{S}" class="sm-o"/>', '<g clip-path="url(#uc)" class="sm-g">']
    for r in (0.2, 0.5, 1, 2, 5):
        out.append(f'<circle cx="{S + S*r/(1+r):.1f}" cy="{S}" r="{S/(1+r):.1f}"/>')
    for x in (0.2, 0.5, 1, 2, 5):
        for sg in (1, -1):
            out.append(f'<circle cx="{2*S}" cy="{S - sg*S/x:.1f}" r="{S/x:.1f}"/>')
    out.append(f'<line x1="0" y1="{S}" x2="{2*S}" y2="{S}"/></g>')
    # sweep of a series RLC load seen through a short line: a believable S11 loop
    pts = []
    for i in range(241):
        f = 0.35 + 1.3*i/240
        zl = 0.5 + 1j*0.35*(f - 1/f)
        z1, bl = 0.72, math.pi/2*f
        tn = math.tan(bl)
        z = z1*(zl + 1j*z1*tn)/(z1 + 1j*zl*tn)
        pts.append((z - 1)/(z + 1))
    d = "M" + " L".join(P(g) for g in pts)
    out.append(f'<path id="s11" d="{d}" class="sm-t"/>')
    gm = min(pts, key=abs)
    out.append(f'<circle cx="{S}" cy="{S}" r="4" class="sm-c"/>')
    out.append(f'<text x="{S+10}" y="{S-10}" class="sm-l">50 Ω</text>')
    out.append(f'<text x="{S + S*pts[-1].real + 10:.1f}" y="{S - S*pts[-1].imag:.1f}" class="sm-l a">S11</text>')
    out.append('<circle r="7" class="sm-m"><animateMotion dur="7s" repeatCount="indefinite"><mpath href="#s11"/></animateMotion></circle>')
    out.append('</svg>')
    return "".join(out)

# ---------------------------------------------------------------- ana sayfa
SCOPE_JS = r"""<script>{
const cv=document.getElementById('beam');const ctx=cv.getContext('2d');
const N=16,d=0.5;const rd=matchMedia('(prefers-reduced-motion: reduce)').matches;
const oT=document.getElementById('r-theta'),oP=document.getElementById('r-phase');
let W=0,H=0,dpr=1;
function size(){dpr=Math.min(2,window.devicePixelRatio||1);W=cv.clientWidth;H=cv.clientHeight;cv.width=W*dpr;cv.height=H*dpr;ctx.setTransform(dpr,0,0,dpr,0,0)}
const ro=new ResizeObserver(()=>{size();if(rd)draw(0.35)});ro.observe(cv);
function af(th,t0){const psi=2*Math.PI*d*(Math.sin(th)-Math.sin(t0));const den=N*Math.sin(psi/2);
 if(Math.abs(den)<1e-9)return 1;return Math.abs(Math.sin(N*psi/2)/den)}
function draw(t0){
 ctx.clearRect(0,0,W,H);
 const cx=W/2,cy=H*0.80,R=Math.min(W*0.40,H*0.70);
 ctx.lineWidth=1;
 for(let k=1;k<=4;k++){ctx.strokeStyle='rgba(255,255,255,'+(k==4?.28:.12)+')';ctx.beginPath();ctx.arc(cx,cy,R*k/4,Math.PI,2*Math.PI);ctx.stroke()}
 ctx.font='11px "JetBrains Mono",monospace';ctx.fillStyle='rgba(255,255,255,.7)';ctx.textAlign='center';
 for(let a=-90;a<=90;a+=30){const r=a*Math.PI/180;ctx.strokeStyle='rgba(255,255,255,.10)';ctx.beginPath();ctx.moveTo(cx,cy);
  ctx.lineTo(cx+R*Math.sin(r),cy-R*Math.cos(r));ctx.stroke();ctx.fillText(a+'°',cx+(R+16)*Math.sin(r),cy-(R+16)*Math.cos(r)+4)}
 
 ctx.beginPath();
 for(let i=0;i<=360;i++){const th=-Math.PI/2+Math.PI*i/360;let g=20*Math.log10(Math.max(af(th,t0),1e-4));g=Math.max(g,-40);
  const r=R*(1+g/40);const x=cx+r*Math.sin(th),y=cy-r*Math.cos(th);i?ctx.lineTo(x,y):ctx.moveTo(x,y)}
 ctx.closePath();ctx.fillStyle='rgba(255,255,255,.10)';ctx.fill();
 ctx.strokeStyle='#ffffff';ctx.lineWidth=2;ctx.stroke();
 ctx.strokeStyle='rgba(255,90,54,.95)';ctx.setLineDash([4,5]);ctx.lineWidth=1.2;ctx.beginPath();ctx.moveTo(cx,cy);
 ctx.lineTo(cx+R*1.02*Math.sin(t0),cy-R*1.02*Math.cos(t0));ctx.stroke();ctx.setLineDash([]);
 const step=2*Math.PI*d*Math.sin(t0);const ew=Math.min(18,(W*0.8)/N-4);const x0=cx-(N*(ew+4))/2;
 for(let n=0;n<N;n++){let ph=((-n*step)%(2*Math.PI)+2*Math.PI)%(2*Math.PI);const h=6+18*ph/(2*Math.PI);
  ctx.fillStyle='hsl('+(8+ph/(2*Math.PI)*30)+',100%,'+(55+15*ph/(2*Math.PI))+'%)';ctx.fillRect(x0+n*(ew+4),cy+22,ew,h)}
 if(oT){oT.textContent=(t0*180/Math.PI).toFixed(1)+'°';oP.textContent=(step*180/Math.PI).toFixed(1)+'°'}
}
size();
if(rd){draw(0.35)}else{const t1=performance.now();(function loop(now){draw(Math.sin((now-t1)/2600)*0.95);requestAnimationFrame(loop)})(t1)}
}</script>"""

feat_cards = "\n".join(
    f'<div class="card">{f"""<div class="fig" style="background-image:url(assets/img/{p["img"]})"></div>""" if p.get("img") else ""}'
    f'<div class="tag">{p["tag"]}</div><h3><a href="projeler/index.html#{p["id"]}">{t(*p["h"])}</a></h3>{f"<p>{t(*p['p'])}</p>" if p["p"][0] else ""}</div>'
    for p in PROJECTS if p["id"] in ("pa24", "dsa50", "spdt165", "vuhf-ics"))
area_cards = "\n".join(
    f'<div class="card">'
    f'<h3><a href="projeler/index.html#{a[0]}">{t(a[1], a[2])}</a></h3><p>{t(a[3], a[4])}</p></div>' for a in AREAS)

home = f"""<section class="hero"><div class="hero-in">
<div>
  <p class="who"><img src="assets/img/doruk.webp" alt="" width="48" height="48"><span><b>Sabahattin Doruk Yıldön</b><br>{t("RF / mikrodalga ve RFIC tasarım mühendisi", "RF / microwave and RFIC design engineer")}</span></p>
  {b("h1", "Dalgadan <em>silikona.</em>", "From wave <em>to silicon.</em>")}
  {b("p", "mm-dalga çipler, RF kartlar ve faz dizili anten sistemleri tasarlıyorum. Şematikten DRC temiz layout'a, ölçüm tezgahından süperiletken qubit'lerin RF tarafına kadar.",
     "I design mm-wave chips, RF boards and phased-array antenna systems. From schematic to DRC-clean layout, from the test bench to the RF side of superconducting qubits.", 'class="lead"')}
  <div class="cta"><a class="btn" href="projeler/index.html">{t("Projeleri gör", "See the work")} →</a><a class="btn ghost" href="mailto:{EMAIL}">{t("İletişime geç", "Get in touch")}</a></div>
  <ul class="chips"><li>SiGe BiCMOS</li><li>GaAs pHEMT</li><li>openEMS</li><li>ngspice · Xyce</li><li>KLayout</li><li>KiCad</li><li>pyvisa</li></ul>
</div>
<div class="hero-art">{smith_svg()}</div>
</div>
</section>

<section class="band">
<h2 class="section-title">{t("Çalışma alanları", "Disciplines")}</h2>
<p class="section-sub">{t("Silikondan sisteme altı alan, tek akış.", "Six disciplines, one flow from silicon to system.")}</p>
<div class="cards">{area_cards}</div>
<div class="stats">
  <div><b>200 GHz</b><span>{t("D-bant SPDT ile ulaşılan en yüksek frekans", "highest band reached, with a D-band SPDT")}</span></div>
  <div><b>4</b><span>{t("açık PDK'da RFIC tasarımı (SG13G2)", "RFIC designs in an open PDK (SG13G2)")}</span></div>
  <div><b>{t("5 yıl", "5 yrs")}</b><span>{t("sektörde HF'den 40 GHz'e aktif ve pasif mikrodalga tasarımı", "of industry work in active and passive microwave design, HF to 40 GHz")}</span></div>
  <div><b>5</b><span>{t("IEEE konferans bildirisi", "IEEE conference papers")}</span></div>
</div>
</section>

<section class="band">
<h2 class="section-title">{t("Öne çıkan işler", "Selected work")}</h2>
<p class="section-sub">{t("Sayılar benzetim sonucudur; ayrıntılar proje sayfasında.", "Numbers are simulation results; details on the projects page.")}</p>
<div class="cards two">{feat_cards}</div>
<p style="margin-top:20px"><a class="btn ghost" href="projeler/index.html">{t("Tüm projeler →", "All projects →")}</a></p>
</section>

<section class="band">
<h2 class="section-title">{t("IEEE yayınları", "IEEE publications")}</h2>
<p class="section-sub">{t("Güç yükselteçleri, filtreler ve RFIC üzerine konferans bildirileri.", "Conference papers on power amplifiers, filters and RFICs.")}</p>
{pubs_html()}
</section>

<section class="band">
<h2 class="section-title">{t("Yazılar", "Writing")}</h2>
<ul class="post-list">
{post_list("", 3)}
</ul>
<p><a href="blog/index.html">{t("Tüm yazılar →", "All posts →")}</a></p>
</section>
"""
page("index.html", ("Doruk Yıldön · RF ve RFIC tasarımı", "Doruk Yıldön · RF and RFIC design"),
     "RF, mikrodalga, RFIC, faz dizisi, PCB, ölçüm otomasyonu ve kuantum RF / RF, RFIC, phased arrays, PCB, test automation and quantum RF.",
     home)

# ---------------------------------------------------------------- projeler
order = ["rfic", "anten", "pcb", "olcum", "quantum", "ai"]
toc = "".join(f'<a href="#{k}">{t(*AREA_TITLES[k])}</a>' for k in order)
secs = []
for k in order:
    ps = [p for p in PROJECTS if p["area"] == k]
    secs.append(f'<h2 class="area-title" id="{k}">{t(*AREA_TITLES[k])}</h2>\n' + "\n".join(project_block(p, "../") for p in ps))
proj = f"""<div class="page-head">
<h1 class="page-title">{t("Pro<em>jeler</em>", "Pro<em>jects</em>")}</h1>
{b("p", "Sayılar aksi yazılmadıkça benzetim sonucudur (ölçüm değil). Açık PDK projeleri IHP SG13G2 ile, yalnız açık kaynak araçlarla yapıldı. RF tasarımı (kaskad bütçe, frekans planı, LO zinciri) RFIC ve PCB projelerinin içinde.",
   "Unless stated otherwise, numbers are simulation results, not measurements. Open-PDK projects use IHP SG13G2 and open-source tools only. RF design work (cascade budgets, frequency planning, LO chains) sits inside the RFIC and PCB projects.", 'class="intro"')}
</div>
<nav class="jump" id="rf">{toc}</nav>
{chr(10).join(secs)}
"""
page("projeler/index.html", ("Projeler · Doruk Yıldön", "Projects · Doruk Yıldön"), "Projeler / Projects", proj, "projeler")

# ---------------------------------------------------------------- hakkımda
SKILLS = [
    (("RFIC", "RFIC"), "LNA, PA, SPDT/SP4T, DSA, VVA, Gilbert mixer, LO multipliers, bandgap, DAC; SiGe BiCMOS (IHP SG13G2), GaAs pHEMT"),
    (("EM ve pasifler", "EM & passives"), "openEMS, Sonnet/HFSS/CST setup, inductors/transformers/baluns, Wilkinson & Wei-Chi combiners, S-parameter post-processing, vector fitting"),
    (("Devre benzetimi", "Circuit simulation"), "AWR Microwave Office, Cadence, ngspice, Xyce (harmonic balance), Qucs-S; load-pull, PVT and Monte Carlo"),
    (("IC layout ve doğrulama", "IC layout & verification"), "KLayout, magic, DRC/LVS/PEX, pad ring, GSG pads, MPW die assembly"),
    (("Aktif RF", "Active RF"), "PAs (Doherty, LDMOS, GaN, GaAs pHEMT), LNAs, mixers, RF switches, PLL synthesizers"),
    (("Pasif mikrodalga", "Passive microwave"), "Wilkinson dividers (equal/unequal, multisection), couplers, diplexers, cavity/helical/lumped filters, band-stop & harmonic filters, switched filter banks, multicouplers"),
    (("Dijital ve gömülü", "Digital & embedded"), "Verilog, iverilog, yosys, SPI/register maps, FPGA, STM32 C firmware"),
    (("PCB", "PCB"), "Altium Designer, KiCad 10, stackup, controlled impedance, GCPW, Gerber/BOM/PnP, STEP"),
    (("Ölçüm", "Test"), "Rohde & Schwarz VNA (automated array phase calibration), 2.92 mm up to 40 GHz, spectrum analyser, P1dB/IP3/harmonics, NF and power measurements, SCPI/pyvisa, scikit-rf, TRL / P370 de-embedding"),
    (("Yazılım", "Software"), "MATLAB / Simulink, Python (NumPy, SciPy, scikit-rf, matplotlib), JavaScript, Three.js, LangGraph, MCP"),
]
skills = "".join(f"<tr><th>{t(*k)}</th><td>{v}</td></tr>" for k, v in SKILLS)
li_side = (f'<a href="{LINKEDIN}">LinkedIn</a>' if LINKEDIN else '<span class="placeholder">LinkedIn</span>')
about = f"""<div class="page-head">
<h1 class="page-title">{t("Hakkım<em>da</em>", "Ab<em>out</em>")}</h1>
</div>
<div class="about">
<aside>
  <img class="avatar" src="assets/img/doruk.webp" alt="Sabahattin Doruk Yıldön">
  <div class="side-card">Sabahattin Doruk Yıldön<br>RF/RFIC Design Engineer<br>{t("İstanbul, Türkiye", "Istanbul, Türkiye")}<br><br>
  <a href="mailto:{EMAIL}">{EMAIL}</a><br>{li_side}<br><a href="https://github.com/dorukyldn">github.com/dorukyldn</a></div>
</aside>
<div class="prose">
{b("p", "HF'den 40 GHz'e kadar aktif ve pasif mikrodalga devre ve sistem tasarımında 5 yıllık sektör deneyimim var. Donanımı benzetimden ölçüme, doğrulamaya ve üretime kadar götürüyorum: güç yükselteçleri (Doherty, LDMOS, GaN, GaAs pHEMT RFIC), frekans sentezleyiciler, filtreler ve güç bölücü ağları. VNA, spektrum analizörü ve sinyal üreteciyle yoğun laboratuvar deneyimim, faz dizilerinin otomatik faz kalibrasyonu ve verim odaklı layout incelemesi de buna dahil.",
   "I have five years of industry experience in active and passive microwave circuit and system design from HF up to 40 GHz, taking hardware from simulation through measurement, validation and production: power amplifiers (Doherty, LDMOS, GaN, GaAs pHEMT RFIC), frequency synthesis, filters and power-division networks. That includes extensive lab work with VNAs, spectrum analysers and signal generators, automated phase calibration of phased arrays, and yield-driven layout review.")}
{b("p", "RF ve mikrodalga donanımı tasarlıyorum: çip üstü mm-dalga devreler, RF kartlar ve faz dizili anten sistemleri. Kart seviyesindeki RF tasarımla çip üstü devre tasarımı arasındaki köprü en çok ilgimi çeken yer. Açık kaynak EDA araçlarıyla (ngspice, Xyce, openEMS, KLayout) tasarımdan layout'a kadar tekrar üretilebilir akışlar kurmayı seviyorum.",
   "I design RF and microwave hardware: on-chip mm-wave circuits, RF boards and phased-array antenna systems. The bridge between board-level RF and on-chip circuit design is what interests me most. I like building reproducible schematic-to-layout flows with open-source EDA tools (ngspice, Xyce, openEMS, KLayout).")}
{b("p", "Son dönemde süperiletken qubit donanımının RF tarafıyla da ilgileniyorum ve bunu RF mühendislerine anlatan iki dilli bir portal hazırladım.",
   "Lately I have also been working on the RF side of superconducting qubit hardware, and built a bilingual portal that explains it to RF engineers.")}
<h2>{t("Deneyim", "Experience")}</h2>
<div class="exp">
<h3>{t("Haz 2026 – günümüz", "Jun 2026 – present")} <span>· {t("İstanbul", "Istanbul")}</span></h3>
<ul>
<li>{t("Beamformer IC değerlendirme kartı testleri: kanal seviyesinde kazanç ve faz karakterizasyonu", "Evaluation-board testing of beamformer ICs: channel-level gain and phase characterisation")}</li>
<li>{t("Faz dizili anten sistemlerinin donanım entegrasyonu, teslim ve müşteri kabulüne kadar", "Hardware integration of phased-array antenna systems through delivery and customer acceptance")}</li>
<li>{t("VNA ile otomatik dizi faz kalibrasyonu ve dizi seviyesinde RF doğrulama", "Automated array phase calibration with a VNA and array-level RF validation")}</li>
</ul>
<h3>{t("Tem – Eyl 2025", "Jul – Sep 2025")}</h3>
<ul>
<li>{t("Sıkı elektriksel ve mekanik şartnamelere uyan multikuplörler, kavite ve helisel filtreler", "Multicouplers, cavity and helical filters to strict electrical and mechanical specifications")}</li>
<li>{t("AR-GE ile üretim arasında köprü (DFM): verim ve tekrarlanabilirlik için layout incelemesi, montaj hattı geri bildirimiyle tasarım değişiklikleri", "R&D-to-production bridge (DFM): layout review for yield and repeatability, design changes from assembly-line feedback")}</li>
</ul>
<h3>{t("Oca 2022 – Oca 2025", "Jan 2022 – Jan 2025")} <span>· {t("2021'de stajyer", "intern in 2021")}</span></h3>
<ul>
<li>{t("18–40 GHz MMIC sürücü yükselteç (2.92 mm): kazanç 20 ±1.5 dB, OP1dB 21 dBm, VSWR < 1.5:1, NF 4 dB", "18–40 GHz MMIC driver amplifier (2.92 mm): gain 20 ±1.5 dB, OP1dB 21 dBm, VSWR < 1.5:1, NF 4 dB")}</li>
<li>{t("10–40 GHz çok kademeli 2 yollu Wilkinson bölücü: araya girme kaybı < 0.8 dB, izolasyon > 25 dB", "10–40 GHz multisection 2-way Wilkinson divider: insertion loss < 0.8 dB, isolation > 25 dB")}</li>
<li>{t("100 W AB sınıfı LDMOS PA (20–500 MHz): P1dB > 100 W, harmonikler < −30 dBc, kazanç düzlüğü ±0.5 dB; 2 W dengeli LDMOS PA (HF/VHF)", "100 W class-AB LDMOS PA (20–500 MHz): P1dB > 100 W, harmonics < −30 dBc, gain flatness ±0.5 dB; 2 W balanced LDMOS PA (HF/VHF)")}</li>
<li>{t("2–3000 MHz PLL frekans sentezleyici: faz gürültüsü < −100 dBc/Hz @ 10 kHz", "2–3000 MHz PLL synthesizer: phase noise < −100 dBc/Hz @ 10 kHz")}</li>
<li>{t("Faz kararlı anten dağıtım sistemi (2–3000 MHz): faz farkı ≤ 2°, genlik dengesizliği ≤ 0.3 dB, izolasyon > 35 dB", "Phase-stable antenna distribution system (2–3000 MHz): phase difference ≤ 2°, amplitude imbalance ≤ 0.3 dB, isolation > 35 dB")}</li>
<li>{t("50 W PIN diyotlu anahtarlı filtre bankası (< 100 ns), 1×8 multikuplör (20–1000 MHz), VHF röle ön ucu, 20–200 MHz fiber optik RF linki", "50 W PIN-diode switched filter bank (< 100 ns), 1×8 multicoupler (20–1000 MHz), VHF repeater front end, 20–200 MHz fibre-optic RF link")}</li>
</ul>
</div>
<h2>{t("Eğitim", "Education")}</h2>
<p><b>{t("Yüksek lisans", "MSc")}</b>, {t("Elektrik-Elektronik Müh., Yeditepe Üniversitesi", "Electrical & Electronics Eng., Yeditepe University")} · 2023 – 2026<br>
{t("Tez", "Thesis")}: <i>Wilkinson Power Divider Design for X-Band Space Communication</i> ({t("tasarım, üretim ve VNA ölçümü; savunma Ekim 2026", "design, fabrication and VNA characterisation; defence October 2026")})</p>
<p><b>{t("Lisans", "BSc")}</b>, {t("Elektrik-Elektronik Müh., Yeditepe Üniversitesi", "Electrical & Electronics Eng., Yeditepe University")} · 2015 – 2021<br>
{t("Tez", "Thesis")}: <i>A 24 GHz RFIC Power Amplifier Design in 0.25-µm GaAs pHEMT Process</i> ({t("TÜBİTAK 2209 destekli", "supported by TÜBİTAK 2209")})</p>
<h2>{t("Diller", "Languages")}</h2>
<p>{t("Türkçe (ana dil) · İngilizce (akıcı) · Almanca (başlangıç)", "Turkish (native) · English (fluent) · German (beginner)")}</p>
<h2>{t("Yetkinlikler ve araçlar", "Skills & tools")}</h2>
<table class="skills">{skills}</table>
<h2>{t("IEEE yayınları", "IEEE publications")}</h2>
{pubs_html()}
<h2>{t("Hazırlanan makaleler", "Papers in preparation")}</h2>
<ul>
<li>{t("24 GHz SiGe HBT güç yükselteci, açık PDK ile", "24 GHz SiGe HBT power amplifier in an open PDK")}</li>
<li>{t("DC–50 GHz 6-bit dijital adımlı zayıflatıcı", "DC–50 GHz 6-bit digital step attenuator")}</li>
<li>{t("165 GHz SPDT anahtarının açık kaynak akışla yeniden üretimi", "Open-source reproduction of a 165 GHz SPDT switch")}</li>
</ul>
</div>
</div>"""
page("hakkimda.html", ("Hakkımda · Doruk Yıldön", "About · Doruk Yıldön"), "Hakkımda / About", about, "hakkimda")

# ---------------------------------------------------------------- blog
blog = f"""<div class="page-head"><h1 class="page-title">Bl<em>og</em></h1>
{b("p", "RF, anten, IC ve PCB tasarımı üzerine teknik notlar.", "Technical notes on RF, antenna, IC and PCB design.", 'class="intro"')}</div>
<div class="tags" style="margin:0 0 22px">{"".join(f'<a href="etiket/{x}.html">#{x}</a>' for x in sorted({x for P in ALL_POSTS for x in P["tags"]}))}</div>
<ul class="post-list">
{post_list("../")}
</ul>"""
page("blog/index.html", ("Blog · Doruk Yıldön", "Blog · Doruk Yıldön"), "Blog", blog, "blog")

KATEX = """<link rel="stylesheet" href="../assets/katex/katex.min.css">
<script defer src="../assets/katex/katex.min.js"></script>
<script defer src="../assets/katex/contrib/auto-render.min.js"
  onload="renderMathInElement(document.body,{delimiters:[{left:'$$',right:'$$',display:true},{left:'\\\\(',right:'\\\\)',display:false}]})"></script>
"""
svg = (ROOT / "assets/dizi-faktoru.svg").read_text()
eq_af = r"$$|AF(\theta)| = \left|\frac{\sin(N\psi/2)}{N\sin(\psi/2)}\right|, \qquad \psi = \frac{2\pi d}{\lambda}\left(\sin\theta - \sin\theta_0\right)$$"
eq_g = r"$$\sin\theta_g = \sin\theta_0 \mp \frac{\lambda}{d}$$"
eq_c = r"$$\frac{d}{\lambda} < \frac{1}{1 + |\sin\theta_{\max}|}$$"
tags = " ".join(f'<a href="etiket/{x}.html">#{x}</a>' for x in POST["tags"])

TR_BODY = rf"""<p>Faz dizili bir antende ışını elektronik olarak yönlendirmek için her elemana kademeli bir faz kayması uygularız. Bu esneklik bedava değil: elemanlar arasındaki mesafe <em>d</em> fazla açılırsa, ana ışının yanında ona eşit büyüklükte istenmeyen ışınlar ortaya çıkar. Bunlara <b>grating lob</b> denir.</p>
<h2 id="af">Dizi faktörü</h2>
<p>Uniform genlikli, \(N\) elemanlı doğrusal bir dizinin \(\theta_0\) yönüne taranmış dizi faktörü:</p>
{eq_af}
<p>Payda \(\psi = 2\pi m\) (\(m\) tamsayı) olduğu her noktada sıfırlanır ve dizi faktörü yeniden 1'e çıkar. \(m=0\) ana ışındır; \(m \neq 0\) çözümleri görünür bölgeye (\(|\sin\theta| \le 1\)) düşerse grating lob oluşur.</p>
<h2 id="kosul">Grating lob koşulu</h2>
<p>\(m = \pm 1\) için grating lobun yönü:</p>
{eq_g}
<p>Bunun görünür bölgenin dışında kalması için, en kötü tarama açısı \(\theta_{{\max}}\) için:</p>
{eq_c}
<div class="callout"><b>Kural:</b> Geniş açılı tarama yapacaksan \(d\) yarım dalga boyuna yaklaşır. \(\pm 60^\circ\) tarama için sınır \(d/\lambda \approx 0.536\), \(\pm 45^\circ\) için \(\approx 0.586\).</div>
<h2 id="ornek">Sayısal örnek</h2>
<p>16 elemanlı uniform bir diziyi \(45^\circ\) yönüne taradığımızı düşünelim. Grafik, iki eleman aralığı için normalize dizi faktörünü gösteriyor (eleman örüntüsü dahil değil).</p>
<figure>{svg}<figcaption>Şekil 1. 16 elemanlı dizi, \(\theta_0 = 45^\circ\). \(d = 0.7\lambda\) için yaklaşık \(-46^\circ\)'de ana ışınla eşit seviyede grating lob oluşuyor.</figcaption></figure>
<table><thead><tr><th>d / λ</th><th>Grating lob (θ₀ = 45°)</th><th>Yorum</th></tr></thead><tbody>
<tr><td>0.50</td><td>yok</td><td>±90°'ye kadar güvenli</td></tr>
<tr><td>0.586</td><td>tam −90°'de</td><td>45° tarama için sınır</td></tr>
<tr><td>0.70</td><td>≈ −46°</td><td>görünür bölgede, kabul edilemez</td></tr></tbody></table>
<p>Hesap: \(\sin\theta_g = \sin 45^\circ - 1/0.7 \approx -0.72\), yani \(\theta_g \approx -46^\circ\).</p>
<h2 id="pratik">Pratikte neye dikkat ediyoruz</h2>
<ul>
<li><b>En yüksek frekans belirler.</b> Bant genişse koşulu bandın üst ucundaki \(\lambda\) ile kontrol et.</li>
<li><b>Eleman örüntüsü yardımcı olur ama kurtarmaz.</b> Elemanın kazancı geniş açılarda düşer; grating lobu bastırır ama yok etmez.</li>
<li><b>Aralığı küçültmenin de bedeli var.</b> Daha sık eleman; daha fazla kanal, güç ve daha sıkışık bir PCB demek. Beamformer IC başına kanal sayısı ve ısı yoğunluğu doğrudan etkilenir.</li>
<li><b>Tarama kaybı ve karşılıklı kuplaj.</b> Küçük aralıkta kuplaj artar, aktif yansıma katsayısı taramayla değişir. Bunu ancak tam dalga EM benzetimi (sonsuz dizi / Floquet hücresi) gösterir.</li>
</ul>
<blockquote>Grafik ideal izotropik elemanlarla hesaplanmış bir ön tahmindir; gerçek tasarımda eleman örüntüsü ve kuplaj EM benzetimiyle eklenmelidir.</blockquote>"""

EN_BODY = rf"""<p>To steer the beam of a phased array electronically we apply a progressive phase shift across the elements. That freedom has a price: if the element spacing <em>d</em> grows too large, extra beams as strong as the main beam appear. These are <b>grating lobes</b>.</p>
<h2 id="af-en">Array factor</h2>
<p>For a uniformly excited linear array of \(N\) elements steered to \(\theta_0\):</p>
{eq_af}
<p>The denominator vanishes whenever \(\psi = 2\pi m\) (\(m\) an integer), and the array factor returns to 1. \(m=0\) is the main beam; if any \(m \neq 0\) solution falls inside visible space (\(|\sin\theta| \le 1\)), a grating lob appears.</p>
<h2 id="kosul-en">Grating-lobe condition</h2>
<p>For \(m = \pm 1\) the grating lobe points to:</p>
{eq_g}
<p>Keeping it out of visible space for the worst-case scan angle \(\theta_{{\max}}\) requires:</p>
{eq_c}
<div class="callout"><b>Rule:</b> for wide-angle scanning, \(d\) approaches half a wavelength. The limit is \(d/\lambda \approx 0.536\) for \(\pm 60^\circ\) scan and \(\approx 0.586\) for \(\pm 45^\circ\).</div>
<h2 id="ornek-en">Worked example</h2>
<p>Take a 16-element uniform array steered to \(45^\circ\). The plot shows the normalised array factor for two spacings (element pattern not included).</p>
<figure>{svg}<figcaption>Figure 1. 16-element array, \(\theta_0 = 45^\circ\). With \(d = 0.7\lambda\) a full-size grating lobe appears near \(-46^\circ\).</figcaption></figure>
<table><thead><tr><th>d / λ</th><th>Grating lobe (θ₀ = 45°)</th><th>Comment</th></tr></thead><tbody>
<tr><td>0.50</td><td>none</td><td>safe up to ±90°</td></tr>
<tr><td>0.586</td><td>exactly at −90°</td><td>limit for 45° scan</td></tr>
<tr><td>0.70</td><td>≈ −46°</td><td>in visible space, unacceptable</td></tr></tbody></table>
<p>From the formula: \(\sin\theta_g = \sin 45^\circ - 1/0.7 \approx -0.72\), so \(\theta_g \approx -46^\circ\).</p>
<h2 id="pratik-en">What matters in practice</h2>
<ul>
<li><b>The highest frequency sets the limit.</b> For a wide band, check the condition at the top-of-band \(\lambda\).</li>
<li><b>The element pattern helps but does not save you.</b> Element gain rolls off at wide angles and attenuates the grating lobe without removing it.</li>
<li><b>Tighter spacing has a cost.</b> More elements mean more channels, more power and a denser PCB; channels per beamformer IC and heat density follow directly.</li>
<li><b>Scan loss and mutual coupling.</b> Coupling grows at small spacing and the active reflection coefficient changes with scan. Only full-wave EM simulation (infinite array / Floquet cell) shows this.</li>
</ul>
<blockquote>The plot is an early estimate with ideal isotropic elements; a real design must add the element pattern and coupling from EM simulation.</blockquote>"""

article = f"""<article>
<header class="post-header">
  <div class="meta">{t(*POST["date"])} · {t(*POST["read"])}</div>
  <h1>{t(*POST["title"])}</h1>
  <p class="lead">{t(*POST["lead"])}</p>
  <div class="tags">{tags}</div>
</header>
<nav class="toc tr"><strong>İçindekiler</strong><ol>
<li><a href="#af">Dizi faktörü</a></li><li><a href="#kosul">Grating lob koşulu</a></li><li><a href="#ornek">Sayısal örnek</a></li><li><a href="#pratik">Pratikte neye dikkat ediyoruz</a></li></ol></nav>
<nav class="toc en"><strong>Contents</strong><ol>
<li><a href="#af-en">Array factor</a></li><li><a href="#kosul-en">Grating-lobe condition</a></li><li><a href="#ornek-en">Worked example</a></li><li><a href="#pratik-en">What matters in practice</a></li></ol></nav>
<div class="prose tr">{TR_BODY}</div>
<div class="prose en">{EN_BODY.replace('aria-label="16 elemanlı dizide 45 derece taramada dizi faktörü"', 'aria-label="Array factor of a 16-element array steered to 45 degrees"').replace("θ (derece)", "θ (degrees)")}</div>
<p class="meta">{t("Grafik <code>web/_araclar/dizi_faktoru_svg.py</code> ile üretildi.", "Plot generated with <code>web/_araclar/dizi_faktoru_svg.py</code>.")}</p>
<div class="post-nav"><a href="index.html">{t("← Tüm yazılar", "← All posts")}</a><a href="#">{t("Başa dön ↑", "Back to top ↑")}</a></div>
</article>"""
page(POST["url"], (POST["title"][0] + " · Doruk Yıldön", POST["title"][1] + " · Doruk Yıldön"), POST["lead"][0], article, "blog", KATEX,
     og=OG.make("assets/og/" + POST["url"].split("/")[-1].replace(".html", ".png"), POST["title"][0], "Blog · " + POST["date"][0]), og_type="article")

# ---------------------------------------------------------------- yeni yazılar
for P in POSTS:
    ptags = " ".join(f'<a href="etiket/{x}.html">#{x}</a>' for x in P["tags"])
    toc_tr = "".join(f'<li><a href="#{a}">{l}</a></li>' for a, l in P["toc_tr"])
    toc_en = "".join(f'<li><a href="#{a}">{l}</a></li>' for a, l in P["toc_en"])
    art = f"""<article>
<header class="post-header">
  <div class="meta">{t(*P["date"])} · {t(*P["read"])}</div>
  <h1>{t(*P["title"])}</h1>
  <p class="lead">{t(*P["lead"])}</p>
  <div class="tags">{ptags}</div>
</header>
<nav class="toc tr"><strong>İçindekiler</strong><ol>{toc_tr}</ol></nav>
<nav class="toc en"><strong>Contents</strong><ol>{toc_en}</ol></nav>
<div class="prose tr">{P["tr"]}</div>
<div class="prose en">{P["en"]}</div>
<div class="post-nav"><a href="index.html">{t("← Tüm yazılar", "← All posts")}</a><a href="#">{t("Başa dön ↑", "Back to top ↑")}</a></div>
</article>"""
    page(P["url"], (P["title"][0] + " · Doruk Yıldön", P["title"][1] + " · Doruk Yıldön"), P["lead"][0], art, "blog", KATEX,
         og=OG.make("assets/og/" + P["url"].split("/")[-1].replace(".html", ".png"), P["title"][0], "Blog · " + P["date"][0]), og_type="article")

# ---------------------------------------------------------------- RSS
from xml.sax.saxutils import escape as _x  # noqa: E402
PUBDATE = "Mon, 14 Dec 2026 09:00:00 +0300"
items = "".join(
    f"""
  <item>
    <title>{_x(P["title"][0])}</title>
    <link>{SITE}{P["url"]}</link>
    <guid isPermaLink="true">{SITE}{P["url"]}</guid>
    <pubDate>{P.get("pub", PUBDATE)}</pubDate>
    <description>{_x(P["lead"][0] + " / " + P["lead"][1])}</description>
  </item>""" for P in ALL_POSTS)
(ROOT / "feed.xml").write_text(f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
<channel>
  <title>Doruk Yıldön · Blog</title>
  <link>{SITE}blog/</link>
  <atom:link href="{SITE}feed.xml" rel="self" type="application/rss+xml"/>
  <description>RF, anten, IC ve PCB tasarımı üzerine teknik notlar / Technical notes on RF, antenna, IC and PCB design.</description>
  <language>tr</language>{items}
</channel>
</rss>
""")

# ---------------------------------------------------------------- araçlar
TOOLS = [
    ("araclar/hesap/", t("Hesap makinesi", "Calculator"),
     ("RF hesap makinesi", "RF calculator"),
     ("Mikroşerit ve topraklı CPW hat genişliği, VSWR · RL · |Γ| dönüşümü, güç birimleri ve Friis/IP3 kaskad bütçe tablosu.",
      "Microstrip and grounded-CPW line width, VSWR · RL · |Γ| conversion, power units and a Friis/IP3 cascade budget table.")),
    ("araclar/smith/", t("Etkileşimli", "Interactive"),
     ("Canlı Smith abağı", "Live Smith chart"),
     ("Yükü abak üzerinde sürükle; yansıma, VSWR ve iki L-ağı çözümü eleman değerleriyle anında hesaplanır, eşleme yolu abağa çizilir.",
      "Drag the load on the chart; reflection, VSWR and both L-network solutions with component values update instantly, with the matching path drawn.")),
    ("araclar/analog/", t("Ders eşlikçisi", "Lecture companion"),
     ("Analog Tezgâhı", "Analog Bench"),
     ("Razavi Elektronik 1–2 derslerine bağlı dokuz modül: diyot, tek transistörlü katlar, kaskod, ayna ve diferansiyel çift, frekans cevabı, geri besleme, kararlılık, op-amp uygulamaları ve iki katlı op-amp.",
      "Nine modules tied to Razavi's Electronics 1–2 lectures: diodes, single-transistor stages, cascode, mirror and differential pair, frequency response, feedback, stability, op-amp applications and a two-stage op-amp.")),
    ("araclar/rfic/", t("Ders eşlikçisi", "Lecture companion"),
     ("RFIC Tezgâhı", "RFIC Bench"),
     ("CMOS RF Entegre Devreler dersinin 40 bölümüne bağlı on iki modül: iletim hattı, empedans uydurma, RLC tankı, spiral endüktör, f<sub>T</sub> ve geniş bant, LNA, mikser, LC VCO, PLL, fractional-N, güç kuvvetlendiricisi ve alıcı bütçesi.",
      "Twelve modules tied to all 40 lectures of the CMOS RF Integrated Circuits course: transmission lines, matching, RLC tank, spiral inductor, f<sub>T</sub> and wideband, LNA, mixer, LC VCO, PLL, fractional-N, power amplifier and receiver budget.")),
    ("araclar/mikrodalga/", t("Ders eşlikçisi", "Lecture companion"),
     ("Mikrodalga Tezgâhı", "Microwave Bench"),
     ("Mikrodalga Mühendisliği dersinin 54 bölümüne bağlı on dört modül: düzlem dalga, polarizasyon, arayüz ve katman, hat parametreleri, empedans dönüşümü, çok parçalı uydurma, mikroşerit, Smith abağı, dalga kılavuzu, ağ parametreleri, rezonatörler, bölücü ve kuplörler, Luneburg merceği ve kablosuz bağlantı.",
      "Fourteen modules tied to all 54 lectures of the Microwave Engineering course: plane waves, polarization, interfaces and layers, line parameters, impedance transformation, multisection matching, microstrip, Smith chart, waveguides, network parameters, resonators, dividers and couplers, the Luneburg lens and the wireless link.")),
    ("araclar/pa/", t("Ders eşlikçisi", "Lecture companion"),
     ("PA Tezgâhı", "PA Bench"),
     ("Güç kuvvetlendiricisi serisinin 22 dersine bağlı on altı modül: iletim açısı, F, E ve J sınıfları, yük çekme, transistör seçimi, geniş bant uyum, Doherty, LMBA, outphasing, zarf izleme, ön bozma, dağıtılmış PA, nötrleme, kazanç zinciri ve dizi.",
      "Sixteen modules tied to all 22 lectures of the power amplifier series: conduction angle, classes F, E and J, load pull, device choice, broadband matching, Doherty, LMBA, outphasing, envelope tracking, predistortion, distributed amplifiers, neutralization, gain chains and arrays.")),
    ("araclar/pa-yapilari/", t("Benzetimli portal", "Portal with simulation"),
     ("PA Yapıları Portalı", "PA Architecture Portal"),
     ("Elli dört güç kuvvetlendirici yapısı: Doherty, LMBA, outphasing, zarf izleme, dalga şekli sınıfları, birleştirme ve doğrusallaştırma. Her birinde canlı blok diyagramı, sayfada çalışan benzetim, karşılaştırma ve yayın sonuçları.",
      "Fifty-four power amplifier architectures: Doherty, LMBA, outphasing, envelope tracking, waveform classes, combining and linearization. Each has a live block diagram, a simulation running in the page, comparison and published results.")),
    ("araclar/pll/", t("Ders eşlikçisi", "Lecture companion"),
     ("PLL Tezgâhı", "PLL Bench"),
     ("65 PLL ders notuna bağlı 22 etkileşimli modül: titreme, kilitlenme ve çekme, faz algılayıcılar, yük pompalı döngü tasarımı, örnekleme sınırı, ölü bölge, referans çıkıntısı, gürültü bütçesi, halka osilatör, besleme düzenleyicisi, TDC, sayısal ve karma PLL, delta-sigma DAC.",
      "Twenty-two interactive modules tied to 65 PLL lecture notes: jitter, locking and pull-in, phase detectors, charge-pump loop design, sampling limit, dead zone, reference spurs, noise budget, ring oscillator, supply regulator, TDC, digital and hybrid PLLs, delta-sigma DAC.")),
    ("araclar/anten/", t("Ders eşlikçisi", "Lecture companion"),
     ("Anten Tezgâhı", "Antenna Bench"),
     ("57 anten ders notuna bağlı 29 etkileşimli modül: bağlantı bütçesi, hüzme ve yönlülük, polarizasyon, dipol, monopol, halka ve yarık antenler, diziler, mikroşerit yamalar, heliks, horn, Yagi, log-periyodik dizi, köşe reflektör, parabol ve ölçüm.",
      "Twenty-nine interactive modules tied to 57 antenna lecture notes: link budget, beam and directivity, polarization, dipole, monopole, loop and slot antennas, arrays, microstrip patches, helix, horn, Yagi, log-periodic array, corner reflector, parabolic dish and measurement.")),
    ("araclar/kriyo/", t("Ders eşlikçisi", "Lecture companion"),
     ("Kriyojenik Tezgâhı", "Cryogenic Bench"),
     ("68 kriyojenik elektronik dersine bağlı 35 etkileşimli modül: taşıyıcı donması, kuantum kuyusu, soğukta eşik gerilimi ve eşik altı eğim, hareketlilik, gürültü, ADC, okuma zinciri, salıngaç, kübit kapıları, çoklama, hata düzeltme, spin okuma, FDSOI ve nano levha transistörler.",
      "Thirty-five interactive modules tied to 68 cryogenic electronics lectures: carrier freeze-out, quantum wells, threshold voltage and subthreshold slope in the cold, mobility, noise, ADC, readout chain, oscillator, qubit gates, multiplexing, error correction, spin readout, FDSOI and nanosheet transistors.")),
    ("araclar/kuantum/", t("Ders eşlikçisi", "Lecture companion"),
     ("Kuantum Devre Tezgâhı", "Quantum Circuit Bench"),
     ("57 kuantum devre, rezonatör ve optomekanik dersine bağlı 36 etkileşimli modül: Rabi sürüşü, yankı dizileri, transmon, kübit okuma, dağıtıcı kayma, rezonatör ölçümü ve daire uydurma, parametrik yükselteç, optik yay, yan bant soğutması ve Wigner haritası.",
      "Thirty-six interactive modules tied to 57 quantum circuit, resonator and optomechanics lectures: Rabi drive, echo sequences, transmon, qubit readout, dispersive shift, resonator measurement and circle fitting, parametric amplifier, optical spring, sideband cooling and the Wigner map.")),
    ("araclar/transistor/", t("Ders eşlikçisi", "Lecture companion"),
     ("Transistör Tezgâhı", "Transistor Bench"),
     ("60 mikrodalga transistörü dersine bağlı 38 etkileşimli modül: Johnson sınırı, kuantum kuyusu, GaN elektron gazı, Gunn ve IMPATT diyotları, MESFET, HEMT, akım çökmesi, alan plakası, LDMOS, HBT, Smith abağı, çip üstü bobin, ped ayıklama ve kalibrasyon.",
      "Thirty-eight interactive modules tied to 60 microwave transistor lectures: the Johnson limit, quantum wells, the GaN electron gas, Gunn and IMPATT diodes, MESFET, HEMT, current collapse, field plates, LDMOS, HBT, the Smith chart, on-chip inductors, pad de-embedding and calibration.")),
    ("araclar/faz-dizisi/", t("Etkileşimli", "Interactive"),
     ("Faz dizisi oyun alanı", "Phased-array playground"),
     ("Eleman sayısı, aralık, tarama açısı ve genlik ağırlığıyla oyna; dizi faktörü, HPBW, yan lob ve grating lob canlı izlenir.",
      "Play with element count, spacing, scan angle and taper; watch the array factor, HPBW, sidelobes and grating lobes live.")),
    ("araclar/rf-atolyesi/", t("Etkileşimli · Türkçe", "Interactive · Turkish"),
     ("RF Atölyesi", "RF Workshop"),
     ("P1dB, IP3, gürültü figürü, dinamik aralık, VNA, Smith abağı, PLL ve kalifikasyon üzerine cevaplı soru kartları; rastgele sayılarla adım adım çözülen hesap pratikleri; VNA ve spektrum analizörü blok şemaları ve Smith abağında empedans eşleme aracı. İlerleme tarayıcıda saklanır.",
      "Question cards with worked answers on P1dB, IP3, noise figure, dynamic range, VNA, Smith chart, PLL and qualification; calculation drills with random numbers and step-by-step solutions; VNA and spectrum analyser block diagrams and a Smith-chart matching tool. Progress is kept in your browser.")),
    ("araclar/ate-rehber/", t("Görsel rehber · Türkçe", "Visual guide · Turkish"),
     ("ATE Görsel Rehber", "ATE Visual Guide"),
     ("Tezgâhta ölçülen bir RF çipin üretimde saniyeler içinde nasıl test edildiği, on iki çizimle: test hücresi, wafer sort ve final test, loadboard, kalibrasyon, tezgâh–ATE korelasyonu, guardband, GR&R, multisite, beamformer testi ve verim.",
      "How an RF chip measured on the bench is tested in seconds in production, in twelve drawings: test cell, wafer sort and final test, loadboard, calibration, bench–ATE correlation, guardband, GR&R, multisite, beamformer testing and yield.")),
    ("crpa/", t("Araştırma tezgâhı", "Research bench"),
     ("GNSS CRPA Anti-Jam Araştırma Hattı", "GNSS CRPA Anti-Jam Research Line"),
     ("Kontrollü alım örüntülü (CRPA) GNSS antenleri için araştırma tezgâhı: 22 algoritmalık kütüphane, dizilim araştırması ve araştırmadan sonuca yedi istasyon.",
      "A research bench for controlled reception pattern (CRPA) GNSS antennas: a 22-algorithm library, array-geometry study and seven stations from research to result.")),
    ("crpa/lab/", t("Benzetim laboratuvarı", "Simulation lab"),
     ("CRPA Anti-Jam Laboratuvarı", "CRPA Anti-Jam Lab"),
     ("Araştırma hattının ilk sürümü: PI, MVDR/SMI, LMS/NLMS/RLS ve STAP algoritmalarını adım adım anlatan ve etkileşimli olarak benzeten eğitim laboratuvarı.",
      "The first version of the pipeline: a teaching lab that explains PI, MVDR/SMI, LMS/NLMS/RLS and STAP step by step and simulates them interactively.")),
]
tool_cards = "\n".join(card(tag, f'<a href="../{href}">{t(*h)}</a>', t(*pp)) for href, tag, h, pp in TOOLS)
tools = f"""<div class="page-head">
<h1 class="page-title">{t("Ara<em>çlar</em>", "To<em>ols</em>")}</h1>
{b("p", "Tarayıcıda çalışan etkileşimli çalışma araçları ve benzetim tezgâhları. Kurulum gerekmez; veriler yalnız tarayıcınızda kalır. Değerler öğretim amaçlı örnektir.",
   "Interactive study tools and simulation benches that run in the browser. Nothing to install; data stays in your browser. Values are illustrative examples.", 'class="intro"')}
</div>
<div class="cards two" style="margin-top:32px">{tool_cards}</div>"""
page("araclar/index.html", ("Araçlar · Doruk Yıldön", "Tools · Doruk Yıldön"), "Araçlar / Tools", tools, "araclar")
import etkilesimli as EK  # noqa: E402
page("araclar/hesap/index.html", ("RF hesap makinesi · Doruk Yıldön", "RF calculator · Doruk Yıldön"),
     "Mikroşerit/GCPW hat genişliği, VSWR, güç birimleri ve kaskad bütçe hesaplayıcısı.", EK.hesap(t, b), "araclar")
page("araclar/smith/index.html", ("Canlı Smith abağı · Doruk Yıldön", "Live Smith chart · Doruk Yıldön"),
     "Sürüklenebilir Smith abağı ve L-ağı empedans eşleme hesaplayıcısı.", EK.smith(t, b), "araclar")
page("araclar/faz-dizisi/index.html", ("Faz dizisi oyun alanı · Doruk Yıldön", "Phased-array playground · Doruk Yıldön"),
     "Doğrusal faz dizisi için etkileşimli dizi faktörü, hüzme genişliği ve grating lob aracı.", EK.dizi(t, b), "araclar")
import analog as AN  # noqa: E402
page("araclar/analog/index.html", ("Analog Tezgâhı · Doruk Yıldön", "Analog Bench · Doruk Yıldön"),
     "Razavi Elektronik 1-2 derslerine bağlı etkileşimli analog devre modülleri: tek transistörlü katlar, akım aynası, diferansiyel çift, frekans cevabı, geri besleme, kararlılık, iki katlı op-amp.", AN.tezgah(t, b), "araclar")
import rfic_tezgah as RT  # noqa: E402
page("araclar/rfic/index.html", ("RFIC Tezgâhı · Doruk Yıldön", "RFIC Bench · Doruk Yıldön"),
     "CMOS RF Entegre Devreler derslerine bağlı etkileşimli modüller: iletim hattı, empedans uydurma, RLC tankı, spiral endüktör, fT ve geniş bant, LNA, mikser, LC VCO, PLL, fractional-N, güç kuvvetlendiricisi, alıcı bütçesi.", RT.tezgah(t, b), "araclar")
import mikrodalga_tezgah as MT  # noqa: E402
page("araclar/mikrodalga/index.html", ("Mikrodalga Tezgâhı · Doruk Yıldön", "Microwave Bench · Doruk Yıldön"),
     "Mikrodalga Mühendisliği derslerine bağlı etkileşimli modüller: düzlem dalga, polarizasyon, arayüz, iletim hattı, çok parçalı uydurma, mikroşerit, Smith abağı, dalga kılavuzu, ağ parametreleri, rezonatörler, bölücü ve kuplörler, Luneburg merceği, kablosuz bağlantı.", MT.tezgah(t, b), "araclar")
import pa_tezgah as PT  # noqa: E402
page("araclar/pa/index.html", ("PA Tezgâhı · Doruk Yıldön", "PA Bench · Doruk Yıldön"),
     "Güç kuvvetlendiricisi derslerine bağlı etkileşimli modüller: A, AB, B, C, E, F ve J sınıfları, yük çekme, transistör seçimi, geniş bant uyum, Doherty, LMBA, outphasing, zarf izleme, ön bozma, dağıtılmış PA, nötrleme, kazanç zinciri, dizi ve EIRP.", PT.tezgah(t, b), "araclar")
import pa_yapilari as PY  # noqa: E402
page("araclar/pa-yapilari/index.html", ("PA Yapıları Portalı · Doruk Yıldön", "PA Architecture Portal · Doruk Yıldön"),
     "Elli dört güç kuvvetlendirici yapısı canlı blok diyagramı ve devre benzetimiyle: Doherty, LMBA, outphasing, zarf izleme, E ve F sınıfları, dağıtılmış ve birleştirmeli PA, doğrusallaştırma, karşılaştırma ve yayın sonuçları.", PY.tezgah(t, b), "araclar")
import pll_tezgah as PL  # noqa: E402
page("araclar/pll/index.html", ("PLL Tezgâhı · Doruk Yıldön", "PLL Bench · Doruk Yıldön"),
     "PLL derslerine bağlı etkileşimli modüller: titreme, kilitlenme, frekans yakalama, faz algılayıcılar, yük pompalı döngü tasarımı, ölü bölge, referans çıkıntısı, gürültü bütçesi, halka osilatör, TDC, sayısal ve karma PLL, delta-sigma DAC.", PL.tezgah(t, b), "araclar")
import anten_tezgah as AT  # noqa: E402
page("araclar/anten/index.html", ("Anten Tezgâhı · Doruk Yıldön", "Antenna Bench · Doruk Yıldön"),
     "Anten derslerine bağlı etkileşimli modüller: bağlantı bütçesi, yönlülük, polarizasyon, dipol, monopol, halka, yarık, diziler, mikroşerit yama, heliks, horn, Yagi, log-periyodik dizi, köşe reflektör, parabol ve ölçüm.", AT.tezgah(t, b), "araclar")
import kriyo_tezgah as KT  # noqa: E402
page("araclar/kriyo/index.html", ("Kriyojenik Tezgâhı · Doruk Yıldön", "Cryogenic Bench · Doruk Yıldön"),
     "Kriyojenik elektronik derslerine bağlı etkileşimli modüller: taşıyıcı donması, kuantum kuyusu, eşik gerilimi, eşik altı eğim, hareketlilik, gürültü, soğuk ADC, okuma zinciri, kübit kapıları, çoklama, hata düzeltme, spin okuma ve FDSOI.", KT.tezgah(t, b), "araclar")
import kuantum_tezgah as QT  # noqa: E402
page("araclar/kuantum/index.html", ("Kuantum Devre Tezgâhı · Doruk Yıldön", "Quantum Circuit Bench · Doruk Yıldön"),
     "Kuantum devre, rezonatör ve optomekanik derslerine bağlı etkileşimli modüller: Rabi sürüşü, transmon, kübit okuma, dağıtıcı kayma, rezonatör ölçümü, daire uydurma, parametrik yükselteç, optik yay, yan bant soğutması ve Wigner haritası.", QT.tezgah(t, b), "araclar")
import transistor_tezgah as TT  # noqa: E402
page("araclar/transistor/index.html", ("Transistör Tezgâhı · Doruk Yıldön", "Transistor Bench · Doruk Yıldön"),
     "Mikrodalga transistörleri derslerine bağlı etkileşimli modüller: Johnson sınırı, kuantum kuyusu, GaN elektron gazı, mikrodalga diyotları, MESFET, HEMT, akım çökmesi, alan plakası, LDMOS, HBT, Smith abağı, çip üstü bobin, ped ayıklama ve kalibrasyon.", TT.tezgah(t, b), "araclar")
_css = (ROOT / "assets/site.css").read_text()
if "/* pa yapıları portalı */" not in _css:
    (ROOT / "assets/site.css").write_text(_css.rstrip() + "\n\n" + PY.CSS)
_css = (ROOT / "assets/site.css").read_text()
if "/* mikrodalga tezgahı */" not in _css:
    (ROOT / "assets/site.css").write_text(_css.rstrip() + "\n" + MT.CSS)
_css = (ROOT / "assets/site.css").read_text()
if "/* rfic tezgahı */" not in _css:
    (ROOT / "assets/site.css").write_text(_css.rstrip() + "\n" + RT.CSS)
_css = (ROOT / "assets/site.css").read_text()
if "/* analog tezgahı */" not in _css:
    (ROOT / "assets/site.css").write_text(_css.rstrip() + "\n" + AN.CSS)
_css = (ROOT / "assets/site.css").read_text()
if "/* etkileşimli araçlar */" not in _css:
    (ROOT / "assets/site.css").write_text(_css.rstrip() + "\n" + EK.CSS)

# ---------------------------------------------------------------- proje detay sayfaları
import proje_detay as PD  # noqa: E402
_css = (ROOT / "assets/site.css").read_text()
if "/* proje detay v2 */" not in _css:
    (ROOT / "assets/site.css").write_text(_css.rstrip() + "\n" + PD.CSS)
for P in PROJECTS:
    if P["id"] not in PD.IDS:
        continue
    _tr, _en = PD.BODY[P["id"]]
    toc_tr = "".join(f'<li><a href="#{a}">{x}</a></li>' for a, x, _ in PD.TOC[P["id"]])
    toc_en = "".join(f'<li><a href="#{a}">{y}</a></li>' for a, _, y in PD.TOC[P["id"]])
    art = f"""<article>
<header class="post-header">
  <div class="meta"><a href="index.html">{t("← Projeler", "← Projects")}</a> · {P["tag"]}</div>
  <h1>{t(*P["h"])}</h1>
  {f'<p class="lead">{t(*P["p"])}</p>' if P["p"][0] else ""}
</header>
<nav class="toc tr"><strong>İçindekiler</strong><ol>{toc_tr}</ol></nav>
<nav class="toc en"><strong>Contents</strong><ol>{toc_en}</ol></nav>
<div class="prose tr">{_tr}</div>
<div class="prose en">{_en}</div>
<div class="post-nav"><a href="index.html">{t("← Tüm projeler", "← All projects")}</a><a href="#">{t("Başa dön ↑", "Back to top ↑")}</a></div>
</article>"""
    page(f"projeler/{P['id']}.html", (P["h"][0] + " · Doruk Yıldön", P["h"][1] + " · Doruk Yıldön"), P["p"][0] or P["h"][0], art, "projeler",
         og=OG.make(f"assets/og/proje-{P['id']}.png", P["h"][0], "Proje · " + P["tag"].replace("<span class=\"tr\">", "").split("<")[0]), og_type="article")

nf = f"""<h1 class="page-title">{t("Sayfa bulunamadı", "Page not found")}</h1>
<p>{t("Aradığın sayfa yok ya da taşınmış.", "The page you are looking for does not exist or has moved.")} <a href="/">{t("Ana sayfa", "Home")}</a></p>"""
page("404.html", ("Sayfa bulunamadı", "Page not found"), "404", nf)
import sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import ders_notlari
ders_notlari.build(page, t, b, KATEX)
# ---------------------------------------------------------------- etiket sayfaları
for tag in sorted({x for P in ALL_POSTS for x in P["tags"]}):
    lst = "\n".join(post_item("../../", P) for P in ALL_POSTS if tag in P["tags"])
    body = f"""<div class="page-head"><h1 class="page-title">#{tag}</h1>
{b("p", "Bu etiketi taşıyan yazılar.", "Posts with this tag.", 'class="intro"')}</div>
<ul class="post-list" style="margin-top:28px">
{lst}
</ul>
<p><a href="../index.html">{t("← Tüm yazılar", "← All posts")}</a></p>"""
    page(f"blog/etiket/{tag}.html", (f"#{tag} · Blog", f"#{tag} · Blog"), f"#{tag}", body, "blog")

# ---------------------------------------------------------------- arama
ARA_JS = r"""<script>{
const q=document.getElementById('q'),out=document.getElementById('res'),info=document.getElementById('info');
{const u=new URLSearchParams(location.search).get('q');if(u)q.value=u}
const norm=s=>(s||'').toLocaleLowerCase('tr').replace(/ı/g,'i').normalize('NFD').replace(/[\u0300-\u036f]/g,'');
const K={blog:['Yazı','Post'],ders:['Ders notu','Lecture note'],proje:['Proje','Project'],sayfa:['Sayfa','Page']};
let D=[];const lang=()=>document.documentElement.dataset.lang==='en'?1:0;
const esc=s=>s.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
function snip(x,w){const n=norm(x),i=n.indexOf(w);if(i<0)return esc(x.slice(0,160))+'…';const a=Math.max(0,i-70);return(a?'…':'')+esc(x.slice(a,i))+'<mark>'+esc(x.slice(i,i+w.length))+'</mark>'+esc(x.slice(i+w.length,i+w.length+110))+'…'}
function run(){const ws=norm(q.value).split(/\s+/).filter(w=>w.length>1);history.replaceState(null,'',ws.length?'?q='+encodeURIComponent(q.value):location.pathname);
 if(!ws.length){out.innerHTML='';info.textContent='';return}
 const L=lang();const r=[];for(const d of D){const T=norm(d.t+' '+d.e),X=norm(d.x);let sc=0,ok=true;for(const w of ws){const a=T.includes(w),b=X.includes(w);if(!a&&!b){ok=false;break}sc+=(a?5:0)+(b?1:0)}if(ok)r.push([sc,d])}
 r.sort((a,b)=>b[0]-a[0]);info.textContent=L?r.length+' results':r.length+' sonuç';
 out.innerHTML=r.slice(0,40).map(([,d])=>`<li><div class="meta">${K[d.k][L]}</div><a class="title" href="../${d.u}">${esc(L?d.e:d.t)}</a><p>${snip(d.x,ws[0])}</p></li>`).join('')}
fetch('../assets/search.json').then(r=>r.json()).then(j=>{D=j;run()});
q.addEventListener('input',run);document.addEventListener('langchange',run);q.focus();
}</script>"""
ara = f"""<div class="page-head"><h1 class="page-title">{t("A<em>ra</em>", "Sea<em>rch</em>")}</h1>
{b("p", "Yazılarda, ders notlarında ve projelerde ara. Türkçe karakter yazmak zorunlu değil.", "Search posts, lecture notes and projects.", 'class="intro"')}</div>
<div class="search-box"><input id="q" type="search" autocomplete="off" placeholder="ör. Doherty, Smith, Wilkinson, NF…" aria-label="Ara / Search"><span id="info" class="meta"></span></div>
<ul class="post-list" id="res"></ul>{ARA_JS}"""
page("ara/index.html", ("Ara · Doruk Yıldön", "Search · Doruk Yıldön"), "Ara / Search", ara)

import re as _re  # noqa: E402
import arama  # noqa: E402
print("arama dizini:", arama.build(ROOT, PROJECTS, lambda x: _re.sub(r"<[^>]+>", " ", x)))
# ---------------------------------------------------------------- GoatCounter (çerezsiz ziyaretçi sayacı)
GC = '<script data-goatcounter="https://dorukyldn.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>'
for _h in ROOT.rglob("*.html"):
    if any(x in _h.parts for x in ("_araclar", "node_modules", ".git")):
        continue
    _s = _h.read_text(encoding="utf-8")
    if "data-goatcounter" in _s or "</head>" not in _s or "http-equiv=\"refresh\"" in _s:
        continue
    _h.write_text(_s.replace("</head>", GC + "\n</head>", 1), encoding="utf-8")

print("ok")
