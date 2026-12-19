# -*- coding: utf-8 -*-
"""Blog, 19 Aralık 2026 dizisi: projelerden çıkan dokuz yazı.

Kural: sayılar yalnız Doruk reposundaki proje kayıtlarından (benzetim, ön tahmin)
ya da ders kitabı bağıntılarından; ölçüm diye sunulmaz. Gizli bilgi yazılmaz.
"""

DATE3 = ("19 Aralık 2026", "19 December 2026")
PUB3 = "Sat, 19 Dec 2026 12:00:00 +0300"


def tbl(head, rows):
    h = "".join(f"<th>{x}</th>" for x in head)
    b = "".join("<tr>" + "".join(f"<td>{x}</td>" for x in r) + "</tr>" for r in rows)
    return f'<div class="tbl"><table class="data"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'


def fig(src, cap, w=None):
    st = f' style="max-width:{w}px"' if w else ""
    return f'<figure><img src="../assets/img/{src}" alt="{cap}" loading="lazy"{st}><figcaption>{cap}</figcaption></figure>'


# ================================================================== 1. XPA3
_X_TR = tbl(["9–10 GHz, Pin 40.5 dBm", "Balanced (PA-B)", "Push-pull (PA-P)", "Wilkinson (PA-W)"],
            [["Pout", "47.3–48.5 dBm", "47.4–48.5 dBm", "47.5–48.6 dBm"],
             ["η<sub>D</sub>", "%46.0–49.7", "%46.1–49.1", "%47.6–50.2"],
             ["PAE", "%36.4–41.5", "%36.6–41.0", "%38.0–42.0"],
             ["Giriş S11 (küçük işaret)", "−19.7 dB", "−5.0 dB", "−4.8 dB"],
             ["Çıkış S22", "−20.6 dB", "−9.2 dB", "−9.1 dB"],
             ["Bölücü / birleştirici kaybı (EM)", "0.34 / 0.41 dB", "0.27 / 0.32 dB", "0.28 / 0.30 dB"]])
_X_EN = tbl(["9–10 GHz, Pin 40.5 dBm", "Balanced (PA-B)", "Push-pull (PA-P)", "Wilkinson (PA-W)"],
            [["Pout", "47.3–48.5 dBm", "47.4–48.5 dBm", "47.5–48.6 dBm"],
             ["η<sub>D</sub>", "46.0–49.7 %", "46.1–49.1 %", "47.6–50.2 %"],
             ["PAE", "36.4–41.5 %", "36.6–41.0 %", "38.0–42.0 %"],
             ["Input S11 (small signal)", "−19.7 dB", "−5.0 dB", "−4.8 dB"],
             ["Output S22", "−20.6 dB", "−9.2 dB", "−9.1 dB"],
             ["Splitter / combiner loss (EM)", "0.34 / 0.41 dB", "0.27 / 0.32 dB", "0.28 / 0.30 dB"]])

XPA_TR = f"""
<p>XPA3'te soru basitti: aynı iki kollu GaN güç katını alıp gücü üç farklı yolla bölüp birleştirirsek ne değişir? Üç kart da 9–10 GHz'te, darbeli çalışmada, 0.254 mm RO4350B üzerinde tasarlandı ve üretim paketine kadar götürüldü. Aşağıdaki sayılar benzetimdir (GaN için vekil model + openEMS); ölçüm değildir.</p>
{fig("pcb-xpa3.webp", "Üç kart: PA-B balanced, PA-P push-pull, PA-W Wilkinson (KiCad 3B).")}
<h2 id="uc">Üç yol</h2>
<ul>
<li><b>Balanced:</b> girişte ve çıkışta 90° branch-line hibrit. Kollardan dönen yansımalar giriş portunda birbirini götürür, izole porttaki yüke gider.</li>
<li><b>Push-pull:</b> girişte ve çıkışta 180° rat-race (70.7 Ω halka). İki kol ters fazda sürülür; çift harmonikler çıkışta birbirini götürür.</li>
<li><b>Wilkinson:</b> eş fazlı bölme ve birleştirme, 100 Ω izolasyon direnci. En basit ve en kayıpsız olanı.</li>
</ul>
<p>İki eleme de öğreticiydi. İki kademeli branch-line daha geniş bant verirdi ama 120 Ω'luk kolu ≈ 0.08 mm genişliğe iniyordu; üreticinin 0.15 mm sınırının altında. Push-pull için kenar kuplajlı düz Marchand balun tek katmanda gereken çift/tek mod empedanslarını veremedi (kayıp ≥ 4.6 dB); rat-race aynı işi tek katmanda yaptı.</p>
<h2 id="sonuc">Sonuçlar yan yana</h2>
{_X_TR}
<p>Güç ve verimde üçü arasında fark neredeyse yok: aynı transistör, aynı çıkış ağı. Ayrışma uyumda ve kayıpta.</p>
<h2 id="uyum">Asıl fark: giriş uyumu</h2>
<p>Tek uçlu kolların girişindeki empedans, ideal kaynak empedansından uzakta ve kayıpsız bir ağla geniş bantta eşlenemiyor (Bode–Fano sınırı). Push-pull ve Wilkinson'da bu kol yansıması doğrudan girişe çıkıyor: S11 ≈ −5 dB. Balanced'da ise iki kolun yansıması hibritte 90° + 90° fark görüp izole porta gidiyor: S11 −19.7 dB.</p>
<p>Push-pull ve Wilkinson'da girişi kayıplı bir ağla zorla eşlemeyi de denedik. Sonuç net: S11'deki her ≈ 1 dB iyileşme ≈ 1 dB büyük işaret kazancına mal oluyor; −10 dB'e inmek ≈ 5 dB kazanç kaybı demek. Bu yüzden o iki kartta S11 ≈ −5 dB bırakıldı ve sistemde girişe bir izolatör ya da dengeli sürücü önerildi.</p>
<h2 id="denge">Birleştiricide dengesizlik ne kadar önemli?</h2>
<p>Balanced kartın birleştiricisi EM'de bant kenarında 1.46 dB genlik ve 6° faz hatası gösterdi. Kulağa büyük geliyor ama iki kolun birleşme verimi</p>
$$\\eta = \\frac{{1 + a^2 + 2a\\cos\\varphi}}{{2\\left(1 + a^2\\right)}}$$
<p>ile hesaplanınca \\(a = 0.845\\), \\(\\varphi = 6^\\circ\\) için \\(\\eta \\approx 0.990\\), yani yalnız ≈ 0.04 dB çıkıyor. Kalan güç izole porttaki yüke gider; o yükün güç sınıfı buna göre seçilmeli.</p>
<h2 id="hangisi">Hangisi ne zaman?</h2>
<ul>
<li>Sürücü katla arada izolatör yoksa ve uyum önemliyse: <b>balanced</b>. Bir kol bozulursa da çıkış yarı güçte devam eder.</li>
<li>Çift harmonik bastırma ve geniş bant önemliyse: <b>push-pull</b>. Bu tasarımda ikinci harmonik hedefi bu yüzden diğerlerinden 10 dB sıkıydı (≤ −30 dBc).</li>
<li>Alan ve kayıp öncelikliyse, sistem uyumu başka yerde çözülüyorsa: <b>Wilkinson</b>.</li>
</ul>
<p>Proje kartı: <a href="../projeler/index.html#xpa3">XPA3</a>.</p>
"""

XPA_EN = f"""
<p>The question in XPA3 was simple: take the same two-arm GaN power stage and split and combine its power three different ways; what changes? All three boards were designed for 9–10 GHz pulsed operation on 0.254 mm RO4350B and taken through to a production package. The numbers below are simulation (a proxy GaN model + openEMS), not measurement.</p>
{fig("pcb-xpa3.webp", "The three boards: PA-B balanced, PA-P push-pull, PA-W Wilkinson (KiCad 3D).")}
<h2 id="uc-en">Three ways</h2>
<ul>
<li><b>Balanced:</b> a 90° branch-line hybrid at input and output. Reflections from the arms cancel at the input port and go to the load on the isolated port.</li>
<li><b>Push-pull:</b> a 180° rat-race (70.7 Ω ring) at input and output. The arms are driven in antiphase; even harmonics cancel at the output.</li>
<li><b>Wilkinson:</b> in-phase splitting and combining with a 100 Ω isolation resistor. The simplest and lowest-loss of the three.</li>
</ul>
<p>Two rejections were instructive. A two-section branch-line would have given more bandwidth, but its 120 Ω arm came down to ≈ 0.08 mm, below the fab's 0.15 mm limit. For push-pull, an edge-coupled planar Marchand balun could not reach the even/odd-mode impedances it needs on one layer (loss ≥ 4.6 dB); a rat-race did the same job on one layer.</p>
<h2 id="sonuc-en">Results side by side</h2>
{_X_EN}
<p>There is almost no difference in power and efficiency: same transistor, same output network. They differ in match and loss.</p>
<h2 id="uyum-en">The real difference: input match</h2>
<p>The impedance at the input of a single-ended arm is far from the ideal source impedance and cannot be matched over a wide band with a lossless network (the Bode–Fano limit). In push-pull and Wilkinson, that arm reflection comes straight back to the input: S11 ≈ −5 dB. In balanced, the two arm reflections see 90° + 90° in the hybrid and go to the isolated port: S11 −19.7 dB.</p>
<p>We also tried forcing a match on push-pull and Wilkinson with a lossy network. The result is clear: each ≈ 1 dB of S11 improvement costs ≈ 1 dB of large-signal gain; getting to −10 dB means losing ≈ 5 dB of gain. So those two boards keep S11 ≈ −5 dB, and an isolator or a balanced driver is recommended at the system input.</p>
<h2 id="denge-en">How much does combiner imbalance matter?</h2>
<p>The balanced board's combiner showed 1.46 dB amplitude and 6° phase error at the band edge in EM. That sounds large, but the combining efficiency of two arms,</p>
$$\\eta = \\frac{{1 + a^2 + 2a\\cos\\varphi}}{{2\\left(1 + a^2\\right)}}$$
<p>gives \\(\\eta \\approx 0.990\\) for \\(a = 0.845\\), \\(\\varphi = 6^\\circ\\): only ≈ 0.04 dB. The rest goes to the load on the isolated port, whose power rating has to be chosen accordingly.</p>
<h2 id="hangisi-en">Which one when?</h2>
<ul>
<li>No isolator between driver and PA, and match matters: <b>balanced</b>. If one arm fails, the output keeps going at half power.</li>
<li>Even-harmonic suppression and bandwidth matter: <b>push-pull</b>. That is why its second-harmonic target in this design was 10 dB tighter than the others (≤ −30 dBc).</li>
<li>Area and loss come first and system match is solved elsewhere: <b>Wilkinson</b>.</li>
</ul>
<p>Project card: <a href="../projeler/index.html#xpa3">XPA3</a>.</p>
"""

# ================================================================== 2. GAS-4
GAS_TR = r"""
<p>GAS-4, tek bir GNSS antenini dört alıcıya dağıtan aktif bir bölücü: 1.1–1.7 GHz (GPS L1/L2/L5, GLONASS, Galileo). Kâğıt üstünde basit bir kart; ama dört çıkışın birbirinin aynısı olması, gürültü figürünün korunması ve antene giden DC beslemesinin güvenli seçilmesi ayrı ayrı dikkat istiyor. Sayılar ön tahmin ve benzetimdir.</p>
<figure><img src="../assets/img/pcb-gas4.webp" alt="GAS-4 kartı" loading="lazy"><figcaption>GAS-4, KiCad 3B görünüm.</figcaption></figure>
<h2 id="mimari">Mimari</h2>
<p>Anten → bias-T ve ESD koruması → iki LNA → ortak Π zayıflatıcı → Wilkinson 1:2 → iki Wilkinson 1:2 → her çıkışta 10 dB Π zayıflatıcı → DC blok. Kartın iki sürümü yalnız ortak zayıflatıcıda ayrılıyor: 18 dB ile net 0 dB kazanç, 8 dB ile net 10 dB kazanç. Aynı PCB, farklı BOM.</p>
<h2 id="nf">0 dB kazançta NF neden 2 dB olamaz?</h2>
<p>Referans alınan ürün sayfasında "0 dB kazanç, NF ≤ 2 dB" gibi bir satır vardı. Hesap bunun 1:4 bölücüde mümkün olmadığını gösteriyor. Ön kat (kazanç \(G_f\), gürültü faktörü \(F_f\)) ve ardından kaybı \(L\) olan pasif bir ağ için Friis:</p>
$$F_{\text{sis}} = F_f + \frac{L - 1}{G_f} = F_f + \frac{1 - 1/L}{G_{\text{sis}}}$$
<p>Net kazanç \(G_{\text{sis}} = 1\) ve 1:4 bölme ile \(L\) büyükken ikinci terim 1'e yaklaşır: ideal bir LNA ile bile NF ≥ 3 dB. Tasarım bu sınıra yakın (0 dB sürümde 3.2–3.6 dB); 10 dB sürümde ise 1.63–1.72 dB. Şartnameyi sürüme göre yazmak gerekiyor.</p>
<h2 id="izolasyon">Tek kademe Wilkinson yeter mi?</h2>
<p>1.4 GHz'te λ/4, 70.71 Ω kollar ve 100 Ω dirençli tek kademe Wilkinson, 1.1–1.7 GHz'te en kötü S11 −18.7 dB ve 18.5 dB izolasyon veriyor. Çıkışlar arası izolasyon hedefi 30 dB'di; ama her çıkıştaki 10 dB zayıflatıcı yansıyan sinyalin yolunda iki kez yer alıyor: 18.5 + 2 × 10 = 38.5 dB. İkinci kademeye gerek kalmadı. Π zayıflatıcılar standart bağıntıyla:</p>
$$R_{\text{şönt}} = Z_0\frac{K + 1}{K - 1}, \qquad R_{\text{seri}} = Z_0\frac{K^2 - 1}{2K}, \qquad K = 10^{A/20}$$
<p>10 dB için 96.25 Ω şönt ve 71.15 Ω seri.</p>
<h2 id="denge">Dört çıkışın aynı olması</h2>
<p>RF ağacı ayna simetrik çizildi; dört çıkış yolu birebir aynı uzunlukta (103.196 mm). 50 Ω GCPW (W 0.31 / G 0.20 mm, FR-4) EM'de 49.3 ± 1.2 Ω çıktı. Via çiti 1.5 mm aralıklı; 1.7 GHz'te λg/10 ≈ 10.2 mm, yani bol pay.</p>
<p>En öğretici an EM'de geldi: ilk koşuda Wilkinson kademesinde 3.45° faz dengesizliği çıktı ve tasarım durduruldu. Tanı, sorunun kartta değil modelde olduğunu gösterdi: port kesimi bir kolun bir bacağını sıfır genişliğe indiriyordu. Düzeltilmiş modelde aynı geometri 0.011° verdi. Ders: EM'de beklenmedik bir asimetri gördüğünüzde önce modeli sorgulayın.</p>
<h2 id="dc">Antene DC: hangi alıcı besleyecek?</h2>
<p>Aktif antenin beslemesi dört alıcıdan herhangi birinden gelebilir. Üç güç yolu seçici bir ağaç kuruyor (J1/J2 → A, J3/J4 → B, A/B → C) ve sabit bir öncelik sırasıyla kesintisiz geçiş yapıyor. Her portta TVS ve ters akım koruması var. Akım sınırlama için önce ayrık bir devre denendi; benzetimde kısa devrede fazla ısınınca yerine bir eFuse kondu (250 mA).</p>
<p>Proje kartı: <a href="../projeler/index.html#gas4">GAS-4</a>.</p>
"""

GAS_EN = r"""
<p>GAS-4 is an active splitter that feeds one GNSS antenna to four receivers over 1.1–1.7 GHz (GPS L1/L2/L5, GLONASS, Galileo). On paper it is a simple board, but making the four outputs identical, preserving noise figure and safely choosing which receiver powers the antenna each need care. The numbers are estimates and simulation.</p>
<figure><img src="../assets/img/pcb-gas4.webp" alt="GAS-4 board" loading="lazy"><figcaption>GAS-4, KiCad 3D view.</figcaption></figure>
<h2 id="mimari-en">Architecture</h2>
<p>Antenna → bias-T and ESD protection → two LNAs → common Π attenuator → Wilkinson 1:2 → two Wilkinson 1:2 → a 10 dB Π attenuator on each output → DC block. The two versions of the board differ only in the common attenuator: 18 dB for 0 dB net gain, 8 dB for 10 dB net gain. Same PCB, different BOM.</p>
<h2 id="nf-en">Why can't NF be 2 dB at 0 dB gain?</h2>
<p>The reference product page had a line like "0 dB gain, NF ≤ 2 dB". The arithmetic shows this is not possible in a 1:4 splitter. For a front stage (gain \(G_f\), noise factor \(F_f\)) followed by a passive network with loss \(L\), Friis gives</p>
$$F_{\text{sys}} = F_f + \frac{L - 1}{G_f} = F_f + \frac{1 - 1/L}{G_{\text{sys}}}$$
<p>With net gain \(G_{\text{sys}} = 1\) and a large \(L\) from the 1:4 split, the second term approaches 1: NF ≥ 3 dB even with an ideal LNA. The design sits close to that limit (3.2–3.6 dB in the 0 dB version) and reaches 1.63–1.72 dB in the 10 dB version. The specification has to be written per version.</p>
<h2 id="izolasyon-en">Is one Wilkinson section enough?</h2>
<p>A single-section Wilkinson with λ/4 at 1.4 GHz, 70.71 Ω arms and a 100 Ω resistor gives a worst S11 of −18.7 dB and 18.5 dB isolation over 1.1–1.7 GHz. The output-to-output isolation target was 30 dB, but the 10 dB attenuator on each output sits twice in the path of a reflected signal: 18.5 + 2 × 10 = 38.5 dB. No second section needed. The Π attenuators follow the standard relations:</p>
$$R_{\text{shunt}} = Z_0\frac{K + 1}{K - 1}, \qquad R_{\text{series}} = Z_0\frac{K^2 - 1}{2K}, \qquad K = 10^{A/20}$$
<p>For 10 dB: 96.25 Ω shunt and 71.15 Ω series.</p>
<h2 id="denge-en">Making four outputs identical</h2>
<p>The RF tree is drawn mirror-symmetric; the four output paths are exactly the same length (103.196 mm). The 50 Ω GCPW (W 0.31 / G 0.20 mm, FR-4) came out at 49.3 ± 1.2 Ω in EM. The via fence pitch is 1.5 mm; λg/10 at 1.7 GHz is ≈ 10.2 mm, so plenty of margin.</p>
<p>The most instructive moment came in EM: the first run showed a 3.45° phase imbalance in a Wilkinson stage and the design was stopped. Diagnosis showed the problem was in the model, not the board: the port cut reduced one leg of an arm to zero width. With the corrected model the same geometry gave 0.011°. Lesson: when EM shows an unexpected asymmetry, question the model first.</p>
<h2 id="dc-en">DC to the antenna: which receiver powers it?</h2>
<p>The active antenna can be powered from any of the four receivers. Three power-path selectors form a tree (J1/J2 → A, J3/J4 → B, A/B → C) and switch seamlessly in a fixed priority order. Every port has TVS and reverse-current protection. A discrete current limiter was tried first; it overheated in a short-circuit simulation and was replaced by an eFuse (250 mA).</p>
<p>Project card: <a href="../projeler/index.html#gas4">GAS-4</a>.</p>
"""

# ================================================================== 3. DSA glitch
_G_TR = tbl(["Sürücü varyantı (15.5 → 16 dB)", "Glitch"],
            [["Kapı direnci 10 kΩ, eş zamanlı kenarlar", "+8.9 dB"],
             ["İdeal kapı kaynağı (sürücü etkisiz)", "+4.5 dB"],
             ["Kapı direnci FET boyuna göre ölçekli", "+8.8 dB"],
             ["Ölçekli direnç + azaltan kenarda gecikme", "+0.1 dB (dip yönünde)"]])
_G_EN = tbl(["Driver variant (15.5 → 16 dB)", "Glitch"],
            [["Gate resistor 10 kΩ, simultaneous edges", "+8.9 dB"],
             ["Ideal gate source (driver removed)", "+4.5 dB"],
             ["Gate resistor scaled to FET size", "+8.8 dB"],
             ["Scaled resistor + delay on reducing edge", "+0.1 dB (dip direction)"]])

DSA_TR = f"""
<p>Dijital adımlı zayıflatıcı (DSA) statik olarak kusursuz olabilir: 64 durumun hepsi doğru, monoton, faz hatası küçük. Ama durumlar arasında geçerken bir an için bambaşka bir zayıflatma görülebilir. Buna glitch deniyor ve bir verici zincirinde, arkadaki yükselteci bir an için 9 dB fazla sürmek demek. DSA50'de bunu nasıl bulup giderdiğimi anlatıyorum. Sayılar benzetimdir.</p>
<h2 id="neden">Glitch nereden gelir?</h2>
<p>Her bit hücresinde seri ve şönt FET'ler var; kapıları birer dirençten sürülüyor. Her FET'in kapısı kendi \\(R_g C_{{gg}}\\) zaman sabitiyle şarj olur. Küçük bitlerin FET'leri küçük olduğundan hızlı (≈ 0.3–0.8 ns), 16 dB bitininkiler büyük olduğundan yavaştır (≈ 1.7 ns).</p>
<p>En kötü geçiş 15.5 → 16 dB (kod 31 → 32): beş küçük bit kapanırken 16 dB biti açılıyor. Küçük bitlerin şönt FET'leri, 16 dB bitinin seri FET'leri kapanmadan önce kapanıyor; o kısa aralıkta zincir neredeyse hiç zayıflatmıyor. Benzetimde zarf +8.9 dB sıçradı: zayıflatma bir an ≈ 6.6 dB'e indi.</p>
{fig("proje/dsa50-kapi.webp", "0 → 63 geçişinde bit başına seri ve şönt FET kapı gerilimleri: zaman sabitleri arasındaki fark görülüyor.")}
<h2 id="denemeler">Ne denendi?</h2>
{_G_TR}
<p>İdeal kapı kaynağıyla bile +4.5 dB kalması, sorunun sürücüde değil hücrelerin zaman sabitlerinin dağılımında olduğunu gösterdi. Kapı dirençlerini FET boyuna göre ölçeklemek zaman sabitlerini eşitledi ama tek başına yetmedi.</p>
<h2 id="cozum">Çözüm: önce ekle, sonra çıkar</h2>
<p>Asıl çözüm bir kural oldu: zayıflatmayı <b>artıran</b> kenarlar hemen, <b>azaltan</b> kenarlar gecikmeli uygulanır (yedi gecikme hücresi, ≈ 2.6 ns). Böylece geçiş sırasında zincir hiçbir zaman iki uç durumdan daha az zayıflatmaya çıkmaz. Glitch yön değiştirir: artık bir sıçrama değil, bir dip var (en fazla 31.5 dB zayıflatma), ki bu arkadaki blok için zararsız yöndür.</p>
<p>Son tasarımda yukarı yönlü glitch ≤ +0.34 dB (en kötü köşe); geriye kalan, kapı kenarının RF yoluna bağlaşmasının (video feedthrough) izi. Bedeli: 0.1 dB'e oturma süresi tipik köşede ≤ 8.5 ns, en kötü köşede ≤ 12.6 ns; direnç ölçeklemesinin RF bedeli ise zincirde ≈ 0.08 dB ek kayıp.</p>
<h2 id="ders">Dersler</h2>
<ul>
<li>DSA'yı yalnız 64 statik durumla doğrulamak yetmez; çok bitin aynı anda değiştiği geçişler ayrıca benzetilmeli.</li>
<li>Sorunu sürücüyü ideal kaynakla değiştirerek ayırmak, nereye bakılacağını hemen gösteriyor.</li>
<li>Bazen en iyi çözüm hatayı sıfırlamak değil, zararsız yöne çevirmektir.</li>
</ul>
<p>Projenin tamamı: <a href="../projeler/dsa50.html">DSA50</a>.</p>
"""

DSA_EN = f"""
<p>A digital step attenuator (DSA) can be statically perfect: all 64 states correct, monotonic, small phase error. Yet while switching between states it can show a completely different attenuation for an instant. That is a glitch, and in a transmit chain it means overdriving the next amplifier by 9 dB for a moment. Here is how I found and removed it in DSA50. The numbers are from simulation.</p>
<h2 id="neden-en">Where does the glitch come from?</h2>
<p>Each bit cell has series and shunt FETs whose gates are driven through resistors. Each FET gate charges with its own \\(R_g C_{{gg}}\\) time constant. The small bits have small FETs and are fast (≈ 0.3–0.8 ns); the 16 dB bit has large FETs and is slow (≈ 1.7 ns).</p>
<p>The worst transition is 15.5 → 16 dB (code 31 → 32): five small bits turn off while the 16 dB bit turns on. The shunt FETs of the small bits turn off before the series FETs of the 16 dB bit do, and for that short interval the chain barely attenuates. In simulation the envelope jumped +8.9 dB: the attenuation briefly dropped to ≈ 6.6 dB.</p>
{fig("proje/dsa50-kapi.webp", "Series and shunt FET gate voltages per bit for the 0 → 63 transition: the spread in time constants is visible.")}
<h2 id="denemeler-en">What was tried?</h2>
{_G_EN}
<p>Still getting +4.5 dB with an ideal gate source showed the problem was not the driver but the spread of the cells' time constants. Scaling the gate resistors to FET size equalised the time constants but was not enough on its own.</p>
<h2 id="cozum-en">The fix: add first, remove later</h2>
<p>The real fix was a rule: edges that <b>increase</b> attenuation are applied immediately, edges that <b>reduce</b> it are delayed (seven delay cells, ≈ 2.6 ns). During a transition the chain then never goes to less attenuation than either end state. The glitch changes direction: no longer a jump but a dip (at most 31.5 dB attenuation), which is the harmless direction for the following block.</p>
<p>In the final design the upward glitch is ≤ +0.34 dB (worst corner); what remains is the gate edge coupling into the RF path (video feedthrough). The price: settling to 0.1 dB takes ≤ 8.5 ns at the typical corner and ≤ 12.6 ns at the worst corner, and the RF cost of resistor scaling is ≈ 0.08 dB extra loss in the chain.</p>
<h2 id="ders-en">Lessons</h2>
<ul>
<li>Verifying a DSA with its 64 static states is not enough; transitions where many bits change at once must be simulated separately.</li>
<li>Isolating the problem by replacing the driver with an ideal source immediately shows where to look.</li>
<li>Sometimes the best fix is not to zero the error but to turn it in the harmless direction.</li>
</ul>
<p>The whole project: <a href="../projeler/dsa50.html">DSA50</a>.</p>
"""

# ================================================================== 4. PIN filtre bankası
PIN_TR = r"""
<p>Geniş bantlı bir vericinin çıkışında harmonikleri bastırmanın en yaygın yolu, bandı parçalara bölüp her parçaya ayrı bir alçak geçiren ya da bant geçiren filtre koymak ve doğru filtreyi anahtarla seçmek. UHF/VHF verici sistemleri için yaptığım anahtarlı filtre bankası (IEEE ELMAR 2024 bildirisi) 50 W'ı taşıyor ve 100 ns'nin altında anahtarlıyordu. Bu yazı o tür bir tasarımda PIN diyotların neden ve nasıl kullanıldığını anlatıyor; aşağıdaki hesaplar ders kitabı bağıntılarıyla yapılmış örneklerdir.</p>
<h2 id="neden">Neden PIN diyot?</h2>
<p>PIN diyot, RF'te akımla kontrol edilen bir dirençtir. İleri yönde DC akım geçtiğinde intrinsik bölgeye taşıyıcı dolar ve küçük bir seri direnç \(R_s\) gibi davranır; ters kutuplandığında küçük bir kapasite \(C_j\) olur. Taşıyıcı ömrü \(\tau\) RF periyodundan çok uzun olduğu sürece diyot RF sinyalini doğrultmaz; bu yüzden bir MOSFET anahtardan çok daha yüksek gücü doğrusal taşıyabilir.</p>
<h2 id="guc">50 W'ı taşımak</h2>
<p>50 Ω'da 50 W'ın tepe gerilimi ve akımı:</p>
$$V_p = \sqrt{2PZ_0} = 70.7\ \text{V}, \qquad I_{\text{rms}} = \sqrt{P/Z_0} = 1\ \text{A}$$
<p>Bundan iki kural çıkar. <b>Kapalı diyot</b>, RF tepe gerilimi ile ters kutuplama geriliminin toplamına dayanmalı ve RF tepesi diyotu ileri yöne itmemeli: ters kutuplama RF tepesinden büyük seçilir (uyumsuzlukta gerilim daha da artar). <b>Açık diyot</b> ise \(R_s\) üzerinde ısı üretir: \(R_s = 0.5\ \Omega\) ile \(I_{\text{rms}}^2 R_s = 0.5\) W. Bu küçük bir kayıp (seri diyotta ≈ 0.04 dB) ama küçük bir paket için ciddi bir ısıdır; ileri akımı artırmak \(R_s\)'i düşürür.</p>
<h2 id="hiz">100 ns altında anahtarlamak</h2>
<p>Diyotu kapatmak için intrinsik bölgedeki yükü \(Q \approx I_F\,\tau\) boşaltmak gerekir. Uzun ömürlü (güç dayanımı yüksek) diyotlar bu yüzden yavaştır. Hızlı anahtarlama için sürücü, geçiş anında kısa ve büyük bir ters akım darbesi verir; sonra kararlı ters gerilime oturur. Hız ile güç dayanımı arasındaki bu ödünleşim, diyot seçiminin merkezindedir.</p>
<h2 id="topoloji">Bankanın topolojisi</h2>
<ul>
<li>Her filtrenin girişinde ve çıkışında bir SPnT anahtar. Seri-şönt yapı, tek seri diyottan çok daha yüksek izolasyon verir.</li>
<li>Seçili olmayan kanallar ortak düğümü yüklememeli: kapalı kolun ortak düğümden bakınca açık devre gibi görünmesi gerekir. Kısa bağlantı ya da çeyrek dalga hat bunu sağlar.</li>
<li>DC besleme yolları (RF şok, DC blok) filtre bandının dışında rezonansa girmemeli; harmonik bandında kaçak yol açmamalı.</li>
<li>Filtre bantları, en kötü durumda ikinci harmoniğin bir sonraki filtrenin söndürme bandına düşeceği şekilde örtüştürülür.</li>
</ul>
<h2 id="ders">Pratik notlar</h2>
<p>Bu tür bir bankada ölçüm, tasarım kadar önemlidir: her kanal için araya girme kaybı, harmonik bastırma ve anahtarlama süresi ayrı ölçülür, güç testi tam güçte ve uyumsuz yükte de tekrarlanır. Aynı yıllarda üzerinde çalıştığım 30–49 MHz harmonik filtresi (RAST 2023) de bu yaklaşımın tek kanallı bir örneğidir.</p>
"""

PIN_EN = r"""
<p>The most common way to suppress harmonics at the output of a wideband transmitter is to split the band into pieces, give each piece its own low-pass or band-pass filter and select the right filter with a switch. The switched filter bank I built for UHF/VHF transmit systems (IEEE ELMAR 2024 paper) carried 50 W and switched in under 100 ns. This post explains why and how PIN diodes are used in such a design; the calculations below are examples with textbook relations.</p>
<h2 id="neden-en">Why PIN diodes?</h2>
<p>At RF, a PIN diode is a current-controlled resistor. With DC forward current the intrinsic region fills with carriers and the diode behaves like a small series resistance \(R_s\); reverse-biased it becomes a small capacitance \(C_j\). As long as the carrier lifetime \(\tau\) is much longer than the RF period, the diode does not rectify the RF signal, which is why it can carry far more power linearly than a MOSFET switch.</p>
<h2 id="guc-en">Carrying 50 W</h2>
<p>Peak voltage and current of 50 W in 50 Ω:</p>
$$V_p = \sqrt{2PZ_0} = 70.7\ \text{V}, \qquad I_{\text{rms}} = \sqrt{P/Z_0} = 1\ \text{A}$$
<p>Two rules follow. The <b>off diode</b> must withstand the RF peak plus the reverse bias, and the RF peak must not push the diode into forward conduction: the reverse bias is chosen larger than the RF peak (mismatch raises the voltage further). The <b>on diode</b> dissipates heat in \(R_s\): with \(R_s = 0.5\ \Omega\), \(I_{\text{rms}}^2 R_s = 0.5\) W. That is a small loss (≈ 0.04 dB for a series diode) but serious heat for a small package; more forward current lowers \(R_s\).</p>
<h2 id="hiz-en">Switching in under 100 ns</h2>
<p>To turn the diode off, the charge in the intrinsic region, \(Q \approx I_F\,\tau\), has to be removed. Long-lifetime (high-power) diodes are slow for that reason. For fast switching the driver gives a short, large reverse current pulse at the transition, then settles to a steady reverse voltage. This trade-off between speed and power handling is at the centre of diode selection.</p>
<h2 id="topoloji-en">Bank topology</h2>
<ul>
<li>An SPnT switch at the input and output of each filter. A series-shunt arrangement gives much higher isolation than a single series diode.</li>
<li>Unselected channels must not load the common node: an off arm must look like an open circuit from the common node. Short connections or a quarter-wave line achieve this.</li>
<li>DC feed paths (RF choke, DC block) must not resonate outside the filter band or open a leakage path in the harmonic band.</li>
<li>Filter bands overlap so that, in the worst case, the second harmonic falls in the stopband of the selected filter.</li>
</ul>
<h2 id="ders-en">Practical notes</h2>
<p>In a bank like this, measurement matters as much as design: insertion loss, harmonic suppression and switching time are measured per channel, and the power test is repeated at full power and into a mismatched load. The 30–49 MHz harmonic filter I worked on around the same time (RAST 2023) is a single-channel example of the same approach.</p>
"""

# ================================================================== 5. Pasiflik
PAS_TR = r"""
<p>EM çözücüden çıkan bir S-parametre dosyası "fizik" gibi görünür, ama her zaman fiziksel değildir. Kendi projelerimde iki kez, pasif bir yapının modelinin pasif olmadığını gördüm. Bu yazı bunun neden önemli olduğunu, nasıl kontrol edildiğini ve nasıl düzeltildiğini anlatıyor.</p>
<h2 id="tanim">Pasiflik ne demek?</h2>
<p>Pasif bir yapı güç üretemez: hangi uyarımı verirseniz verin, çıkan güç giren gücü aşamaz. S-parametre diliyle her frekansta</p>
$$\mathbf{I} - \mathbf{S}^{H}\mathbf{S} \succeq 0 \quad\Longleftrightarrow\quad \sigma_{\max}(\mathbf{S}) \le 1$$
<p>yani S matrisinin en büyük tekil değeri 1'i geçmemeli. İki port için bu, \(|S_{11}|^2 + |S_{21}|^2 \le 1\) gibi kolay kontrollerden daha sıkıdır: tek tek sütunlar iyi görünürken bir uyarım bileşimi güç üretebilir.</p>
<h2 id="nereden">Pasif olmayan model nereden çıkar?</h2>
<ul>
<li>FDTD koşusunun enerjisi yeterince sönmeden kesilmesi (kesme ölçütü gevşek).</li>
<li>Port tanımı ve referans düzlemi kaydırma (de-embedding) hataları.</li>
<li>Ağ (mesh) çözünürlüğünün yetersiz kaldığı yüksek frekanslar.</li>
<li>Rasyonel uydurma (vector fitting) sırasında pasifliğin zorlanmaması.</li>
</ul>
<h2 id="neden-onemli">Neden önemli?</h2>
<p>24 GHz PA'mın (PA24) giriş ağının EM modeli 37–72 GHz arasında pasif değildi: \(\sigma_{\max} = 1.125\). Çalışma frekansında etkisi yok gibi; ama kararlılık analizi 0.1–100 GHz tarandığı için, model o bantta "kazanç" ekleyerek sahte bir kararsızlık gösterebilir ya da gerçek bir kararsızlığı örtebilir. Transient benzetimlerde pasif olmayan bir model, enerjinin sınırsız büyümesine de yol açabilir.</p>
<h2 id="kontrol">Kontrol: üç satır Python</h2>
<pre><code>import numpy as np, skrf as rf
n = rf.Network("model.s2p")
smax = np.linalg.svd(n.s, compute_uv=False).max(axis=1)
print(n.f[smax &gt; 1] / 1e9, smax.max())</code></pre>
<p>Bunu her EM çıktısına, devreye koymadan önce uygulamak alışkanlık olmalı. Karşılıklı (reciprocal) bir yapıda \(S = S^T\) olduğu da aynı anda kontrol edilebilir.</p>
<h2 id="duzeltme">Düzeltme</h2>
<ul>
<li><b>Önce kaynağı düzeltin:</b> kesme ölçütünü sıkılaştırın (ör. −50 dB enerji), portları ve ağı kontrol edin.</li>
<li><b>Tekil değer kırpma:</b> her frekansta \(\mathbf{S} = \mathbf{U}\Sigma\mathbf{V}^H\) ayrıştırılır, 1'i aşan tekil değerler 1'in hemen altına (PA24'te 0.995) çekilir. Basit ve yerel; değişim küçükse yeterli.</li>
<li><b>Pasifliği zorlanan rasyonel model:</b> geniş bantta ve transient benzetimde en sağlam yol.</li>
</ul>
<p>Kırpma ya da zorlama sonucu değiştirir; ne kadar değiştirdiğini kaydedin. 165 GHz SPDT çalışmasında pasiflik ve karşılıklılık zorlaması S21'e ±0.3 dB belirsizlik ekledi ve bu, sonuçla birlikte raporlandı.</p>
<p>İlgili: <a href="openems-rf-muhendisi.html">RF mühendisi için openEMS</a>.</p>
"""

PAS_EN = r"""
<p>An S-parameter file from an EM solver looks like "physics", but it is not always physical. Twice in my own projects I found that the model of a passive structure was not passive. This post explains why that matters, how to check it and how to fix it.</p>
<h2 id="tanim-en">What does passivity mean?</h2>
<p>A passive structure cannot generate power: whatever the excitation, power out cannot exceed power in. In S-parameter terms, at every frequency</p>
$$\mathbf{I} - \mathbf{S}^{H}\mathbf{S} \succeq 0 \quad\Longleftrightarrow\quad \sigma_{\max}(\mathbf{S}) \le 1$$
<p>so the largest singular value of S must not exceed 1. For two ports this is stricter than easy checks like \(|S_{11}|^2 + |S_{21}|^2 \le 1\): individual columns can look fine while some combination of excitations generates power.</p>
<h2 id="nereden-en">Where do non-passive models come from?</h2>
<ul>
<li>Stopping an FDTD run before its energy has decayed enough (a loose end criterion).</li>
<li>Errors in port definition and reference-plane shifting (de-embedding).</li>
<li>High frequencies where the mesh resolution is not enough.</li>
<li>Rational fitting (vector fitting) without enforcing passivity.</li>
</ul>
<h2 id="neden-onemli-en">Why does it matter?</h2>
<p>The EM model of my 24 GHz PA's (PA24) input network was not passive between 37 and 72 GHz: \(\sigma_{\max} = 1.125\). It seems harmless at the operating frequency, but stability analysis is swept over 0.1–100 GHz, and in that band the model can add "gain" and show a fake instability or hide a real one. In transient simulation a non-passive model can also make energy grow without bound.</p>
<h2 id="kontrol-en">The check: three lines of Python</h2>
<pre><code>import numpy as np, skrf as rf
n = rf.Network("model.s2p")
smax = np.linalg.svd(n.s, compute_uv=False).max(axis=1)
print(n.f[smax &gt; 1] / 1e9, smax.max())</code></pre>
<p>Applying this to every EM output before it enters the circuit should be a habit. Reciprocity (\(S = S^T\)) can be checked at the same time.</p>
<h2 id="duzeltme-en">Fixing it</h2>
<ul>
<li><b>Fix the source first:</b> tighten the end criterion (e.g. −50 dB energy), check ports and mesh.</li>
<li><b>Singular-value clipping:</b> decompose \(\mathbf{S} = \mathbf{U}\Sigma\mathbf{V}^H\) at each frequency and pull singular values above 1 to just below it (0.995 in PA24). Simple and local; enough when the change is small.</li>
<li><b>A passivity-enforced rational model:</b> the most robust route for wideband and transient simulation.</li>
</ul>
<p>Clipping or enforcement changes the result; record by how much. In the 165 GHz SPDT work, enforcing passivity and reciprocity added ±0.3 dB uncertainty to S21, and that was reported with the result.</p>
<p>Related: <a href="openems-rf-muhendisi.html">openEMS for RF engineers</a>.</p>
"""

# ================================================================== 6. HB vs transient
_HB = [["Kazanç / Gain", "10.43 dB", "10.43 dB"], ["OP1dB", "22.19 dBm", "22.19 dBm"], ["Psat", "25.04 dBm", "25.01 dBm"],
       ["PAE @ P1dB", "18.99", "18.98"], ["2f0 / 3f0 @ P1dB", "−54.2 / −66.9 dBc", "−54.3 / −67.3 dBc"]]

HB_TR = f"""
<p>Bir güç yükseltecinin büyük işaret davranışını benzetmenin iki yolu var: zaman uzayında transient ve frekans uzayında harmonik denge (HB). Ticari araçlarda HB varsayılandır; açık kaynakta ngspice'ta HB yok, Xyce'ta var. 24 GHz PA'mı (PA24) ikisiyle de koştum. Sonuçlar örtüştü, ama örtüşmeden önce iki tuzak çıktı.</p>
<h2 id="fark">İki yöntem</h2>
<ul>
<li><b>Transient:</b> devreyi zamanda adım adım çözer, kararlı duruma gelmesini bekler, son periyotlardan FFT ile harmonikleri çıkarır. Her şeyi doğal olarak içerir (ısınma, bias ağının oturması), ama yavaştır ve oturmayı beklemek gerekir.</li>
<li><b>Harmonik denge:</b> çözümün N harmonikli bir Fourier serisi olduğunu varsayar ve doğrudan kararlı durumu bulur. Hızlıdır; yüksek Q'lu ağlar ve dağıtık elemanlar için uygundur. Ama N yeterli olmalı ve yavaş süreçleri (ısıl zaman sabitleri) kendiliğinden görmez.</li>
</ul>
<h2 id="sonuc">Sonuç: aynı sayılar</h2>
{tbl(["PA24, 24 GHz", "Xyce HB (N = 9)", "Transient"], _HB)}
<p>N = 5, 7, 9, 11 tarandı; 9'dan sonra sonuç değişmiyor. Nokta nokta fark |ΔPout| ≤ 0.03 dB, |ΔPAE| ≤ 0.28 puan. Küçük işarette Xyce ve ngspice AC çözümleri arasındaki fark ≤ 0.0013 dB.</p>
{fig("proje/pa24-hb.webp", "PA24: Xyce harmonik denge ve transient karşılaştırması.", 520)}
<h2 id="tuzak1">Tuzak 1: self-heating</h2>
<p>İlk karşılaştırmada küçük ama sistematik bir fark vardı. Kaynağı transient'in süresiydi: 3 ns'lik benzetim, HBT'nin ısıl zaman sabitine (≈ 5–7 ns) göre kısa; transistör ısınmasını tamamlamadan ölçüm alınıyordu. 30 ns'lik transient HB ile örtüştü. Kural: transient süresini en yavaş zaman sabitinin birkaç katı seçin, yalnız RF periyoduna bakmayın.</p>
<h2 id="tuzak2">Tuzak 2: aynı model, farklı okuma</h2>
<p>PDK'nın HBT model kartında aşırı faz (excess phase, td) parametresi Xyce'ta açık, ngspice'ta kapalı çalışıyordu. Açıkken kazanç +0.29 dB, OP1dB −0.19 dBm değişiyor; bu da OP1dB'yi hedefin tam sınırına getiriyordu. Karşılaştırmayı adil yapmak için iki simülatörü aynı ayara çekmek gerekti. Kural: iki simülatörü karşılaştırmadan önce model bayraklarını eşitleyin.</p>
<h2 id="ne-zaman">Hangisini ne zaman?</h2>
<ul>
<li>Tasarım döngüsü, load-pull ve tarama: <b>HB</b> (hızlı).</li>
<li>Bias ağının oturması, ısınma, darbeli çalışma, başlangıç davranışı: <b>transient</b>.</li>
<li>Kritik sayılar: ikisiyle de, farkı açıklayarak.</li>
</ul>
<p>Projenin tamamı: <a href="../projeler/pa24.html">PA24</a>.</p>
"""

HB_EN = f"""
<p>There are two ways to simulate a power amplifier's large-signal behaviour: transient in the time domain and harmonic balance (HB) in the frequency domain. HB is the default in commercial tools; in open source, ngspice has no HB but Xyce does. I ran my 24 GHz PA (PA24) with both. The results agreed, but two traps came up before they did.</p>
<h2 id="fark-en">Two methods</h2>
<ul>
<li><b>Transient:</b> solves the circuit step by step in time, waits for steady state and extracts harmonics from the last periods with an FFT. It naturally includes everything (heating, bias network settling) but is slow and needs settling time.</li>
<li><b>Harmonic balance:</b> assumes the solution is a Fourier series with N harmonics and finds the steady state directly. Fast, and good with high-Q networks and distributed elements. But N must be large enough, and it does not see slow processes (thermal time constants) on its own.</li>
</ul>
<h2 id="sonuc-en">Result: the same numbers</h2>
{tbl(["PA24, 24 GHz", "Xyce HB (N = 9)", "Transient"], _HB)}
<p>N = 5, 7, 9, 11 were swept; the result does not change beyond 9. Point by point |ΔPout| ≤ 0.03 dB and |ΔPAE| ≤ 0.28 points. In small signal, Xyce and ngspice AC solutions differ by ≤ 0.0013 dB.</p>
{fig("proje/pa24-hb.webp", "PA24: Xyce harmonic balance vs transient.", 520)}
<h2 id="tuzak1-en">Trap 1: self-heating</h2>
<p>The first comparison had a small but systematic gap. Its source was the transient length: a 3 ns run is short compared with the HBT's thermal time constant (≈ 5–7 ns), so the measurement was taken before the transistor finished heating up. A 30 ns transient matched HB. Rule: choose the transient length as several times the slowest time constant, not only the RF period.</p>
<h2 id="tuzak2-en">Trap 2: same model, different reading</h2>
<p>The excess phase (td) parameter in the PDK's HBT model card was active in Xyce and inactive in ngspice. With it on, gain changes by +0.29 dB and OP1dB by −0.19 dBm, which put OP1dB right at the target limit. A fair comparison needed both simulators on the same setting. Rule: align model flags before comparing two simulators.</p>
<h2 id="ne-zaman-en">Which one when?</h2>
<ul>
<li>Design iterations, load-pull and sweeps: <b>HB</b> (fast).</li>
<li>Bias network settling, heating, pulsed operation, start-up behaviour: <b>transient</b>.</li>
<li>Critical numbers: both, with the difference explained.</li>
</ul>
<p>The whole project: <a href="../projeler/pa24.html">PA24</a>.</p>
"""

# ================================================================== 7. openEMS
EMS_TR = r"""
<p>openEMS, açık kaynak bir FDTD (zaman uzayında sonlu farklar) EM çözücüsü. Son projelerimde endüktörleri, hatları, pedleri, Wilkinson bölücüleri ve 165 GHz'te 9 portlu bir anahtar ağını onunla benzettim. Ticari bir araçtan gelen biri için ilk haftalarda bilinmesi gerekenleri, kendi hatalarımdan derledim.</p>
<h2 id="fdtd">FDTD'yi kısaca bilmek</h2>
<p>FDTD alanı bir ızgara üzerinde zamanda adım adım ilerletir. Bundan üç pratik sonuç çıkar: (1) ağ inceldikçe zaman adımı da küçülür, koşu süresi hızla uzar; (2) geniş bant tek koşuda gelir (Gauss darbe); (3) koşunun ne zaman durduğu sonucu doğrudan etkiler.</p>
<h2 id="ag">Ağ (mesh)</h2>
<ul>
<li><b>Üçte bir kuralı:</b> metal kenarında ızgara çizgisini kenara koymak yerine, kenarın üçte biri içeride ve üçte ikisi dışarıda kalacak biçimde iki çizgi koymak, kenar akımının yığılmasını daha doğru yakalar.</li>
<li><b>Yakınsama:</b> her yapıyı en az iki ağ yoğunluğunda koşun. GAS-4'te üç ağda GCPW empedansı 48.5–50.7 Ω arasında dağıldı (±1.2 Ω); 165 GHz SPDT'de 1 µm ve 2 µm ağ arasındaki fark ≤ 0.018 kaldı.</li>
<li><b>Simetri:</b> simetrik bir yapıda ağ da simetrik olmalı; yoksa ağ kendi başına dengesizlik üretir.</li>
</ul>
<h2 id="port">Portlar: hataların çoğu burada</h2>
<p>İki projede en büyük hatayı port tanımı yaptı:</p>
<ul>
<li>GAS-4'te Wilkinson kademesinde 3.45° faz dengesizliği çıktı. Neden kart değil, modeldi: port kesimi bir kolun bacağını sıfır genişliğe indiriyordu. Düzeltilince 0.011°.</li>
<li>165 GHz SPDT'de bir port kenarı tanım hatası 9 portun 17 kenarını etkiliyordu. Düzeltince sonuçlar ≤ 0.3 dB değişti.</li>
</ul>
<p>Kural: her yeni kurulumda önce düz bir 50 Ω hat koşun. İki farklı boyda hat koşmak, port parazitiğini (seri L, şönt C) hattan ayırmayı sağlar. GAS-4'te bu kontrolle port parazitiği 1.7 GHz'te ≈ 0.55 Ω reaktans çıktı, yani ihmal edilebilir.</p>
<h2 id="sinir">Sınırlar ve bitiş</h2>
<ul>
<li>Açık uzaya bakan yüzeyde PML, kutu içindeki yapılarda PEC duvar. PML'nin yapıya uzaklığını değiştirip sonucun değişmediğini görün (GAS-4'te hava 5 → 8 mm: |ΔS| ≤ 0.0002).</li>
<li>Bitiş ölçütü olarak enerjinin −50 dB'e düşmesi iyi bir başlangıç. Erken kesilen koşu pasif olmayan sonuç üretebilir.</li>
</ul>
<h2 id="iletken">İletken kalınlığı ve kayıp</h2>
<p>Sıfır kalınlıklı levha hızlıdır ama empedansı yanıltabilir: GAS-4'te Z0 %6–8, εeff %6 yüksek çıktı. Kalın PEC iletken (35 µm) ölçülen yapıya çok daha yakın. Kaybı ayrı ele almak gerekir: iletken ve dielektrik kaybını devre tarafında eklemek pratik bir yol, ama deri etkisi düzeltilmezse sonuç iyimser kalır (SPDT'de ≈ 0.1 dB).</p>
<h2 id="son">Son kontrol</h2>
<p>EM çıktısını devreye koymadan önce pasifliğini ve karşılıklılığını kontrol edin: <a href="em-modeli-pasiflik.html">EM modeli pasif değilse ne olur?</a></p>
"""

EMS_EN = r"""
<p>openEMS is an open-source FDTD (finite-difference time-domain) EM solver. In my recent projects I used it to simulate inductors, lines, pads, Wilkinson dividers and a 9-port switch network at 165 GHz. Here is what someone coming from a commercial tool should know in the first weeks, collected from my own mistakes.</p>
<h2 id="fdtd-en">FDTD in brief</h2>
<p>FDTD advances the fields on a grid step by step in time. Three practical consequences: (1) a finer mesh also means a smaller time step, so run time grows quickly; (2) a wide band comes from one run (Gaussian pulse); (3) when the run stops directly affects the result.</p>
<h2 id="ag-en">Mesh</h2>
<ul>
<li><b>The one-third rule:</b> instead of putting a grid line on a metal edge, put two lines with one third of the cell inside and two thirds outside; this captures edge current crowding more accurately.</li>
<li><b>Convergence:</b> run every structure at least at two mesh densities. In GAS-4 the GCPW impedance spread between 48.5 and 50.7 Ω across three meshes (±1.2 Ω); in the 165 GHz SPDT the difference between 1 µm and 2 µm meshes stayed ≤ 0.018.</li>
<li><b>Symmetry:</b> a symmetric structure needs a symmetric mesh, or the mesh creates imbalance on its own.</li>
</ul>
<h2 id="port-en">Ports: where most errors live</h2>
<p>In two projects the biggest error came from port definition:</p>
<ul>
<li>In GAS-4 a Wilkinson stage showed 3.45° phase imbalance. The cause was the model, not the board: the port cut reduced one leg of an arm to zero width. Fixed: 0.011°.</li>
<li>In the 165 GHz SPDT a port-edge definition error affected 17 edges across 9 ports. Fixing it changed the results by ≤ 0.3 dB.</li>
</ul>
<p>Rule: in every new setup, first run a plain 50 Ω line. Running two line lengths separates the port parasitics (series L, shunt C) from the line. In GAS-4 this check put the port parasitic at ≈ 0.55 Ω of reactance at 1.7 GHz, negligible.</p>
<h2 id="sinir-en">Boundaries and stopping</h2>
<ul>
<li>PML on surfaces facing open space, PEC walls for structures inside a box. Move the PML further from the structure and confirm the result does not change (GAS-4, air 5 → 8 mm: |ΔS| ≤ 0.0002).</li>
<li>An end criterion of energy down to −50 dB is a good start. A run cut too early can produce a non-passive result.</li>
</ul>
<h2 id="iletken-en">Conductor thickness and loss</h2>
<p>A zero-thickness sheet is fast but can mislead on impedance: in GAS-4 it gave Z0 6–8 % and εeff 6 % high. A thick PEC conductor (35 µm) is much closer to the real structure. Loss needs separate treatment: adding conductor and dielectric loss on the circuit side is practical, but without skin-effect correction the result stays optimistic (≈ 0.1 dB in the SPDT).</p>
<h2 id="son-en">Final check</h2>
<p>Before putting an EM output into a circuit, check its passivity and reciprocity: <a href="em-modeli-pasiflik.html">What if an EM model is not passive?</a></p>
"""

# ================================================================== 8. CRPA
CRPA_TR = r"""
<p>GNSS sinyali yere çok zayıf ulaşır: GPS L1 C/A için şartnamedeki en düşük alınan güç −128.5 dBm. Alıcının 2 MHz'lik bandındaki ısıl gürültü yaklaşık −111 dBm; yani sinyal gürültünün ≈ 17 dB altında ve yalnız korelasyon kazancı sayesinde çözülebiliyor. Bu yüzden birkaç watt'lık bir karıştırıcı kilometrelerce uzaktan alıcıyı kör edebilir. CRPA (kontrollü alım örüntülü anten), bu soruna dizi işleme ile cevap verir. Bu yazı temel fikirleri anlatıyor; etkileşimli hâli sitedeki <a href="../crpa/index.html">Anti-Jam Araştırma Hattı</a>nda.</p>
<h2 id="fikir">Fikir: karıştırıcıya sıfır çevirmek</h2>
<p>N elemanlı bir dizide her elemanın çıkışı karmaşık bir ağırlıkla çarpılıp toplanır. Ağırlıklar, karıştırıcının geldiği yönde örüntüde derin bir sıfır olacak biçimde seçilir. N elemanlı bir dizi en fazla N − 1 bağımsız karıştırıcıya sıfır yönlendirebilir: 4 elemanlı bir CRPA üç, 7 elemanlı biri altı karıştırıcıya kadar.</p>
<h2 id="pi">Güç ters çevirme (power inversion)</h2>
<p>En basit ve en yaygın algoritma: bir referans elemanın ağırlığı 1'e sabitlenir, toplam çıkış gücü en aza indirilir.</p>
$$\min_{\mathbf{w}}\ \mathbf{w}^H\mathbf{R}\,\mathbf{w} \quad \text{koşul: } w_1 = 1$$
<p>GNSS sinyali gürültünün altında olduğundan çıkış gücüne katkısı yok sayılabilir; gücü en aza indirmek, karıştırıcıları bastırmak demektir. Uydu yönünü bilmeye gerek yoktur. Bedeli: örüntü uyduyu da kazara zayıflatabilir.</p>
<h2 id="mvdr">MVDR: uyduyu koruyarak bastırmak</h2>
<p>Uydu yönleri biliniyorsa (alıcı efemeristen ve tutumdan hesaplar), o yönde kazanç 1'de tutularak güç en aza indirilir:</p>
$$\mathbf{w} = \frac{\mathbf{R}^{-1}\mathbf{a}(\theta_s)}{\mathbf{a}^H(\theta_s)\,\mathbf{R}^{-1}\mathbf{a}(\theta_s)}$$
<p>Birden çok uyduya aynı anda kısıt koymak LCMV'ye götürür. Bunun bedeli doğru dizi kalibrasyonudur: \(\mathbf{a}(\theta)\) yönlendirme vektörü elemanların gerçek faz ve genlik cevabını yansıtmalı.</p>
<h2 id="smi">Kovaryansı tahmin etmek</h2>
<p>\(\mathbf{R}\) bilinmez; örneklerden tahmin edilir (SMI). Reed–Mallett–Brennan kuralına göre optimuma 3 dB yaklaşmak için yaklaşık 2N bağımsız örnek gerekir. Az elemanlı bir CRPA'da bu çok hızlıdır; asıl zorluk hareketli karıştırıcıları ve platform dönüşünü izlemek.</p>
<h2 id="stap">Geniş bant ve STAP</h2>
<p>Tek ağırlık tek frekansta doğru sıfır üretir. Geniş bantlı bir karıştırıcıda sıfır bandın kenarlarında dolar. Çözüm, her elemana bir FIR filtre koyup ağırlıkları hem uzayda hem zamanda seçmektir (uzay-zaman uyarlamalı işleme, STAP). Serbestlik derecesi artar, karıştırıcının bant genişliği boyunca derinlik korunur.</p>
<h2 id="rf">RF tarafının payı</h2>
<p>Algoritma ne kadar iyi olursa olsun, kanalların doğrusal kalması gerekir: güçlü karıştırıcı LNA'yı sıkıştırırsa sıfır derinliği çöker. Kanallar arası genlik ve faz uyumu, kalibrasyon ve ADC dinamik aralığı, elde edilebilecek bastırmanın üst sınırını belirler.</p>
"""

CRPA_EN = r"""
<p>GNSS signals arrive at the ground very weak: the specified minimum received power for GPS L1 C/A is −128.5 dBm. Thermal noise in the receiver's 2 MHz bandwidth is about −111 dBm, so the signal is ≈ 17 dB below noise and is recovered only through correlation gain. That is why a jammer of a few watts can blind a receiver from kilometres away. A CRPA (controlled reception pattern antenna) answers this with array processing. This post covers the basic ideas; the interactive version is the site's <a href="../crpa/index.html">Anti-Jam Research Line</a>.</p>
<h2 id="fikir-en">The idea: point a null at the jammer</h2>
<p>In an N-element array each element's output is multiplied by a complex weight and summed. The weights are chosen so the pattern has a deep null in the jammer's direction. An N-element array can null at most N − 1 independent jammers: three for a 4-element CRPA, six for a 7-element one.</p>
<h2 id="pi-en">Power inversion</h2>
<p>The simplest and most common algorithm: fix one reference element's weight at 1 and minimise the total output power.</p>
$$\min_{\mathbf{w}}\ \mathbf{w}^H\mathbf{R}\,\mathbf{w} \quad \text{subject to } w_1 = 1$$
<p>Since the GNSS signal is below noise, its contribution to output power can be ignored; minimising power means suppressing jammers. No satellite directions are needed. The price: the pattern may also attenuate a satellite by accident.</p>
<h2 id="mvdr-en">MVDR: suppress while protecting the satellite</h2>
<p>If satellite directions are known (the receiver computes them from ephemeris and attitude), power is minimised while keeping unit gain in that direction:</p>
$$\mathbf{w} = \frac{\mathbf{R}^{-1}\mathbf{a}(\theta_s)}{\mathbf{a}^H(\theta_s)\,\mathbf{R}^{-1}\mathbf{a}(\theta_s)}$$
<p>Constraining several satellites at once leads to LCMV. The price is accurate array calibration: the steering vector \(\mathbf{a}(\theta)\) must reflect the elements' real phase and amplitude response.</p>
<h2 id="smi-en">Estimating the covariance</h2>
<p>\(\mathbf{R}\) is unknown and is estimated from samples (SMI). By the Reed–Mallett–Brennan rule, about 2N independent samples get within 3 dB of the optimum. For a CRPA with few elements that is very fast; the real challenge is tracking moving jammers and platform rotation.</p>
<h2 id="stap-en">Wideband and STAP</h2>
<p>A single weight produces an exact null at one frequency. With a wideband jammer the null fills in at the band edges. The fix is an FIR filter behind each element, choosing weights in both space and time (space-time adaptive processing, STAP). Degrees of freedom increase and depth holds across the jammer's bandwidth.</p>
<h2 id="rf-en">The RF side's share</h2>
<p>However good the algorithm, the channels must stay linear: if a strong jammer compresses the LNA, the null depth collapses. Channel-to-channel amplitude and phase matching, calibration and ADC dynamic range set the upper limit on the suppression you can get.</p>
"""

# ================================================================== 9. Qubit okuma
QB_TR = r"""
<p>Süperiletken bir kuantum bilgisayarın içine bakan bir RF mühendisi tanıdık şeyler görür: 4–8 GHz sinyaller, rezonatörler, sirkülatörler, düşük gürültülü yükselteçler, IQ demodülasyonu. Fark, sinyalin birkaç fotonluk olması ve her şeyin 10 mK'de çalışması. Bu yazı, qubit okumayı (readout) bir alıcı zinciri gibi anlatıyor. Daha ayrıntılısı <a href="https://dorukyldn.github.io/quantum/">Kuantum Tezgâhı</a> portalında.</p>
<h2 id="dispersif">Dispersif okuma</h2>
<p>Qubit, bir mikrodalga rezonatörüne zayıf bağlanır. Qubit doğrudan ölçülmez; rezonatörün frekansı qubitin durumuna göre biraz kayar (dispersif kayma, \(\chi\)):</p>
$$\omega_r \rightarrow \omega_r \pm \chi$$
<p>Rezonatöre kısa bir mikrodalga darbesi gönderilir ve yansıyan ya da geçen sinyalin fazı ölçülür. Qubit |0⟩'daysa faz bir yöne, |1⟩'deyse öbür yöne döner. RF diliyle: durumla değişen bir yük empedansının S11 fazını okuyoruz.</p>
<h2 id="zincir">Alıcı zinciri</h2>
<ul>
<li><b>Sürme hattı:</b> oda sıcaklığından inen hatta her soğuk katta zayıflatıcılar vardır (toplam ≈ 60 dB mertebesinde). Amaç sinyali değil, oda sıcaklığının ısıl gürültüsünü bastırmak: 300 K gürültü qubite ulaşırsa durumu bozar.</li>
<li><b>Sirkülatör / izolatör:</b> yükselteçlerden geri yansıyan gürültüyü qubitten uzak tutar.</li>
<li><b>Kuantum sınırlı yükselteç (JPA, TWPA):</b> en soğuk katta, ilk kazanç. Friis burada da geçerli: zincirin gürültüsünü ilk katın gürültüsü belirler.</li>
<li><b>HEMT (≈ 4 K):</b> ikinci kat; gürültü sıcaklığı birkaç kelvin.</li>
<li><b>Oda sıcaklığı:</b> ek yükselteçler, IQ demodülasyon, ADC ve tümleşik (integrate) karar.</li>
</ul>
<h2 id="snr">Okuma SNR'ı</h2>
<p>Ölçüm, IQ düzleminde iki bulut olarak görünür: biri |0⟩, biri |1⟩ için. Bulutların merkezleri arasındaki uzaklık sinyalle, genişlikleri zincirin gürültüsüyle belirlenir. Okuma doğruluğu bulutların ne kadar ayrıldığına bağlıdır. SNR'ı artırmanın üç yolu var: daha fazla foton (ama çok foton qubiti bozar), daha uzun integrasyon (ama qubit bu sürede kendiliğinden bozunabilir) ve daha düşük gürültülü bir ilk kat. Bu yüzden kuantum sınırlı yükselteçler okumanın kilit parçasıdır.</p>
<h2 id="rf">RF mühendisinin katkısı</h2>
<p>Bu zincirdeki sorunların çoğu klasik RF sorunlarıdır: hat zayıflatma bütçesi, ısıl yük, sirkülatör izolasyonu, kablo ve konnektör kayıpları, empedans uyumsuzluğundan doğan dalgalanma, LO kaçağı ve IQ dengesizliği. Kuantum tarafını bilmeden de bu zincire çok şey katmak mümkün.</p>
"""

QB_EN = r"""
<p>An RF engineer looking inside a superconducting quantum computer sees familiar things: 4–8 GHz signals, resonators, circulators, low-noise amplifiers, IQ demodulation. The difference is that the signal is a few photons and everything runs at 10 mK. This post describes qubit readout as a receiver chain. More detail is on the <a href="https://dorukyldn.github.io/quantum/">Quantum Bench</a> portal.</p>
<h2 id="dispersif-en">Dispersive readout</h2>
<p>The qubit is weakly coupled to a microwave resonator. The qubit is not measured directly; the resonator frequency shifts slightly depending on the qubit state (the dispersive shift, \(\chi\)):</p>
$$\omega_r \rightarrow \omega_r \pm \chi$$
<p>A short microwave pulse is sent to the resonator and the phase of the reflected or transmitted signal is measured. If the qubit is in |0⟩ the phase turns one way, in |1⟩ the other. In RF terms: we are reading the S11 phase of a load whose impedance depends on the state.</p>
<h2 id="zincir-en">The receive chain</h2>
<ul>
<li><b>Drive line:</b> the line coming down from room temperature has attenuators at each cold stage (on the order of 60 dB in total). The goal is not to attenuate the signal but the thermal noise of room temperature: 300 K noise reaching the qubit would disturb its state.</li>
<li><b>Circulator / isolator:</b> keeps noise reflected back from the amplifiers away from the qubit.</li>
<li><b>Quantum-limited amplifier (JPA, TWPA):</b> the first gain, at the coldest stage. Friis applies here too: the first stage sets the chain's noise.</li>
<li><b>HEMT (≈ 4 K):</b> the second stage, with a noise temperature of a few kelvin.</li>
<li><b>Room temperature:</b> more amplifiers, IQ demodulation, ADC and an integrate-and-decide step.</li>
</ul>
<h2 id="snr-en">Readout SNR</h2>
<p>The measurement shows up as two clouds in the IQ plane: one for |0⟩, one for |1⟩. The distance between their centres is set by the signal, their width by the chain's noise. Readout fidelity depends on how well the clouds separate. There are three ways to raise SNR: more photons (but too many disturb the qubit), longer integration (but the qubit may decay meanwhile), and a lower-noise first stage. That is why quantum-limited amplifiers are a key part of readout.</p>
<h2 id="rf-en">What an RF engineer brings</h2>
<p>Most problems in this chain are classic RF problems: line attenuation budget, heat load, circulator isolation, cable and connector loss, ripple from impedance mismatch, LO leakage and IQ imbalance. You can add a lot to this chain without knowing the quantum side.</p>
"""


def _p(url, title, read, lead, tags, toc_tr, toc_en, tr, en):
    return dict(url=url, title=title, read=read, lead=lead, tags=tags, toc_tr=toc_tr,
                toc_en=[(a + "-en", b) for a, b in toc_en], tr=tr, en=en, date=DATE3, pub=PUB3)


POSTS3 = [
    _p("blog/xpa3-uc-birlestirme.html",
       ("Aynı GaN katı, üç birleştirme: balanced, push-pull, Wilkinson", "One GaN stage, three combiners: balanced, push-pull, Wilkinson"),
       ("6 dk okuma", "6 min read"),
       ("XPA3'ün üç kartı aynı güç katını kullanıyor; güç ve verim neredeyse aynı, uyum ve kayıp değil. Hangi topoloji ne zaman?",
        "XPA3's three boards share one power stage; power and efficiency are almost identical, match and loss are not. Which topology when?"),
       ("power-amplifier", "gan", "x-band"),
       [("uc", "Üç yol"), ("sonuc", "Sonuçlar"), ("uyum", "Giriş uyumu"), ("denge", "Dengesizlik"), ("hangisi", "Hangisi ne zaman?")],
       [("uc", "Three ways"), ("sonuc", "Results"), ("uyum", "Input match"), ("denge", "Imbalance"), ("hangisi", "Which when?")],
       XPA_TR, XPA_EN),
    _p("blog/gnss-bolucu-denge.html",
       ("Aktif GNSS bölücü: dört çıkışı aynı tutmak", "An active GNSS splitter: keeping four outputs identical"),
       ("6 dk okuma", "6 min read"),
       ("GAS-4'ten notlar: 0 dB kazançta NF sınırı, tek kademe Wilkinson'ın yetmesi, simetrik RF ağacı ve antene DC'yi kimin vereceği.",
        "Notes from GAS-4: the NF limit at 0 dB gain, why one Wilkinson section is enough, a symmetric RF tree and who powers the antenna."),
       ("gnss", "wilkinson", "lna"),
       [("mimari", "Mimari"), ("nf", "NF sınırı"), ("izolasyon", "İzolasyon"), ("denge", "Denge"), ("dc", "Antene DC")],
       [("mimari", "Architecture"), ("nf", "NF limit"), ("izolasyon", "Isolation"), ("denge", "Balance"), ("dc", "Antenna DC")],
       GAS_TR, GAS_EN),
    _p("blog/dsa-glitch.html",
       ("Adımlı zayıflatıcıda glitch: +8.9 dB'den +0.3 dB'e", "Glitch in a step attenuator: from +8.9 dB to +0.3 dB"),
       ("5 dk okuma", "5 min read"),
       ("DSA50'de durumlar arası geçişte görülen anlık sıçramanın kaynağı ve onu zararsız yöne çeviren basit kural.",
        "Where the momentary jump between DSA50 states came from, and the simple rule that turned it in the harmless direction."),
       ("rfic", "attenuator", "open-pdk"),
       [("neden", "Kaynak"), ("denemeler", "Denemeler"), ("cozum", "Çözüm"), ("ders", "Dersler")],
       [("neden", "Source"), ("denemeler", "Attempts"), ("cozum", "The fix"), ("ders", "Lessons")],
       DSA_TR, DSA_EN),
    _p("blog/pin-diyot-filtre-bankasi.html",
       ("PIN diyotlu anahtarlı filtre bankası: 50 W ve 100 ns", "A PIN-diode switched filter bank: 50 W and 100 ns"),
       ("5 dk okuma", "5 min read"),
       ("Geniş bantlı bir vericide harmonikleri anahtarlı filtrelerle bastırmak: PIN diyotun güç dayanımı, anahtarlama hızı ve bankanın topolojisi.",
        "Suppressing harmonics in a wideband transmitter with switched filters: PIN diode power handling, switching speed and bank topology."),
       ("filter", "pin-diode", "vhf-uhf"),
       [("neden", "Neden PIN?"), ("guc", "50 W"), ("hiz", "100 ns"), ("topoloji", "Topoloji"), ("ders", "Pratik")],
       [("neden", "Why PIN?"), ("guc", "50 W"), ("hiz", "100 ns"), ("topoloji", "Topology"), ("ders", "Practice")],
       PIN_TR, PIN_EN),
    _p("blog/em-modeli-pasiflik.html",
       ("EM modeli pasif değilse ne olur?", "What if an EM model is not passive?"),
       ("5 dk okuma", "5 min read"),
       ("Pasif bir yapının S-parametresi güç üretiyorsa: neden olur, kararlılık analizini nasıl bozar, nasıl kontrol edilip düzeltilir.",
        "When a passive structure's S-parameters generate power: why it happens, how it corrupts stability analysis, how to check and fix it."),
       ("em", "s-parameters", "open-pdk"),
       [("tanim", "Tanım"), ("nereden", "Nereden çıkar?"), ("neden-onemli", "Neden önemli?"), ("kontrol", "Kontrol"), ("duzeltme", "Düzeltme")],
       [("tanim", "Definition"), ("nereden", "Where from?"), ("neden-onemli", "Why it matters"), ("kontrol", "The check"), ("duzeltme", "Fixing it")],
       PAS_TR, PAS_EN),
    _p("blog/harmonik-denge-transient.html",
       ("Harmonik denge mi, transient mı?", "Harmonic balance or transient?"),
       ("5 dk okuma", "5 min read"),
       ("PA24'ü Xyce harmonik denge ve transient ile koşmak: sonuçlar örtüştü, ama önce self-heating ve bir model bayrağı tuzağı çıktı.",
        "Running PA24 with Xyce harmonic balance and transient: the results agreed, but a self-heating trap and a model-flag trap came first."),
       ("power-amplifier", "simulation", "open-pdk"),
       [("fark", "İki yöntem"), ("sonuc", "Sonuç"), ("tuzak1", "Self-heating"), ("tuzak2", "Model bayrağı"), ("ne-zaman", "Ne zaman?")],
       [("fark", "Two methods"), ("sonuc", "Result"), ("tuzak1", "Self-heating"), ("tuzak2", "Model flag"), ("ne-zaman", "When?")],
       HB_TR, HB_EN),
    _p("blog/openems-rf-muhendisi.html",
       ("RF mühendisi için openEMS: ilk haftaların notları", "openEMS for RF engineers: notes from the first weeks"),
       ("6 dk okuma", "6 min read"),
       ("Açık kaynak FDTD çözücüyle çalışırken ağ, port, sınır ve iletken modeli hakkında kendi hatalarımdan derlediğim kurallar.",
        "Rules on mesh, ports, boundaries and conductor models for the open-source FDTD solver, collected from my own mistakes."),
       ("em", "openems", "simulation"),
       [("fdtd", "FDTD"), ("ag", "Ağ"), ("port", "Portlar"), ("sinir", "Sınırlar"), ("iletken", "İletken"), ("son", "Son kontrol")],
       [("fdtd", "FDTD"), ("ag", "Mesh"), ("port", "Ports"), ("sinir", "Boundaries"), ("iletken", "Conductors"), ("son", "Final check")],
       EMS_TR, EMS_EN),
    _p("blog/crpa-anti-jam-temelleri.html",
       ("CRPA ile anti-jam temelleri", "Anti-jam basics with a CRPA"),
       ("6 dk okuma", "6 min read"),
       ("GNSS neden kolay karıştırılır, dizi bir karıştırıcıya nasıl sıfır çevirir: güç ters çevirme, MVDR, SMI ve STAP.",
        "Why GNSS is easy to jam and how an array points a null at a jammer: power inversion, MVDR, SMI and STAP."),
       ("gnss", "anti-jam", "phased-array"),
       [("fikir", "Fikir"), ("pi", "Güç ters çevirme"), ("mvdr", "MVDR"), ("smi", "SMI"), ("stap", "STAP"), ("rf", "RF tarafı")],
       [("fikir", "The idea"), ("pi", "Power inversion"), ("mvdr", "MVDR"), ("smi", "SMI"), ("stap", "STAP"), ("rf", "RF side")],
       CRPA_TR, CRPA_EN),
    _p("blog/qubit-okuma-rf.html",
       ("RF mühendisi gözüyle süperiletken qubit okuması", "Superconducting qubit readout through an RF engineer's eyes"),
       ("5 dk okuma", "5 min read"),
       ("Dispersif okumayı bir alıcı zinciri gibi okumak: rezonatör, zayıflatıcılar, sirkülatörler, kuantum sınırlı yükselteç ve IQ bulutları.",
        "Reading dispersive readout as a receive chain: resonator, attenuators, circulators, quantum-limited amplifier and IQ clouds."),
       ("quantum", "lna", "receiver"),
       [("dispersif", "Dispersif okuma"), ("zincir", "Alıcı zinciri"), ("snr", "SNR"), ("rf", "RF katkısı")],
       [("dispersif", "Dispersive readout"), ("zincir", "Receive chain"), ("snr", "SNR"), ("rf", "RF's share")],
       QB_TR, QB_EN),
]
