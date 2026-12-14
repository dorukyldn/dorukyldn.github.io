# -*- coding: utf-8 -*-
"""Proje detay sayfaları (projeler/<id>.html): açık PDK RFIC projeleri.

Sayılar Doruk reposundaki proje kayıtlarından (docs/projeler/<proje>/) alınmıştır;
hepsi benzetim sonucudur, ölçüm değildir. Gizli bilgi (ürün adları, süreç adları,
ekip adları) yazılmaz.
"""


def fig(src, tr, en, w=None):
    st = f' style="max-width:{w}px"' if w else ""
    return (f'<figure><img src="../assets/img/{src}" alt="{en}" loading="lazy"{st}>'
            f'<figcaption><span class="tr">{tr}</span><span class="en">{en}</span></figcaption></figure>')


def table(head, rows):
    h = "".join(f"<th>{x}</th>" for x in head)
    b = "".join("<tr>" + "".join(f"<td>{x}</td>" for x in r) + "</tr>" for r in rows)
    return f'<div class="tbl"><table class="data"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'


# ------------------------------------------------------------------ PA24
PA24_TAB_TR = table(
    ["", "Lisans tezi (GaAs pHEMT)", "SG13G2 hedefi", "SG13G2 sonucu"],
    [["Kazanç", "8.1 dB", "≥ 10 dB", "10.4 dB"],
     ["OP1dB", "24.8 dBm", "≥ 22 dBm", "22.2 dBm"],
     ["Psat", "28.1 dBm", "—", "25.0 dBm"],
     ["PAE", "%37.3", "≥ %18", "%19.0"],
     ["Kararlılık", "—", "K, μ > 1 (0.1–100 GHz)", "K<sub>min</sub> 4.8, μ<sub>min</sub> 1.11"],
     ["Besleme", "V<sub>DS</sub> 8 V", "—", "V<sub>CC</sub> 2.5 V, kaskod"],
     ["Alan", "3.36 mm²", "≈ 3.1 mm²", "2.95 mm²"]])
PA24_TAB_EN = table(
    ["", "BSc thesis (GaAs pHEMT)", "SG13G2 target", "SG13G2 result"],
    [["Gain", "8.1 dB", "≥ 10 dB", "10.4 dB"],
     ["OP1dB", "24.8 dBm", "≥ 22 dBm", "22.2 dBm"],
     ["Psat", "28.1 dBm", "—", "25.0 dBm"],
     ["PAE", "37.3 %", "≥ 18 %", "19.0 %"],
     ["Stability", "—", "K, μ > 1 (0.1–100 GHz)", "K<sub>min</sub> 4.8, μ<sub>min</sub> 1.11"],
     ["Supply", "V<sub>DS</sub> 8 V", "—", "V<sub>CC</sub> 2.5 V, cascode"],
     ["Area", "3.36 mm²", "≈ 3.1 mm²", "2.95 mm²"]])

PA24_TR = f"""
<h2 id="ozet">Ne yapıldı</h2>
<p>Lisans tezimde 0.25 µm GaAs pHEMT süreciyle tasarladığım 24 GHz güç yükseltecini, herkese açık IHP SG13G2 SiGe BiCMOS PDK'sına taşıdım. Amaç yalnız "aynı devreyi başka süreçte çizmek" değildi: şematikten layout'a, EM'den harmonik denge doğrulamasına kadar bütün akışı yalnız açık kaynak araçlarla (ngspice, Xyce, openEMS, KLayout) kurup tekrar üretilebilir kılmaktı. Açık bir GaAs ya da GaN PDK olmadığı için hedef süreç SiGe oldu.</p>
{fig("proje/pa24-sema.webp", "(a) Dört hücreli PA: toplu elemanlı L-kesitli Wilkinson bölücü/birleştiriciler, çıkışta 2f0/3f0 tuzaklı birleştirici. (b) Kaskod PA hücresi.", "(a) Four-cell PA: lumped L-section Wilkinson splitters/combiners, output combiner with 2f0/3f0 traps. (b) Cascode PA cell.", 640)}
<h2 id="mimari">Mimari</h2>
<p>SiGe HBT'nin kırılma gerilimi GaAs pHEMT'ninkinden çok düşük; tezdeki 8 V besleme burada mümkün değil. Bu yüzden her hücre kaskod (ortak emetör + ortak baz) kuruldu ve V<sub>CC</sub> 2.5 V'ta tutuldu. Düşük gerilimde aynı gücü almak için akımı artırmak gerekir; bu da yük empedansını düşürür. Gücü dört hücreye bölüp tekrar birleştirmek, her hücrenin göreceği yükü makul bir seviyede tutuyor. Tezdeki tek hücre, 2-yollu ve 4-yollu ara adımları da aynı mantıkla ilerlemişti.</p>
{fig("pa24-layout.webp", "Layout: (a) tek hücre 395 × 655 µm, (b) 4-yollu PA 1815 × 1627 µm.", "Layout: (a) single cell 395 × 655 µm, (b) four-way PA 1815 × 1627 µm.")}
<h2 id="sonuc">Sonuçlar</h2>
<p>Bütün sayılar benzetimdir; pasifler (endüktörler, hatlar, giriş ağı) openEMS ile çıkarılmış EM modelleriyle devreye girdi.</p>
{PA24_TAB_TR}
{fig("proje/pa24-pinpout.webp", "Layout sonrası pasiflerle Pin–Pout, kazanç ve PAE (22/24/26 GHz).", "Pin–Pout, gain and PAE with post-layout passives (22/24/26 GHz).", 560)}
{fig("proje/pa24-sparam.webp", "Küçük işaret S-parametreleri ve 0.1–100 GHz kararlılık (μ, μ′).", "Small-signal S-parameters and 0.1–100 GHz stability (μ, μ′).")}
<h2 id="dogrulama">Bağımsız doğrulama</h2>
<p>Büyük işaret sonuçlarını ngspice transient ile aldıktan sonra aynı devreyi Xyce harmonik dengeyle (N = 5…11 harmonik taraması) yeniden koştum. Kazanç, OP1dB ve PAE iki yöntemde aynı çıktı; nokta nokta fark |ΔPout| ≤ 0.03 dB, |ΔPAE| ≤ 0.28 puan.</p>
{fig("proje/pa24-hb.webp", "Xyce harmonik denge ve transient karşılaştırması.", "Xyce harmonic balance vs transient.", 520)}
<h2 id="ogrendiklerim">Ne öğrendim</h2>
<ul>
<li><b>Birkaç pikohenri her şeyi değiştiriyor.</b> İlk layout'ta kolektör endüktörü ve besleme şeridi toplamda ≈ 91 pH çıktı; kazanç 9.8 dB'de, PAE %16.6'da kaldı. Endüktörü 188.8 µm'den 155.3 µm'ye kısaltmak (≈ 76 pH) üç hedefi birden sağladı. Dersi: layout'taki "küçük" bağlantı şeritlerini baştan devreye koymak.</li>
<li><b>EM modeli fiziksel olmalı.</b> Giriş ağının EM 2-port modeli 37–72 GHz'te pasif değildi (σ<sub>max</sub> 1.125). 24 GHz'te etkisiz görünse de geniş bant kararlılık taramasını bozabilirdi; pasiflik zorlanarak düzeltildi.</li>
<li><b>Self-heating transient'i yanıltabilir.</b> 3 ns'lik transient ile HB arasında kalan küçük fark, termal zaman sabitinden (≈ 5–7 ns) geliyordu; 30 ns'lik transient HB ile örtüştü.</li>
<li><b>İki simülatör aynı modeli farklı okuyabilir.</b> Xyce'taki HBT kartında aşırı faz (td) açık, ngspice'ta kapalıydı; karşılaştırmayı adil yapmak için ikisini eşitlemek gerekti.</li>
</ul>
<p>Açık PDK ile mm-dalga tasarım akışının genel resmi için: <a href="../blog/acik-pdk-mm-dalga.html">Açık PDK ile mm-dalga RFIC tasarımı</a>.</p>
"""

PA24_EN = f"""
<h2 id="ozet">What was done</h2>
<p>I ported the 24 GHz power amplifier from my BSc thesis, originally designed in a 0.25 µm GaAs pHEMT process, to the public IHP SG13G2 SiGe BiCMOS PDK. The point was not only to redraw the same circuit in another process: it was to build the whole flow, from schematic to layout and from EM to harmonic-balance verification, with open-source tools only (ngspice, Xyce, openEMS, KLayout) so that it can be reproduced. There is no open GaAs or GaN PDK, so the target process became SiGe.</p>
{fig("proje/pa24-sema.webp", "(a) Dört hücreli PA. (b) Kaskod PA hücresi.", "(a) Four-cell PA: lumped L-section Wilkinson splitters/combiners, output combiner with 2f0/3f0 traps. (b) Cascode PA cell.", 640)}
<h2 id="mimari">Architecture</h2>
<p>SiGe HBTs break down at much lower voltages than GaAs pHEMTs, so the 8 V supply of the thesis is not an option. Each cell is therefore a cascode (common emitter + common base) running from V<sub>CC</sub> = 2.5 V. Getting the same power at a lower voltage means more current and a lower load impedance; splitting the power across four cells and combining it again keeps the load each cell sees at a sensible level. The single-cell, two-way and four-way steps in the thesis followed the same logic.</p>
{fig("pa24-layout.webp", "Layout.", "Layout: (a) single cell 395 × 655 µm, (b) four-way PA 1815 × 1627 µm.")}
<h2 id="sonuc">Results</h2>
<p>All numbers are from simulation; the passives (inductors, lines, input network) enter the circuit as EM models extracted with openEMS.</p>
{PA24_TAB_EN}
{fig("proje/pa24-pinpout.webp", "Pin–Pout.", "Pin–Pout, gain and PAE with post-layout passives (22/24/26 GHz).", 560)}
{fig("proje/pa24-sparam.webp", "S-parametreler.", "Small-signal S-parameters and 0.1–100 GHz stability (μ, μ′).")}
<h2 id="dogrulama">Independent verification</h2>
<p>After getting the large-signal results with ngspice transient runs, I re-ran the same circuit with Xyce harmonic balance (sweeping N = 5…11 harmonics). Gain, OP1dB and PAE agree between the two methods; point by point |ΔPout| ≤ 0.03 dB and |ΔPAE| ≤ 0.28 points.</p>
{fig("proje/pa24-hb.webp", "HB.", "Xyce harmonic balance vs transient.", 520)}
<h2 id="ogrendiklerim">What I learned</h2>
<ul>
<li><b>A few picohenries change everything.</b> In the first layout, the collector inductor plus its supply strip came to ≈ 91 pH; gain stuck at 9.8 dB and PAE at 16.6 %. Shortening the inductor from 188.8 µm to 155.3 µm (≈ 76 pH) met all three targets. Lesson: put the "small" connection strips of the layout into the circuit from day one.</li>
<li><b>EM models must be physical.</b> The EM two-port of the input network was not passive at 37–72 GHz (σ<sub>max</sub> 1.125). Harmless at 24 GHz, but it could corrupt a wideband stability sweep; passivity was enforced.</li>
<li><b>Self-heating can fool a transient run.</b> The small remaining gap between a 3 ns transient and HB came from the thermal time constant (≈ 5–7 ns); a 30 ns transient matched HB.</li>
<li><b>Two simulators can read the same model differently.</b> The HBT card had excess phase (td) on in Xyce and off in ngspice; a fair comparison needed them aligned.</li>
</ul>
<p>For the general picture of an open-PDK mm-wave flow, see: <a href="../blog/acik-pdk-mm-dalga.html">mm-wave RFIC design with an open PDK</a>.</p>
"""

# ------------------------------------------------------------------ DSA50
DSA_TAB_TR = table(
    ["", "Hedef", "Şematik (kayıpsız hat)", "EM'li (1. tur, pedsiz)", "EM-kalibreli model (pedli)"],
    [["Referans kayıp @ 50 GHz", "≤ 6 dB", "—", "6.63 dB", "6.03 dB"],
     ["RMS genlik hatası", "≤ 0.5 dB", "—", "0.38 dB", "0.345 dB"],
     ["RMS faz hatası", "≤ 5°", "—", "14.7°", "5.31°"],
     ["S11 / S22", "≤ −10 dB", "—", "−12.0 / −11.1 dB", "−12.0 / −10.7 dB"],
     ["Monotonluk", "monoton", "—", "—", "monoton (en küçük adım +0.05 dB)"]])
DSA_TAB_EN = table(
    ["", "Target", "Schematic (lossless lines)", "With EM (1st round, no pads)", "EM-calibrated model (with pads)"],
    [["Reference loss @ 50 GHz", "≤ 6 dB", "—", "6.63 dB", "6.03 dB"],
     ["RMS amplitude error", "≤ 0.5 dB", "—", "0.38 dB", "0.345 dB"],
     ["RMS phase error", "≤ 5°", "—", "14.7°", "5.31°"],
     ["S11 / S22", "≤ −10 dB", "—", "−12.0 / −11.1 dB", "−12.0 / −10.7 dB"],
     ["Monotonicity", "monotonic", "—", "—", "monotonic (smallest step +0.05 dB)"]])

DSA_TR = f"""
<h2 id="ozet">Ne yapıldı</h2>
<p>DC'den 50 GHz'e çalışan, 0.5 dB adımlı ve 31.5 dB aralıklı 6-bit dijital adımlı zayıflatıcı (DSA). Bir beamformer kanalında genlik kontrolünü yapan bloğun açık PDK (IHP SG13G2) karşılığı. 64 durumun hepsi tek tek benzetildi; altı paralel CMOS girişi, bit başına dağıtık bir sürücü üzerinden seri ve şönt FET'lerin kapılarını sürüyor.</p>
{fig("proje/dsa50-3d.webp", "Kalıbın 3B görsel montajı (görsel amaçlı ön sürüm; katman kalınlıkları dikeyde 5 kat büyütülmüş).", "3D visual assembly of the die (visual pre-release; layer thicknesses scaled 5× vertically).")}
<h2 id="mimari">Mimari</h2>
<p>Bitler 2-8-1-4-0.5-16a-16b sırasıyla dizildi: büyük ve küçük bitleri araya karıştırmak, uç uca bağlı hücrelerin birbirini yükleyip faz hatasını biriktirmesini azaltıyor. Küçük bitler basit-T, 2 dB köprülü-T, 4 ve 8 dB Pi hücre; 16 dB iki adet 8 dB Pi hücreden oluşuyor. Girişte ve çıkışta GSG pedlerinin kapasitesini telafi eden kısa hat parçaları var.</p>
{fig("proje/dsa50-sema.webp", "Üst seviye blok şeması: bit sırası, ped telafi hatları ve sürücü.", "Top-level block diagram: bit order, pad compensation lines and driver.")}
{fig("dsa50-layout.webp", "Tam kalıp montajı ve bit hücreleri.", "Full-die assembly and bit cells.")}
<h2 id="sonuc">Sonuçlar</h2>
<p>Sayılar benzetimdir. Tablo, tasarımın nasıl evrildiğini de gösteriyor: kayıpsız hatlarla iyi görünen şematik, EM ile kontrol edilince faz hatasında hedeften uzak kaldı; EM'e kalibre edilmiş modelle yeniden ayarlandı.</p>
{DSA_TAB_TR}
<p>Son durumda kayıp ve faz hatası hedefin hemen dışında kaldı (6.03 dB / 5.31°). Kalan farkı kapatacak son EM turu yarıda bırakıldı; sayılar bu yüzden "son" değil, olduğu gibi yazılı.</p>
<h2 id="surucu">Sürücü ve glitch</h2>
<p>Bir DSA'da en sinsi problem, bir durumdan diğerine geçerken anlık olarak çok daha düşük zayıflatmaya uğramak (glitch). 31↔32 gibi çok bitin aynı anda değiştiği geçişlerde ilk tasarımda +8.9 dB'lik bir sıçrama vardı. Zayıflatmayı azaltan kenara bir gecikme zinciri eklemek ve kapı dirençlerini bit başına ölçeklemekle glitch ≤ +0.34 dB'e indi; 0.1 dB'e oturma süresi tipik köşede ≤ 8.5 ns, en kötü köşede (ss, 125 °C) ≤ 12.6 ns.</p>
{fig("proje/dsa50-kapi.webp", "0 → 63 geçişinde seri ve şönt FET kapı gerilimleri (bit başına).", "Series and shunt FET gate voltages per bit for the 0 → 63 transition.")}
<h2 id="ogrendiklerim">Ne öğrendim</h2>
<ul>
<li><b>Kayıpsız hat varsayımı 50 GHz'te sizi kandırır.</b> Şematikte bağlantı hatları ve baralar kayıpsızdı; EM bunların faz hatasını 14.7° RMS'e çıkardığını gösterdi. Çözüm, EM'i 0.16 dB ve 0.94° içinde izleyen kayıplı bir model kurup ayarı onunla yapmaktı.</li>
<li><b>Monotonluk pazarlıksız.</b> Monoton olmayan ama sayılarda daha iyi görünen bir çözüm reddedildi: bir zayıflatıcıda kod artarken zayıflatmanın azalması, sistemde kalibrasyonu bozar.</li>
<li><b>PDK'nın sınırlarını okumak gerekiyor.</b> Dirençteki AC akım, PDK'nın yalnız DC için verdiği kontak akım sınırını aşabiliyordu; direnç uçlarında çift sıra kontakla güvene alındı (el hesabı, VARSAYIM olarak işaretli).</li>
</ul>
"""

DSA_EN = f"""
<h2 id="ozet">What was done</h2>
<p>A 6-bit digital step attenuator (DSA) from DC to 50 GHz with a 0.5 dB step and a 31.5 dB range: an open-PDK (IHP SG13G2) counterpart of the block that does amplitude control in a beamformer channel. All 64 states were simulated one by one; six parallel CMOS inputs drive the gates of the series and shunt FETs through a distributed per-bit driver.</p>
{fig("proje/dsa50-3d.webp", "3B görsel.", "3D visual assembly of the die (visual pre-release; layer thicknesses scaled 5× vertically).")}
<h2 id="mimari">Architecture</h2>
<p>The bits are ordered 2-8-1-4-0.5-16a-16b: interleaving large and small bits reduces how much cascaded cells load each other and accumulate phase error. The small bits are simple-T, the 2 dB bit is a bridged-T, the 4 and 8 dB bits are Pi cells, and 16 dB is made of two 8 dB Pi cells. Short line sections at the input and output compensate the capacitance of the GSG pads.</p>
{fig("proje/dsa50-sema.webp", "Blok şema.", "Top-level block diagram: bit order, pad compensation lines and driver.")}
{fig("dsa50-layout.webp", "Kalıp.", "Full-die assembly and bit cells.")}
<h2 id="sonuc">Results</h2>
<p>The numbers are from simulation. The table also shows how the design evolved: the schematic looked fine with lossless lines, fell well short on phase error once checked with EM, and was re-tuned with an EM-calibrated model.</p>
{DSA_TAB_EN}
<p>In the final state, loss and phase error sit just outside the target (6.03 dB / 5.31°). The last EM round that would have closed the gap was stopped part-way, so the numbers are reported as they stand, not as "final".</p>
<h2 id="surucu">Driver and glitch</h2>
<p>The sneakiest problem in a DSA is passing through a much lower attenuation for an instant while switching between states (a glitch). In transitions where many bits change at once, such as 31↔32, the first design jumped by +8.9 dB. Adding a delay chain on the edge that reduces attenuation and scaling the gate resistors per bit brought the glitch down to ≤ +0.34 dB; settling to 0.1 dB takes ≤ 8.5 ns at the typical corner and ≤ 12.6 ns at the worst corner (ss, 125 °C).</p>
{fig("proje/dsa50-kapi.webp", "Kapı gerilimleri.", "Series and shunt FET gate voltages per bit for the 0 → 63 transition.")}
<h2 id="ogrendiklerim">What I learned</h2>
<ul>
<li><b>The lossless-line assumption lies to you at 50 GHz.</b> Interconnect lines and busbars were lossless in the schematic; EM showed they pushed the RMS phase error to 14.7°. The fix was a lossy model that tracks EM within 0.16 dB and 0.94°, and tuning against that.</li>
<li><b>Monotonicity is not negotiable.</b> A non-monotonic solution with better-looking numbers was rejected: if attenuation drops while the code goes up, system calibration breaks.</li>
<li><b>Read the limits of the PDK.</b> The AC current in a resistor could exceed the contact current limit the PDK gives only for DC; it was made safe with double rows of contacts at the resistor heads (hand calculation, marked as an ASSUMPTION).</li>
</ul>
"""

# ------------------------------------------------------------------ SPDT165
SP_TAB_TR = table(
    ["", "Makale (ADS/Momentum)", "Bu çalışma (ngspice + openEMS)"],
    [["R<sub>on</sub> / C<sub>off</sub> (2×8 emetör)", "3.47 Ω / 32.7 fF", "3.45 Ω / 32.9 fF"],
     ["S21 @ 165 GHz, pedsiz", "≈ −2.3 dB", "−2.09 dB"],
     ["S21 @ 165 GHz, pedli", "≈ −2.8 dB", "−1.67 dB"],
     ["Yalıtım (S31), 140–200 GHz", "21.7–22.7 dB", "17.7–19.7 dB"],
     ["S11, en kötü", "≈ −15 dB", "−7.0 dB"],
     ["Boyut / DC güç", "0.3 × 0.4 mm / 1.1 mW", "aynı topoloji"]])
SP_TAB_EN = table(
    ["", "Paper (ADS/Momentum)", "This work (ngspice + openEMS)"],
    [["R<sub>on</sub> / C<sub>off</sub> (2×8 emitters)", "3.47 Ω / 32.7 fF", "3.45 Ω / 32.9 fF"],
     ["S21 @ 165 GHz, no pads", "≈ −2.3 dB", "−2.09 dB"],
     ["S21 @ 165 GHz, with pads", "≈ −2.8 dB", "−1.67 dB"],
     ["Isolation (S31), 140–200 GHz", "21.7–22.7 dB", "17.7–19.7 dB"],
     ["S11, worst", "≈ −15 dB", "−7.0 dB"],
     ["Size / DC power", "0.3 × 0.4 mm / 1.1 mW", "same topology"]])

SP_TR = f"""
<h2 id="ozet">Ne yapıldı</h2>
<p>Yayımlanmış bir 140–200 GHz SPDT anahtarını (Bozkurt vd., SIU 2026, <a href="https://doi.org/10.1109/SIU71813.2026.11636749">doi:10.1109/SIU71813.2026.11636749</a>) ticari ADS/Momentum yerine tamamen açık bir akışla (ngspice + openEMS + KLayout, IHP SG13G2) yeniden kurdum. Orijinal devre tasarımı makalenin yazarlarına aittir; bu çalışmanın sorusu "açık araçlarla aynı sonuca ne kadar yaklaşılır, fark nereden gelir?".</p>
<h2 id="mimari">Devre</h2>
<p>Her kolda çeyrek dalga hatlar ve tek bir şönt eleman olarak ters yönde doyurulmuş SiGe HBT (2 × 8 emetör) var: emetör hatta, kolektör toprağa. Kol açıkken HBT kapalıdır ve küçük bir C<sub>off</sub> gibi davranır; kol kapalıyken HBT doyar, hattı R<sub>on</sub> ile toprağa çeker ve çeyrek dalga hat bu kısayı ortak düğümde açık devreye çevirir.</p>
{fig("proje/spdt165-sema.webp", "SPDT165 şeması: hat değerleri, HBT'ler ve kontrol gerilimleri.", "SPDT165 schematic: line values, HBTs and control voltages.")}
{fig("proje/spdt165-roncoff.webp", "Emetör sayısına göre R<sub>on</sub> ve C<sub>off</sub>: bu çalışma ve makale Tablo I.", "R<sub>on</sub> and C<sub>off</sub> versus emitter count: this work and the paper's Table I.", 560)}
{fig("spdt165-layout.webp", "Pedli layout, 500 × 400 µm.", "Layout with pads, 500 × 400 µm.")}
<h2 id="sonuc">Sonuçlar</h2>
<p>Pasif ağın tamamı (hatlar, MIM kapasitörler, baypas, pedler) openEMS'te 9 portlu tek bir yapı olarak benzetildi: 5.45 milyon hücre, ≈ 61 dakika. 1 µm ve 2 µm örgü arasındaki fark ≤ 0.018. Sonra HBT'lerin PDK modeliyle birleştirildi.</p>
{SP_TAB_TR}
{fig("proje/spdt165-sparam.webp", "openEMS pasif ağı + HBT modeli ile makale benzetiminin karşılaştırması.", "openEMS passive network + HBT model compared with the paper's simulation.")}
<h2 id="duyarlilik">Farklar nereden geliyor</h2>
<p>Ekleme kaybı makaleye yakın, ama giriş uyumu ve yalıtım geride. Bunu ayarla kapatmak yerine nedenlerini ayrıştırdım:</p>
<ul>
<li>Layout'taki kare köşeler TL1'i ≈ 8° kısaltıyor (80° yerine ≈ 72° etkin). TL1'i +10° uzatmak S11'i −7.0'dan −10.0 dB'e taşıyor, S21'i 0.17 dB iyileştiriyor.</li>
<li>S22'yi 50 fF MIM kapasitörün seri endüktansı (≈ 9.9 pH) sınırlıyor; bu endüktans sıfır olsa S22 −15.1 dB olurdu.</li>
<li>Yalıtımı HBT bazının sonlandırması sınırlıyor; ideal bazla 3–4 dB artıyor.</li>
</ul>
{fig("proje/spdt165-duyarlilik.webp", "TL1 uzatma taraması ve bazda baypaslı EM ağının etkisi.", "TL1 extension sweep and the effect of a base-bypassed EM network.")}
<h2 id="ogrendiklerim">Ne öğrendim</h2>
<ul>
<li><b>Yeniden üretim ile ayar farklı işlerdir.</b> Makalede verilmeyen ayrıntıları (MIM boyutu, baypas konumu) makaleye uyacak şekilde seçmek, "yeniden üretim"i sessizce "uydurma"ya çevirirdi. Farkları açıkça raporlamayı seçtim.</li>
<li><b>EM'de port tanımı her şey.</b> Port kenarlarındaki bir tanım hatası 9 portun 17 kenarını etkiliyordu; düzeltince sonuçlar ≤ 0.3 dB değişti. Pasiflik ve karşılıklılık zorlaması da ±0.3 dB belirsizlik getiriyor.</li>
<li><b>Bilinen iyimserlikleri yazmak gerekiyor.</b> Deri etkisi bu EM'de düzeltilmedi; S21 ≈ 0.1 dB iyimser.</li>
</ul>
"""

SP_EN = f"""
<h2 id="ozet">What was done</h2>
<p>I rebuilt a published 140–200 GHz SPDT switch (Bozkurt et al., SIU 2026, <a href="https://doi.org/10.1109/SIU71813.2026.11636749">doi:10.1109/SIU71813.2026.11636749</a>) with a fully open flow (ngspice + openEMS + KLayout, IHP SG13G2) instead of commercial ADS/Momentum. The original circuit design belongs to the paper's authors; the question here is "how close do open tools get, and where does the gap come from?".</p>
<h2 id="mimari">Circuit</h2>
<p>Each arm has quarter-wave lines and a single shunt element: a reverse-saturated SiGe HBT (2 × 8 emitters), emitter to the line and collector to ground. In the on arm the HBT is off and behaves like a small C<sub>off</sub>; in the off arm the HBT saturates, pulls the line to ground through R<sub>on</sub>, and the quarter-wave line turns that short into an open at the common node.</p>
{fig("proje/spdt165-sema.webp", "Şema.", "SPDT165 schematic: line values, HBTs and control voltages.")}
{fig("proje/spdt165-roncoff.webp", "Ron/Coff.", "R<sub>on</sub> and C<sub>off</sub> versus emitter count: this work and the paper's Table I.", 560)}
{fig("spdt165-layout.webp", "Layout.", "Layout with pads, 500 × 400 µm.")}
<h2 id="sonuc">Results</h2>
<p>The whole passive network (lines, MIM capacitors, bypass, pads) was simulated in openEMS as one 9-port structure: 5.45 million cells, ≈ 61 minutes. The difference between 1 µm and 2 µm meshes is ≤ 0.018. It was then combined with the PDK model of the HBTs.</p>
{SP_TAB_EN}
{fig("proje/spdt165-sparam.webp", "Karşılaştırma.", "openEMS passive network + HBT model compared with the paper's simulation.")}
<h2 id="duyarlilik">Where the differences come from</h2>
<p>Insertion loss is close to the paper, but input match and isolation fall behind. Rather than closing that gap by tuning, I separated out the causes:</p>
<ul>
<li>Square corners in the layout shorten TL1 by ≈ 8° (≈ 72° effective instead of 80°). Lengthening TL1 by +10° moves S11 from −7.0 to −10.0 dB and improves S21 by 0.17 dB.</li>
<li>S22 is limited by the series inductance of the 50 fF MIM capacitor (≈ 9.9 pH); with zero inductance S22 would be −15.1 dB.</li>
<li>Isolation is limited by the termination of the HBT base; an ideal base adds 3–4 dB.</li>
</ul>
{fig("proje/spdt165-duyarlilik.webp", "Duyarlılık.", "TL1 extension sweep and the effect of a base-bypassed EM network.")}
<h2 id="ogrendiklerim">What I learned</h2>
<ul>
<li><b>Reproducing and tuning are different jobs.</b> Choosing details the paper does not give (MIM size, bypass position) so that the results match the paper would quietly turn "reproduction" into "fitting". I chose to report the differences openly.</li>
<li><b>In EM, port definition is everything.</b> One port-edge definition error affected 17 edges across the 9 ports; fixing it changed the results by ≤ 0.3 dB. Enforcing passivity and reciprocity also brings a ±0.3 dB uncertainty.</li>
<li><b>Write down the known optimism.</b> Skin effect was not corrected in this EM run; S21 is ≈ 0.1 dB optimistic.</li>
</ul>
"""

TOC = {
    "pa24": [("ozet", "Ne yapıldı", "What was done"), ("mimari", "Mimari", "Architecture"), ("sonuc", "Sonuçlar", "Results"),
             ("dogrulama", "Bağımsız doğrulama", "Independent verification"), ("ogrendiklerim", "Ne öğrendim", "What I learned")],
    "dsa50": [("ozet", "Ne yapıldı", "What was done"), ("mimari", "Mimari", "Architecture"), ("sonuc", "Sonuçlar", "Results"),
              ("surucu", "Sürücü ve glitch", "Driver and glitch"), ("ogrendiklerim", "Ne öğrendim", "What I learned")],
    "spdt165": [("ozet", "Ne yapıldı", "What was done"), ("mimari", "Devre", "Circuit"), ("sonuc", "Sonuçlar", "Results"),
                ("duyarlilik", "Farklar nereden geliyor", "Where the differences come from"), ("ogrendiklerim", "Ne öğrendim", "What I learned")],
}
BODY = {"pa24": (PA24_TR, PA24_EN), "dsa50": (DSA_TR, DSA_EN), "spdt165": (SP_TR, SP_EN)}
IDS = tuple(BODY)

CSS = """
/* proje detay v2 */
.tbl{overflow-x:auto;margin:18px 0 26px}
table.data{border-collapse:collapse;width:100%;font-size:14.5px;min-width:520px}
table.data th,table.data td{border-bottom:1px solid var(--line);padding:8px 10px;text-align:left;vertical-align:top}
table.data thead th{font-family:var(--mono, monospace);font-size:12px;letter-spacing:.04em;text-transform:uppercase;color:var(--muted)}
table.data td:first-child{font-weight:600}
.prose figure img{background:#fff;border-radius:10px}
.detail-link{margin-top:14px}
.prose pre code{background:none;padding:0;font-size:inherit}
.series{background:var(--zone);border-left:3px solid var(--accent, #ff4a1c);padding:10px 14px;border-radius:8px;font-size:14.5px}
"""
