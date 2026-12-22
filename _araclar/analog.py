"""Analog Tezgâhı: Razavi Elektronik 1-2 ders notlarına bağlı etkileşimli modüller.

Altı modül: tek transistörlü katlar, akım aynası ve diferansiyel çift, frekans cevabı,
geri besleme, kararlılık ve iki katlı op-amp tasarım akışı.
Hesaplar iki yoldan yapılır: ders notlarındaki el formülleri ve sayfadaki küçük karmaşık
düğüm analizi (MNA) çözücüsü. İkisi yan yana gösterilir.
Modeller: uzun kanal kare yasası (MOS), Ebers-Moll küçük sinyal (BJT). Değerler öğretim amaçlı örnektir.
"""

from etkilesimli import COMMON_JS, head

N = "../../ders-notlari/razavi/"


def _ln(t, codes):
    return " · ".join(f'<a href="{N}{c.lower()}.html">{c}</a>' for c in codes)


def tezgah(t, b):
    L = lambda c: _ln(t, c)  # noqa: E731
    body = head(t, b, t("Araçlar · Analog", "Tools · Analog"), "Analog <em>Tezgâhı</em>", "Analog <em>Bench</em>",
                "Razavi Elektronik 1–2 derslerinin etkileşimli eşlikçisi. Her modülde el formülü ile sayfanın kendi düğüm analizi çözücüsünün sonucu yan yana durur; aradaki fark, formülün hangi yaklaşımı yaptığını gösterir.",
                "An interactive companion to Razavi's Electronics 1–2 lectures. Each module shows the hand formula next to the result of the page's own nodal-analysis solver; the difference shows which approximation the formula makes.")
    body += f"""
<nav class="jump" style="margin-top:26px"><a href="#diyot">{t("1 · Diyot ve doğrultucu", "1 · Diode and rectifier")}</a><a href="#tek">{t("2 · Tek transistör", "2 · Single transistor")}</a><a href="#kaskod">{t("3 · Kaskod", "3 · Cascode")}</a><a href="#ayna">{t("4 · Ayna ve diferansiyel çift", "4 · Mirror and diff pair")}</a><a href="#frek">{t("5 · Frekans cevabı", "5 · Frequency response")}</a><a href="#gb">{t("6 · Geri besleme", "6 · Feedback")}</a><a href="#kar">{t("7 · Kararlılık", "7 · Stability")}</a><a href="#opuyg">{t("8 · Op-amp uygulamaları", "8 · Op-amp applications")}</a><a href="#opamp">{t("9 · İki katlı op-amp", "9 · Two-stage op-amp")}</a></nav>

<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><marker id="anAh" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10Z" class="ahm"/></marker></defs></svg>
<section class="tool" id="diyot">
<h2>{t("1 · Diyot devreleri", "1 · Diode circuits")}</h2>
<p class="note">{t("Sabit gerilim modeliyle (V<sub>D,on</sub>) doğrultucu ve sınırlayıcı. Dalga biçimi zaman adımlı benzetimle çizilir; dalgalanma, tepe ters gerilim ve iletim süresi derslerdeki yaklaşık formüllerle yan yana verilir.",
"Rectifier and limiter with the constant-voltage model (V<sub>D,on</sub>). The waveform comes from a time-stepped simulation; ripple, peak inverse voltage and conduction time are shown next to the lecture's approximate formulas.")}</p>
<div class="row"><div class="seg" id="yTyp"><button data-v="h" aria-pressed="true">{t("Yarım dalga", "Half-wave")}</button><button data-v="f" aria-pressed="false">{t("Tam dalga (köprü)", "Full-wave (bridge)")}</button><button data-v="l" aria-pressed="false">{t("Sınırlayıcı", "Limiter")}</button></div></div>
<div class="an-grid"><figure class="an-sch"><svg id="ySch" viewBox="0 0 300 230" role="img" aria-label="Şema / Schematic"></svg></figure>
<div><div class="fields">
<label><span>V<sub>p</sub> (V)</span><input id="yVp" value="5" inputmode="decimal"></label>
<label><span>f (Hz)</span><input id="yF" value="60" inputmode="decimal"></label>
<label><span>V<sub>D,on</sub> (V)</span><input id="yVd" value="0.8" inputmode="decimal"></label>
<label class="ry"><span>R<sub>L</sub> (Ω)</span><input id="yRL" value="100" inputmode="decimal"></label>
<label class="ry"><span>C<sub>1</sub> (µF)</span><input id="yC" value="1000" inputmode="decimal"></label>
<label class="ly"><span>V<sub>B</sub> (V)</span><input id="yVB" value="2" inputmode="decimal"></label>
</div></div></div>
<figure class="an-fig"><svg id="yPlot" viewBox="0 0 720 300" role="img" aria-label="v(t)"></svg></figure>
<div class="out" id="yOut"></div>
<p class="note">{t("Ders notları", "Lecture notes")}: {t("yarı iletken ve pn eklemi", "semiconductors and pn junction")} {L(["E1-01", "E1-02", "E1-03", "E1-04", "E1-05"])}; {t("diyot modelleri ve devreleri", "diode models and circuits")} {L(["E1-06", "E1-07", "E1-08", "E1-09"])}; {t("doğrultucu", "rectifier")} {L(["E1-10", "E1-11"])}; {t("sınırlayıcı, katlayıcı, seviye kaydırıcı", "limiter, doubler, level shifter")} {L(["E1-12"])}. {t("Köprüde iletim yolunda iki diyot vardır (2V<sub>D,on</sub>).", "The bridge has two diodes in the conduction path (2V<sub>D,on</sub>).")}</p>
</section>

<section class="tool" id="tek">
<h2>{t("2 · Tek transistörlü katlar", "2 · Single-transistor stages")}</h2>
<p class="note">{t("Üç temel kat, MOS ya da bipolar. Kutuplama akımını ve dirençleri değiştir; küçük sinyal kazancı, giriş ve çıkış direnci hem el formülüyle hem tam küçük sinyal modelinin çözümüyle hesaplanır.",
"The three basic stages, MOS or bipolar. Change the bias current and resistors; small-signal gain, input and output resistance are computed both with the hand formula and by solving the full small-signal model.")}</p>
<div class="row"><div class="seg" id="tDev"><button data-v="mos" aria-pressed="true">MOS</button><button data-v="bjt" aria-pressed="false">{t("Bipolar", "Bipolar")}</button></div>
<div class="seg" id="tTop"><button data-v="cs" aria-pressed="true"><span class="mo">CS</span><span class="bj">CE</span></button><button data-v="cg" aria-pressed="false"><span class="mo">CG</span><span class="bj">CB</span></button><button data-v="sf" aria-pressed="false"><span class="mo">SF</span><span class="bj">EF</span></button></div></div>
<div class="an-grid"><figure class="an-sch"><svg id="tSch" viewBox="0 0 260 230" role="img" aria-label="Şema / Schematic"></svg></figure>
<div><div class="fields">
<label><span>I<sub>D</sub>, I<sub>C</sub> (mA)</span><input id="tI" value="0.5" inputmode="decimal"></label>
<label class="mo"><span>W/L</span><input id="tWL" value="50" inputmode="decimal"></label>
<label class="mo"><span>λ (V<sup>−1</sup>)</span><input id="tLam" value="0.1" inputmode="decimal"></label>
<label class="bj"><span>β</span><input id="tB" value="100" inputmode="decimal"></label>
<label class="bj"><span>V<sub>A</sub> (V)</span><input id="tVA" value="10" inputmode="decimal"></label>
<label><span>R<sub>sig</sub> (Ω)</span><input id="tRs" value="50" inputmode="decimal"></label>
<label class="nsf"><span>R<sub>D</sub>, R<sub>C</sub> (Ω)</span><input id="tRD" value="2000" inputmode="decimal"></label>
<label><span id="tReL">R<sub>S</sub>, R<sub>E</sub> (Ω)</span><input id="tRE" value="0" inputmode="decimal"></label>
<label><span>R<sub>L</sub> (Ω)</span><input id="tRL" value="1e9" inputmode="decimal"></label>
<label><span>V<sub>DD</sub> (V)</span><input id="tVDD" value="1.8" inputmode="decimal"></label>
</div></div></div>
<div class="out" id="tOut"></div>
<p class="note">{t("Ders notları", "Lecture notes")}: CE {L(["E1-19", "E1-21", "E1-23"])}; CB {L(["E1-26"])}; EF {L(["E1-27"])}; CS {L(["E1-36", "E1-38"])}; CG {L(["E1-40"])}; SF {L(["E1-41"])}.<br>
{t("Model: μ<sub>n</sub>C<sub>ox</sub> = 200 µA/V², kare yasası, gövde etkisi yok; V<sub>T</sub> = 25.85 mV. R<sub>L</sub> = 1e9 Ω yüksüz demektir. Kaynak izleyicide R<sub>S</sub> kutuplama direnci ya da akım kaynağının eşdeğer direncidir.",
"Model: μ<sub>n</sub>C<sub>ox</sub> = 200 µA/V², square law, no body effect; V<sub>T</sub> = 25.85 mV. R<sub>L</sub> = 1e9 Ω means unloaded. In the follower R<sub>S</sub> is the bias resistor or the current source's equivalent resistance.")}</p>
</section>

<section class="tool" id="kaskod">
<h2>{t("3 · Kaskod kuvvetlendirici", "3 · Cascode amplifier")}</h2>
<p class="note">{t("Giriş transistörünün üstüne ikinci bir transistör koymak çıkış direncini yaklaşık g<sub>m</sub>r<sub>o</sub> kat büyütür; kazanç, yükün de yüksek dirençli olması şartıyla aynı oranda artar. Ortak kaynaklı katla aynı akımda karşılaştırılır.",
"Stacking a second transistor on the input device raises the output resistance by about g<sub>m</sub>r<sub>o</sub>; the gain rises by the same factor, provided the load is also high-resistance. Compared with a common-source stage at the same current.")}</p>
<div class="row"><div class="seg" id="kDev"><button data-v="mos" aria-pressed="true">MOS</button><button data-v="bjt" aria-pressed="false">{t("Bipolar", "Bipolar")}</button></div>
<div class="seg" id="kLd"><button data-v="i" aria-pressed="true">{t("İdeal akım kaynağı", "Ideal current source")}</button><button data-v="c" aria-pressed="false">{t("Kaskod PMOS/pnp yük", "Cascode PMOS/pnp load")}</button><button data-v="s" aria-pressed="false">{t("Basit PMOS/pnp yük", "Simple PMOS/pnp load")}</button></div></div>
<div class="an-grid"><figure class="an-sch"><svg id="kSch" viewBox="0 0 300 230" role="img" aria-label="Şema / Schematic"></svg></figure>
<div><div class="fields">
<label><span>I<sub>D</sub>, I<sub>C</sub> (mA)</span><input id="kI" value="0.2" inputmode="decimal"></label>
<label class="mo"><span>W/L</span><input id="kWL" value="40" inputmode="decimal"></label>
<label class="mo"><span>λ (V<sup>−1</sup>)</span><input id="kLam" value="0.1" inputmode="decimal"></label>
<label class="bj"><span>β</span><input id="kB" value="100" inputmode="decimal"></label>
<label class="bj"><span>V<sub>A</sub> (V)</span><input id="kVA" value="10" inputmode="decimal"></label>
<label><span>V<sub>DD</sub> (V)</span><input id="kVDD" value="1.8" inputmode="decimal"></label>
</div></div></div>
<div class="out" id="kOut"></div>
<p class="note">{t("Ders notları", "Lecture notes")}: {L(["E2-01", "E2-02", "E2-03", "E2-04"])}. {t("Tam çözüm gövde etkisini ihmal eder; yük transistörleri giriş tarafıyla aynı g<sub>m</sub> ve r<sub>o</sub> değerinde alınır. Bipolar kaskodun çıkış direnci r<sub>π</sub> yüzünden yaklaşık βr<sub>o</sub>'da doyar.",
"The exact solution neglects body effect; load devices take the same g<sub>m</sub> and r<sub>o</sub> as the input side. A bipolar cascode's output resistance saturates near βr<sub>o</sub> because of r<sub>π</sub>.")}</p>
</section>

<section class="tool" id="ayna">
<h2>{t("4 · Akım aynası ve diferansiyel çift", "4 · Current mirror and differential pair")}</h2>
<h3>{t("Akım aynası", "Current mirror")}</h3>
<div class="row"><div class="seg" id="mTyp"><button data-v="s" aria-pressed="true">{t("Basit", "Simple")}</button><button data-v="c" aria-pressed="false">{t("Kaskod", "Cascode")}</button></div></div>
<div class="an-grid"><figure class="an-sch"><svg id="mSch" viewBox="0 0 300 230" role="img" aria-label="Şema / Schematic"></svg></figure>
<div><div class="fields">
<label><span>I<sub>REF</sub> (µA)</span><input id="mI" value="100" inputmode="decimal"></label>
<label><span>(W/L)<sub>1</sub></span><input id="mW1" value="20" inputmode="decimal"></label>
<label><span>{t("Oran", "Ratio")} (W/L)<sub>2</sub>/(W/L)<sub>1</sub></span><input id="mK" value="2" inputmode="decimal"></label>
<label><span>λ (V<sup>−1</sup>)</span><input id="mLam" value="0.1" inputmode="decimal"></label>
<label><span>V<sub>TH</sub> (V)</span><input id="mVth" value="0.4" inputmode="decimal"></label>
</div></div></div>
<figure class="an-fig"><svg id="mPlot" viewBox="0 0 720 300" role="img" aria-label="I-V"></svg></figure>
<div class="out" id="mOut"></div>
<h3>{t("Aktif yüklü MOS diferansiyel çift", "Actively loaded MOS differential pair")}</h3>
<div class="an-grid"><figure class="an-sch"><svg id="dSch" viewBox="0 0 300 230" role="img" aria-label="Şema / Schematic"></svg></figure>
<div><div class="fields">
<label><span>I<sub>SS</sub> (µA)</span><input id="dI" value="200" inputmode="decimal"></label>
<label><span>(W/L)<sub>1,2</sub></span><input id="dW" value="40" inputmode="decimal"></label>
<label><span>(W/L)<sub>3,4</sub> (PMOS)</span><input id="dWp" value="40" inputmode="decimal"></label>
<label><span>λ<sub>n</sub> = λ<sub>p</sub></span><input id="dLam" value="0.1" inputmode="decimal"></label>
</div></div></div>
<figure class="an-fig"><svg id="dPlot" viewBox="0 0 720 300" role="img" aria-label="ΔI"></svg></figure>
<div class="out" id="dOut"></div>
<p class="note">{t("Ders notları", "Lecture notes")}: {t("kaskod ve ayna", "cascode and mirror")} {L(["E2-01", "E2-05", "E2-06"])}; {t("diferansiyel çift", "differential pair")} {L(["E2-09", "E2-12", "E2-14", "E2-16"])}.<br>
{t("Kaskod eğrisi yaklaşıktır: doyma bölgesinde çıkış direnci g<sub>m</sub>r<sub>o</sub><sup>2</sup>, altında triyot biçimli düşüş. μ<sub>p</sub>C<sub>ox</sub> = 80 µA/V². CMRR, kuyruk akım kaynağının r<sub>o</sub>'su ve eşleşmiş transistörlerle; uyumsuzluk eklenirse düşer.",
"The cascode curve is approximate: output resistance g<sub>m</sub>r<sub>o</sub><sup>2</sup> in saturation, a triode-shaped drop below. μ<sub>p</sub>C<sub>ox</sub> = 80 µA/V². CMRR uses the tail source's r<sub>o</sub> and perfectly matched devices; mismatch lowers it.")}</p>
</section>

<section class="tool" id="frek">
<h2>{t("5 · Frekans cevabı", "5 · Frequency response")}</h2>
<p class="note">{t("Miller yaklaşımı, baskın kutup yaklaşımı ve tam çözüm aynı grafikte. Varsayılan değerler derslerdeki örnek: R<sub>sig</sub> = 1 kΩ, g<sub>m</sub> = 5 mS, R<sub>D</sub> = 2 kΩ, 20 / 5 / 10 fF.",
"Miller approximation, dominant-pole approximation and the exact solution on one chart. Defaults are the lecture example: R<sub>sig</sub> = 1 kΩ, g<sub>m</sub> = 5 mS, R<sub>D</sub> = 2 kΩ, 20 / 5 / 10 fF.")}</p>
<div class="row"><div class="seg" id="fTop"><button data-v="cs" aria-pressed="true">CS</button><button data-v="cg" aria-pressed="false">CG</button><button data-v="sf" aria-pressed="false">{t("SF (izleyici)", "SF (follower)")}</button><button data-v="cas" aria-pressed="false">{t("Kaskod", "Cascode")}</button></div></div>
<div class="an-grid"><figure class="an-sch"><svg id="fSch" viewBox="0 0 300 230" role="img" aria-label="Şema / Schematic"></svg></figure>
<div><div class="fields">
<label><span>R<sub>sig</sub> (Ω)</span><input id="fRs" value="1000" inputmode="decimal"></label>
<label><span>g<sub>m</sub> (mS)</span><input id="fGm" value="5" inputmode="decimal"></label>
<label><span id="fRDl">R<sub>D</sub> ∥ r<sub>o</sub> (Ω)</span><input id="fRD" value="2000" inputmode="decimal"></label>
<label><span>C<sub>GS</sub> (fF)</span><input id="fCgs" value="20" inputmode="decimal"></label>
<label><span>C<sub>GD</sub> (fF)</span><input id="fCgd" value="5" inputmode="decimal"></label>
<label><span>C<sub>DB</sub> + C<sub>L</sub> (fF)</span><input id="fCdb" value="10" inputmode="decimal"></label>
</div></div></div>
<figure class="an-fig"><svg id="fPlot" viewBox="0 0 720 340" role="img" aria-label="Bode"></svg></figure>
<div class="out" id="fOut"></div>
<p class="note">{t("Ders notları", "Lecture notes")}: CS {L(["E2-19", "E2-21", "E2-22"])}; CG {L(["E2-23"])}; SF {L(["E2-24", "E2-25"])}; {t("kaskod ve diferansiyel çift", "cascode and differential pair")} {L(["E2-25", "E2-26"])}. {t("CG, SF ve kaskodda r<sub>o</sub> ihmal edilir; kaskodda iki transistör aynı g<sub>m</sub> ve kapasitanslarla alınır, X düğümünde C<sub>DB1</sub> + C<sub>GS2</sub> vardır. Kesik çizgi aynı değerlerle CS katıdır.", "In CG, SF and cascode r<sub>o</sub> is neglected; in the cascode both devices share g<sub>m</sub> and capacitances, node X carries C<sub>DB1</sub> + C<sub>GS2</sub>. The dashed line is a CS stage with the same values.")} {t("Tam çözüm: iki düğümlü karmaşık düğüm analizi (sağ yarı düzlem sıfırı dahil). Kesik çizgi: Miller giriş ve çıkış kutuplarının çarpımı.",
"Exact solution: two-node complex nodal analysis (including the right-half-plane zero). Dashed line: product of the Miller input and output poles.")}</p>
</section>

<section class="tool" id="gb">
<h2>{t("6 · Negatif geri besleme", "6 · Negative feedback")}</h2>
<p class="note">{t("Açık çevrim kuvvetlendiriciyi ve geri besleme katsayısını seç. Döngü kazancı 1 + A<sub>0</sub>β kadar kazancı düşürür, bant genişliğini artırır ve topolojiye göre giriş ve çıkış direncini büyütür ya da küçültür.",
"Choose the open-loop amplifier and the feedback factor. The loop gain 1 + A<sub>0</sub>β lowers the gain, widens the bandwidth and, depending on the topology, raises or lowers the input and output resistance.")}</p>
<div class="an-grid"><figure class="an-sch"><svg id="gSch" viewBox="0 0 300 230" role="img" aria-label="Şema / Schematic"></svg></figure>
<div><div class="fields">
<label class="wide2"><span>{t("Topoloji (algılama–geri dönüş)", "Topology (sense–return)")}</span><select id="gTop">
<option value="vv" data-tr="Gerilim–gerilim (seri–paralel): gerilim kuvvetlendirici" data-en="Voltage–voltage (series–shunt): voltage amplifier">Gerilim–gerilim (seri–paralel): gerilim kuvvetlendirici</option>
<option value="vi" data-tr="Gerilim–akım (paralel–paralel): geçiş empedansı" data-en="Voltage–current (shunt–shunt): transimpedance">Gerilim–akım (paralel–paralel): geçiş empedansı</option>
<option value="iv" data-tr="Akım–gerilim (seri–seri): geçiş iletkenliği" data-en="Current–voltage (series–series): transconductance">Akım–gerilim (seri–seri): geçiş iletkenliği</option>
<option value="ii" data-tr="Akım–akım (paralel–seri): akım kuvvetlendirici" data-en="Current–current (shunt–series): current amplifier">Akım–akım (paralel–seri): akım kuvvetlendirici</option></select></label>
<label><span>A<sub>0</sub> <output id="gAu"></output></span><input id="gA" value="1000" inputmode="decimal"></label>
<label><span>f<sub>A</sub> (kHz)</span><input id="gF" value="100" inputmode="decimal"></label>
<label><span>β <output id="gBu"></output></span><input id="gB" value="0.1" inputmode="decimal"></label>
<label><span>R<sub>in</sub> {t("açık çevrim", "open loop")} (Ω)</span><input id="gRi" value="10000" inputmode="decimal"></label>
<label><span>R<sub>out</sub> {t("açık çevrim", "open loop")} (Ω)</span><input id="gRo" value="1000" inputmode="decimal"></label>
<label><span>{t("A değişimi", "Change in A")} (%)</span><input id="gD" value="20" inputmode="decimal"></label>
</div></div></div>
<figure class="an-fig"><svg id="gPlot" viewBox="0 0 720 300" role="img" aria-label="Bode"></svg></figure>
<div class="out" id="gOut"></div>
<p class="note">{t("Ders notları", "Lecture notes")}: {L(["E2-27", "E2-30", "E2-34", "E2-37", "E2-38", "E2-40"])}. {t("Tek kutuplu açık çevrim ve ideal (yüklemesiz) geri besleme ağı varsayılır; yükleme etkileri", "Single-pole open loop and an ideal (non-loading) feedback network are assumed; loading effects are in")} {L(["E2-41", "E2-42"])}.</p>
</section>

<section class="tool" id="kar">
<h2>{t("7 · Kararlılık ve faz payı", "7 · Stability and phase margin")}</h2>
<p class="note">{t("Üç kutuplu bir kuvvetlendiriciyi β ile geri beslemeye sok. Döngü kazancının Bode çizimi, faz ve kazanç payı ile kapalı çevrimin basamak cevabı birlikte değişir. Baskın kutbu aşağı çekmek (kompanzasyon) faz payını artırır.",
"Put a three-pole amplifier in feedback with β. The loop-gain Bode plot, the phase and gain margins and the closed-loop step response change together. Pushing the dominant pole down (compensation) increases phase margin.")}</p>
<div class="an-grid"><figure class="an-sch"><svg id="sSch" viewBox="0 0 300 230" role="img" aria-label="Şema / Schematic"></svg></figure>
<div><div class="fields">
<label><span>A<sub>0</sub> (dB)</span><input id="sA" value="60" inputmode="decimal"></label>
<label><span>β</span><input id="sB" value="1" inputmode="decimal"></label>
<label><span>f<sub>p1</sub> (MHz)</span><input id="s1" value="1" inputmode="decimal"></label>
<label><span>f<sub>p2</sub> (MHz)</span><input id="s2" value="500" inputmode="decimal"></label>
<label><span>f<sub>p3</sub> (MHz)</span><input id="s3" value="3000" inputmode="decimal"></label>
<label class="chk"><input id="s3on" type="checkbox" checked> {t("3. kutup", "3rd pole")}</label>
</div></div></div>
<div class="row"><button class="btn sm ghost" id="sComp" type="button">{t("PM = 60° için f<sub>p1</sub>'i ayarla", "Set f<sub>p1</sub> for PM = 60°")}</button></div>
<div class="an-two"><figure class="an-fig"><svg id="sBode" viewBox="0 0 720 340" role="img" aria-label="Bode"></svg></figure>
<figure class="an-fig"><svg id="sStep" viewBox="0 0 720 340" role="img" aria-label="Step"></svg></figure></div>
<div class="out" id="sOut"></div>
<p class="note">{t("Ders notları", "Lecture notes")}: {L(["E2-43", "E2-44", "E2-45"])}. {t("Basamak cevabı kapalı çevrim transfer fonksiyonunun kutuplarından (kalıntı yöntemiyle) kesin olarak hesaplanır; y(∞) = A<sub>0</sub>/(1 + A<sub>0</sub>β).",
"The step response is computed exactly from the closed-loop poles (residue method); y(∞) = A<sub>0</sub>/(1 + A<sub>0</sub>β).")}</p>
</section>

<section class="tool" id="opuyg">
<h2>{t("8 · Op-amp uygulamaları ve kusurları", "8 · Op-amp applications and non-idealities")}</h2>
<p class="note">{t("İdeal op-amp ile gerçek op-amp aynı devrede: sonlu kazanç, kazanç-bant genişliği çarpımı, slew rate, ofset gerilimi ve öngerilim akımı. Kesik çizgi ideal çıkış, düz çizgi gerçek çıkış.",
"An ideal and a real op-amp in the same circuit: finite gain, gain-bandwidth product, slew rate, offset voltage and bias current. Dashed is the ideal output, solid the real one.")}</p>
<div class="row"><div class="seg" id="uTyp"><button data-v="n" aria-pressed="true">{t("Evirmeyen", "Non-inverting")}</button><button data-v="i" aria-pressed="false">{t("Eviren", "Inverting")}</button><button data-v="g" aria-pressed="false">{t("İntegral alıcı", "Integrator")}</button></div></div>
<div class="an-grid"><figure class="an-sch"><svg id="uSch" viewBox="0 0 300 230" role="img" aria-label="Şema / Schematic"></svg></figure>
<div><div class="fields">
<label><span>R<sub>1</sub> (kΩ)</span><input id="uR1" value="1" inputmode="decimal"></label>
<label><span id="uR2l">R<sub>2</sub> (kΩ)</span><input id="uR2" value="9" inputmode="decimal"></label>
<label class="gy"><span>C (nF)</span><input id="uC" value="10" inputmode="decimal"></label>
<label><span>V<sub>in,p</sub> (V)</span><input id="uVi" value="0.5" inputmode="decimal"></label>
<label><span>f (kHz)</span><input id="uF" value="100" inputmode="decimal"></label>
<label><span>A<sub>0</sub> (dB)</span><input id="uA" value="100" inputmode="decimal"></label>
<label><span>GBW (MHz)</span><input id="uG" value="10" inputmode="decimal"></label>
<label><span>SR (V/µs)</span><input id="uSR" value="2" inputmode="decimal"></label>
<label><span>V<sub>os</sub> (mV)</span><input id="uOs" value="2" inputmode="decimal"></label>
<label><span>I<sub>B</sub> (nA)</span><input id="uIB" value="50" inputmode="decimal"></label>
<label><span>± V<sub>sat</sub> (V)</span><input id="uVs" value="12" inputmode="decimal"></label>
</div></div></div>
<figure class="an-fig"><svg id="uPlot" viewBox="0 0 720 300" role="img" aria-label="v(t)"></svg></figure>
<div class="out" id="uOut"></div>
<p class="note">{t("Ders notları", "Lecture notes")}: {L(["E1-42", "E1-43", "E1-44", "E1-45"])}. {t("Gerçek op-amp: tek kutuplu açık çevrim (A<sub>0</sub>, GBW), çıkışta slew sınırı ve doyma. İntegral alıcıda R<sub>2</sub>, kapasitöre paralel direnç R<sub>F</sub>'dir; boş bırakılırsa (0) yoktur ve ofset çıkışı doymaya sürükler.",
"Real op-amp: single-pole open loop (A<sub>0</sub>, GBW), slew limit and saturation at the output. In the integrator R<sub>2</sub> is the resistor R<sub>F</sub> across the capacitor; 0 means none, and the offset drives the output into saturation.")}</p>
</section>

<section class="tool" id="opamp">
<h2>{t("9 · İki katlı op-amp tasarım akışı", "9 · Two-stage op-amp design flow")}</h2>
<p class="note">{t("Derslerin uzantısı: Miller kompanzasyonlu iki katlı CMOS op-amp için şartnameden boyuta adım adım akış. Sonuç, aynı küçük sinyal modelinin düğüm analiziyle yeniden kontrol edilir.",
"An extension of the lectures: a step-by-step flow from spec to sizing for a Miller-compensated two-stage CMOS op-amp. The result is re-checked by nodal analysis of the same small-signal model.")}</p>
<div class="an-grid"><figure class="an-sch"><svg id="oSch" viewBox="0 0 300 230" role="img" aria-label="Şema / Schematic"></svg></figure>
<div><div class="fields">
<label><span>GBW (MHz)</span><input id="oG" value="50" inputmode="decimal"></label>
<label><span>C<sub>L</sub> (pF)</span><input id="oCL" value="2" inputmode="decimal"></label>
<label><span>SR (V/µs)</span><input id="oSR" value="50" inputmode="decimal"></label>
<label><span>V<sub>DD</sub> (V)</span><input id="oV" value="1.8" inputmode="decimal"></label>
<label><span>V<sub>ov6</sub> (V)</span><input id="oOv" value="0.2" inputmode="decimal"></label>
<label><span>λ<sub>n</sub> = λ<sub>p</sub></span><input id="oLam" value="0.1" inputmode="decimal"></label>
<label><span>C<sub>1</sub> (fF)</span><input id="oC1" value="100" inputmode="decimal"></label>
<label><span>R<sub>z</sub></span><select id="oRz"><option value="0" data-tr="Yok" data-en="None">Yok</option><option value="1">1/g<sub>m6</sub></option><option value="2" selected data-tr="p₂'yi sıfırla iptal" data-en="Cancel p₂ with zero">p₂'yi sıfırla iptal</option></select></label>
</div></div></div>
<ol class="steps" id="oSteps"></ol>
<figure class="an-fig"><svg id="oPlot" viewBox="0 0 720 340" role="img" aria-label="Bode"></svg></figure>
<div class="out" id="oOut"></div>
<p class="note">{t("Kurallar: C<sub>c</sub> ≥ 0.22 C<sub>L</sub> (yaklaşık 60° faz payı için p<sub>2</sub> ≥ 2.2·GBW ve sıfır ≥ 10·GBW), I<sub>5</sub> = SR·C<sub>c</sub>, g<sub>m1</sub> = 2π·GBW·C<sub>c</sub>. C<sub>1</sub>, birinci katın çıkış düğümünün parazitik kapasitansıdır (VARSAYIM: 100 fF). Ön boyutlandırmadır; son tasarım PDK modelleriyle benzetimde yapılır. Ayna ve diferansiyel çift için",
"Rules: C<sub>c</sub> ≥ 0.22 C<sub>L</sub> (p<sub>2</sub> ≥ 2.2·GBW and zero ≥ 10·GBW for about 60° phase margin), I<sub>5</sub> = SR·C<sub>c</sub>, g<sub>m1</sub> = 2π·GBW·C<sub>c</sub>. C<sub>1</sub> is the parasitic capacitance of the first-stage output node (ASSUMPTION: 100 fF). This is pre-sizing; the final design is done in simulation with PDK models. For the mirror and differential pair see")} {L(["E2-16", "E2-45"])}.</p>
</section>
"""
    return body + "<script>{" + COMMON_JS + JS + "}</script>"


JS = r"""
const VT=0.02585,UN=200e-6,UP=80e-6,NS='http://www.w3.org/2000/svg';
const P=(id,def)=>{const v=num(id);return isFinite(v)?v:def};
const eng=(v,u,d=3)=>{if(!isFinite(v))return v>0?'∞':'—';if(v===0)return '0 '+u;const a=Math.abs(v);const s=[[1e12,'T'],[1e9,'G'],[1e6,'M'],[1e3,'k'],[1,''],[1e-3,'m'],[1e-6,'µ'],[1e-9,'n'],[1e-12,'p'],[1e-15,'f']];
 for(const [k,p] of s){if(a>=k*0.9995||k===1e-15)return (d<3?+(v/k).toPrecision(3):(v/k).toPrecision(d))+' '+p+u}return v.toPrecision(d)+' '+u};
const kv=(l,v,c='')=>`<div class="kv"><span>${l}</span><b class="${c}">${v}</b></div>`;
const kv2=(l,h,e)=>`<div class="kv"><span>${l}</span><b>${e}</b><i>${T('el hesabı','hand')}: ${h}</i></div>`;
const seg=(id,cb)=>{$$(id+' button').forEach(bt=>bt.addEventListener('click',()=>{$$(id+' button').forEach(x=>x.setAttribute('aria-pressed',x===bt));cb()}))};
const segv=id=>$(id+' button[aria-pressed=true]').dataset.v;
const par=(...r)=>1/r.reduce((s,x)=>s+(x>0&&isFinite(x)?1/x:0),0);

// ---------- karmaşık düğüm analizi (MNA): düğüm 0 toprak
const cadd=(a,b)=>[a[0]+b[0],a[1]+b[1]],csub=(a,b)=>[a[0]-b[0],a[1]-b[1]],cmul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],
 cdiv=(a,b)=>{const d=b[0]*b[0]+b[1]*b[1];return[(a[0]*b[0]+a[1]*b[1])/d,(a[1]*b[0]-a[0]*b[1])/d]},cabs=a=>Math.hypot(a[0],a[1]),carg=a=>Math.atan2(a[1],a[0]);
function mna(n,els,inj,w){const Y=[...Array(n)].map(()=>[...Array(n)].map(()=>[0,0])),I=[...Array(n)].map(()=>[0,0]);
 const st=(i,j,y)=>{if(i>0&&j>0)Y[i-1][j-1]=cadd(Y[i-1][j-1],y)};
 for(const e of els){let y;if(e.t==='R')y=[1/e.v,0];else if(e.t==='C')y=[0,w*e.v];
  if(e.t==='G'){/* akım g·(Vc−Vd), a'dan çıkar b'ye girer */st(e.a,e.c,[e.v,0]);st(e.a,e.d,[-e.v,0]);st(e.b,e.c,[-e.v,0]);st(e.b,e.d,[e.v,0]);continue}
  st(e.a,e.a,y);st(e.b,e.b,y);st(e.a,e.b,[-y[0],-y[1]]);st(e.b,e.a,[-y[0],-y[1]])}
 for(const [k,v] of inj)if(k>0)I[k-1]=cadd(I[k-1],v);
 for(let c=0;c<n;c++){let p=c;for(let r=c+1;r<n;r++)if(cabs(Y[r][c])>cabs(Y[p][c]))p=r;[Y[c],Y[p]]=[Y[p],Y[c]];[I[c],I[p]]=[I[p],I[c]];
  if(cabs(Y[c][c])<1e-30)return null;
  for(let r=c+1;r<n;r++){const f=cdiv(Y[r][c],Y[c][c]);for(let k=c;k<n;k++)Y[r][k]=csub(Y[r][k],cmul(f,Y[c][k]));I[r]=csub(I[r],cmul(f,I[c]))}}
 const V=Array(n);for(let r=n-1;r>=0;r--){let s=I[r];for(let k=r+1;k<n;k++)s=csub(s,cmul(Y[r][k],V[k]));V[r]=cdiv(s,Y[r][r])}
 return [[0,0],...V]}

// ---------- grafik
function plot(svg,o){const W=+svg.viewBox.baseVal.width,H=+svg.viewBox.baseVal.height,L=62,R=W-(o.y2?58:16),TP=14,B=H-40;
 const lx=o.xlog,X=v=>L+(R-L)*((lx?Math.log10(v):v)-(lx?Math.log10(o.x0):o.x0))/((lx?Math.log10(o.x1):o.x1)-(lx?Math.log10(o.x0):o.x0));
 const Y=(v,a=o)=>B-(B-TP)*(v-a.y0)/(a.y1-a.y0);let s='';
 const xt=lx?(()=>{const r=[];for(let e=Math.ceil(Math.log10(o.x0)-1e-9);e<=Math.log10(o.x1)+1e-9;e++)r.push(10**e);return r})():ticks(o.x0,o.x1,7);
 for(const v of xt){const x=X(v);s+=`<line class="gl" x1="${x}" x2="${x}" y1="${TP}" y2="${B}"/><text x="${x}" y="${B+16}" text-anchor="middle">${o.xf?o.xf(v):lx?eng(v,'',2).replace(' ',''):+v.toFixed(3)}</text>`}
 for(const v of ticks(o.y0,o.y1,6)){const y=Y(v);s+=`<line class="gl" x1="${L}" x2="${R}" y1="${y}" y2="${y}"/><text x="${L-6}" y="${y+4}" text-anchor="end">${+v.toFixed(3)}</text>`}
 if(o.y2)for(const v of ticks(o.y2.y0,o.y2.y1,6)){const y=Y(v,o.y2);s+=`<text class="t2" x="${R+6}" y="${y+4}">${+v.toFixed(1)}</text>`}
 s+=`<text x="${(L+R)/2}" y="${H-4}" text-anchor="middle">${o.xl||''}</text><text x="14" y="${TP+(B-TP)/2}" transform="rotate(-90 14 ${TP+(B-TP)/2})" text-anchor="middle">${o.yl||''}</text>`;
 if(o.y2)s+=`<text class="t2" x="${W-14}" y="${TP+(B-TP)/2}" transform="rotate(90 ${W-14} ${TP+(B-TP)/2})" text-anchor="middle">${o.y2.l}</text>`;
 for(const h of o.h||[]){const y=Y(h.v,h.ax==2?o.y2:o);if(y>=TP&&y<=B)s+=`<line class="${h.c}" x1="${L}" x2="${R}" y1="${y}" y2="${y}"/>`}
 for(const v of o.v||[]){if(v.v>o.x0&&v.v<o.x1){const x=X(v.v);s+=`<line class="${v.c}" x1="${x}" x2="${x}" y1="${TP}" y2="${B}"/>`+(v.l?`<text class="vl" x="${x+4}" y="${TP+12}">${v.l}</text>`:'')}}
 for(const sr of o.s){const ax=sr.ax==2?o.y2:o;let d='',up=false;sr.x.forEach((xv,i)=>{const yv=sr.y[i];if(!isFinite(yv)){up=false;return}
   const yy=Math.max(TP-2,Math.min(B+2,Y(yv,ax)));d+=(up?'L':'M')+X(xv).toFixed(1)+' '+yy.toFixed(1);up=true});s+=`<path class="${sr.c}" d="${d}"/>`}
 let lg='';const lx0=o.lgl?L+12:R-170;(o.s.filter(x=>x.l)).forEach((sr,i)=>{lg+=`<line class="${sr.c}" x1="${lx0}" x2="${lx0+24}" y1="${TP+14+i*17}" y2="${TP+14+i*17}"/><text x="${lx0+30}" y="${TP+18+i*17}">${sr.l}</text>`});
 if(lg)lg=`<rect class="lgb" x="${lx0-6}" y="${TP+4}" width="164" height="${o.s.filter(x=>x.l).length*17+8}" rx="6"/>`+lg;
 svg.innerHTML=`<rect class="bgp" x="${L}" y="${TP}" width="${R-L}" height="${B-TP}"/>`+s+lg}
function ticks(a,b,n){const st=Math.pow(10,Math.floor(Math.log10((b-a)/n))),m=[1,2,2.5,5,10].map(k=>k*st).find(k=>(b-a)/k<=n)||st*10;const r=[];for(let v=Math.ceil(a/m)*m;v<=b+1e-9*m;v+=m)r.push(Math.abs(v)<1e-12*m?0:v);return r}
const logsp=(a,b,n)=>[...Array(n)].map((_,i)=>a*Math.pow(b/a,i/(n-1)));
const unwrap=ph=>{const r=[ph[0]];for(let i=1;i<ph.length;i++){let d=ph[i]-ph[i-1];while(d>Math.PI)d-=2*Math.PI;while(d<-Math.PI)d+=2*Math.PI;r.push(r[i-1]+d)}return r};
const deg=r=>r*180/Math.PI;

// ================================================================ 1. tek transistör
function schem(dev,top){const m=dev==='mos',n={cs:m?'CS':'CE',cg:m?'CG':'CB',sf:m?'SF':'EF'}[top];
 const tr=(x,y)=>m?`<line x1="${x}" y1="${y-22}" x2="${x}" y2="${y+22}"/><line x1="${x-7}" y1="${y-18}" x2="${x-7}" y2="${y+18}"/><line x1="${x}" y1="${y-14}" x2="${x+20}" y2="${y-14}"/><line x1="${x}" y1="${y+14}" x2="${x+20}" y2="${y+14}"/>`
  :`<circle cx="${x+8}" cy="${y}" r="20" class="ring"/><line x1="${x}" y1="${y-12}" x2="${x}" y2="${y+12}"/><line x1="${x}" y1="${y-5}" x2="${x+20}" y2="${y-16}"/><line x1="${x}" y1="${y+5}" x2="${x+20}" y2="${y+16}"/>`;
 const res=(x,y1,y2,l)=>`<path d="M${x} ${y1}v6l6 3-12 6 12 6-12 6 12 6-6 3V${y2}"/><text x="${x+10}" y="${(y1+y2)/2+4}">${l}</text>`;
 const gnd=(x,y)=>`<path d="M${x-10} ${y}h20M${x-6} ${y+5}h12M${x-2} ${y+10}h4"/>`;
 const D=m?'D':'C',S=m?'S':'E';let s=`<text class="ttl" x="8" y="18">${n}</text><text x="232" y="18">V<tspan dy="3" font-size="9">DD</tspan></text><path d="M150 14h100"/>`;
 if(top==='cs')s+=res(170,14,62,'R'+D)+`<path d="M170 62v12"/>`+tr(150,96)+`<path d="M170 82V74M170 110v8"/>`+res(170,118,166,'R'+S)+gnd(170,166)+`<path d="M143 96H60"/><circle cx="52" cy="96" r="8" class="src"/><text x="20" y="124">v<tspan dy="3" font-size="9">in</tspan></text><path d="M170 74h50"/><circle cx="224" cy="74" r="3" class="dot"/><text x="214" y="64">v<tspan dy="3" font-size="9">out</tspan></text>`;
 if(top==='cg')s+=res(170,14,62,'R'+D)+`<path d="M170 62v20"/>`+tr(150,96)+`<path d="M170 110v30H70"/><circle cx="62" cy="140" r="8" class="src"/><text x="30" y="166">v<tspan dy="3" font-size="9">in</tspan></text><path d="M143 96h-30v12"/>`+gnd(113,108)+`<text x="78" y="90">V<tspan dy="3" font-size="9">b</tspan></text><path d="M170 74h50"/><circle cx="224" cy="74" r="3" class="dot"/><text x="214" y="64">v<tspan dy="3" font-size="9">out</tspan></text>`;
 if(top==='sf')s+=`<path d="M170 14v68"/>`+tr(150,96)+`<path d="M170 110v12"/>`+res(170,122,170,'R'+S)+gnd(170,170)+`<path d="M143 96H60"/><circle cx="52" cy="96" r="8" class="src"/><text x="20" y="124">v<tspan dy="3" font-size="9">in</tspan></text><path d="M170 122h50"/><circle cx="224" cy="122" r="3" class="dot"/><text x="214" y="112">v<tspan dy="3" font-size="9">out</tspan></text>`;
 s+=`<text class="cap" x="8" y="222">${top==='sf'?T('kazanç < 1, düşük R<sub>out</sub>','gain < 1, low R<sub>out</sub>').replace(/<\/?sub>/g,''):top==='cg'?T('düşük R<sub>in</sub>, evirmeyen','low R<sub>in</sub>, non-inverting').replace(/<\/?sub>/g,''):T('eviren, yüksek kazanç','inverting, high gain')}</text>`;
 $('#tSch').innerHTML=s}
function tek(){const dev=segv('#tDev'),top=segv('#tTop'),m=dev==='mos';
 document.querySelector('#tek').dataset.dev=dev;document.querySelector('#tek').dataset.top=top;
 $('#tReL').innerHTML=top==='sf'?(m?'R<sub>S</sub> (Ω)':'R<sub>E</sub> (Ω)'):(m?'R<sub>S</sub> (Ω)':'R<sub>E</sub> (Ω)');schem(dev,top);
 const I=P('#tI',0.5)*1e-3,Rs=Math.max(1,P('#tRs',50)),RD=Math.max(1e-3,P('#tRD',2000)),RE=Math.max(0,P('#tRE',0)),RL=Math.max(1,P('#tRL',1e9)),VDD=P('#tVDD',1.8);
 let gm,ro,rpi=Infinity,vov,beta=Infinity;
 if(m){const WL=P('#tWL',50),lam=P('#tLam',0.1);gm=Math.sqrt(2*UN*WL*I);vov=2*I/gm;ro=lam>0?1/(lam*I):1e15}
 else{beta=P('#tB',100);gm=I/VT;rpi=beta/gm;ro=P('#tVA',10)/I}
 // devre: in düğümü 1 (Norton: 1/Rs akım + Rs), kapı/baz g, kaynak/emetör s, savak/kolektör d
 const build=(withRs,withRL,src)=>{let els=[],g,d,s,out,inN;
  if(top==='cs'){g=1;d=2;s=RE>0?3:0;out=d;inN=g;els.push({t:'R',a:d,b:0,v:RD});if(RE>0)els.push({t:'R',a:s,b:0,v:RE});if(withRL)els.push({t:'R',a:d,b:0,v:RL})}
  if(top==='cg'){g=0;s=1;d=2;out=d;inN=s;els.push({t:'R',a:d,b:0,v:RD});if(withRL)els.push({t:'R',a:d,b:0,v:RL});if(RE>0)els.push({t:'R',a:s,b:0,v:RE})}
  if(top==='sf'){g=1;d=0;s=2;out=s;inN=g;els.push({t:'R',a:s,b:0,v:Math.max(RE,1e-3)});if(withRL)els.push({t:'R',a:s,b:0,v:RL})}
  els.push({t:'R',a:d,b:s,v:ro},{t:'G',a:d,b:s,c:g,d:s,v:gm});if(!m)els.push({t:'R',a:g,b:s,v:rpi});
  if(withRs)els.push({t:'R',a:inN,b:0,v:Rs});else if(m&&top!=='cg')els.push({t:'R',a:inN,b:0,v:1e18});
  return{els,out,inN}};
 const nn=top==='cs'&&RE>0?3:2;let c=build(true,true);let V=mna(nn,c.els,[[c.inN,[1/Rs,0]]],0);const Av=V?V[c.out][0]:NaN;
 c=build(false,true);V=mna(nn,c.els,[[c.inN,[1,0]]],0);const Rin=V?V[c.inN][0]:NaN;
 c=build(true,false);V=mna(nn,c.els,[[c.out,[1,0]]],0);const Rout=V?V[c.out][0]:NaN;
 // el formülleri (derslerdeki biçim)
 const RDL=par(RD,RL);let hA,hRin,hRout;
 if(top==='cs'){const RDo=RE>0?RDL:par(RD,RL,ro);if(m){hA=-RDo/(1/gm+RE);hRin=Infinity;hRout=RE>0?par(RD,ro*(1+gm*RE)+RE):par(RD,ro)}
  else{hRin=rpi+(beta+1)*RE;hA=-RDo/(1/gm+RE)*hRin/(hRin+Rs);hRout=RE>0?par(RD,ro*(1+gm*par(RE,rpi+Rs))+par(RE,rpi+Rs)):par(RD,ro)}}
 if(top==='cg'){const ri=m?1/gm:par(1/gm,rpi);hRin=par(ri,RE||Infinity);hA=gm*RDL*par(Rs,RE||Infinity)/Rs/(1+gm*par(Rs,RE||Infinity));hRout=par(RD,ro*(1+gm*par(Rs,RE||Infinity)))}
 if(top==='sf'){const Rx=par(RE,ro,RL);if(m){hA=gm*Rx/(1+gm*Rx);hRin=Infinity;hRout=par(1/gm,RE,ro)}
  else{hRin=rpi+(beta+1)*Rx;hA=Rx/(Rx+1/gm+Rs/(beta+1));hRout=par(Rs/(beta+1)+1/gm,RE,ro)}}
 // çalışma noktası kontrolü
 let op='';if(top!=='sf'){const vd=VDD-I*RD,vs=top==='cs'?I*RE:0.0;const need=m?vov:0.3;
  op=vd-vs>=need?kv(T('Çalışma noktası','Operating point'),m?T('doymada ✓','in saturation ✓'):T('aktif bölgede ✓','in active region ✓'),'good')
   :kv(T('Çalışma noktası','Operating point'),T('V<sub>D</sub> çok düşük: ','V<sub>D</sub> too low: ')+(vd-vs).toFixed(2)+' V < '+need.toFixed(2)+' V','bad')}
 const dB=x=>(20*Math.log10(Math.abs(x))).toFixed(1)+' dB';
 $('#tOut').innerHTML=kv('g<sub>m</sub>',eng(gm,'S'))+kv('r<sub>o</sub>',eng(ro,'Ω'))+(m?kv('V<sub>ov</sub> = V<sub>GS</sub> − V<sub>TH</sub>',eng(vov,'V')):kv('r<sub>π</sub>',eng(rpi,'Ω')))+kv(T('İçsel kazanç','Intrinsic gain')+' g<sub>m</sub>r<sub>o</sub>',fx(gm*ro,0)+' ('+dB(gm*ro)+')')
  +kv2('A<sub>v</sub> = v<sub>out</sub>/v<sub>sig</sub>',fx(hA,3),fx(Av,3)+' ('+dB(Av)+')')+kv2('R<sub>in</sub>',eng(hRin,'Ω'),m&&top!=='cg'?'∞':eng(Rin,'Ω'))+kv2('R<sub>out</sub>',eng(hRout,'Ω'),eng(Rout,'Ω'))+op}
seg('#tDev',tek);seg('#tTop',tek);['#tI','#tWL','#tLam','#tB','#tVA','#tRs','#tRD','#tRE','#tRL','#tVDD'].forEach(i=>$(i).addEventListener('input',tek));

// ================================================================ 2. ayna + diferansiyel çift
function ayna(){const cas=segv('#mTyp')==='c';schAyna(cas);const Iref=P('#mI',100)*1e-6,W1=P('#mW1',20),K=P('#mK',2),lam=P('#mLam',0.1),Vth=P('#mVth',0.4);
 const k1=UN*W1/2,vov=Math.sqrt(Iref/k1),Inom=K*Iref,gm2=2*Inom/vov,ro2=1/(lam*Inom);
 const Rout=cas?gm2*ro2*ro2:ro2,Vmin=cas?Vth+2*vov:vov,V0=cas?Vth+2*vov:Vth+vov; // V0: referans tarafındaki V_DS (diyot)
 const vs=[...Array(181)].map((_,i)=>i*1.8/180);
 const isat=v=>cas?Inom*(1+(v-V0)/(Rout*Inom)):Inom*(1+lam*v)/(1+lam*V0);
 const io=vs.map(v=>v>=Vmin?isat(v):isat(Vmin)*(2*v/Vmin-(v/Vmin)**2));
 plot($('#mPlot'),{x0:0,x1:1.8,y0:0,y1:Inom*1e6*1.35,xl:'V<sub>out</sub> (V)'.replace(/<\/?sub>/g,''),yl:'I_out (µA)',v:[{v:Vmin,c:'vm',l:'V_min'}],h:[{v:Inom*1e6,c:'ref'}],s:[{x:vs,y:io.map(x=>x*1e6),c:'s1',l:cas?T('Kaskod','Cascode'):T('Basit','Simple')}]});
 const at=v=>v>=Vmin?isat(v):NaN;
 $('#mOut').innerHTML=kv('I<sub>out</sub> '+T('(nominal)','(nominal)'),eng(Inom,'A'))+kv('V<sub>ov</sub>',eng(vov,'V'))+kv('V<sub>out,min</sub>',eng(Vmin,'V'))+kv('R<sub>out</sub>',eng(Rout,'Ω'))
  +kv(T('Hata @ 1.2 V','Error @ 1.2 V'),fx((at(1.2)/Inom-1)*100,2)+' %')+kv(T('Diyot V<sub>GS</sub>','Diode V<sub>GS</sub>'),eng(Vth+vov,'V'))}
function cift(){schCift();const I=P('#dI',200)*1e-6,W=P('#dW',40),Wp=P('#dWp',40),lam=P('#dLam',0.1);
 const k=UN*W,gm=Math.sqrt(k*I),vov=I/gm,ro=1/(lam*I/2),gm3=Math.sqrt(2*UP*Wp*I/2),Rss=1/(lam*I);
 const Av=gm*par(ro,ro),Acm=1/(2*gm3*Rss),cmrr=Av/Acm,vmax=Math.sqrt(2*I/k);
 const xs=[...Array(241)].map((_,i)=>-2*vmax+i*4*vmax/240);
 const mos=xs.map(v=>Math.abs(v)>=vmax?Math.sign(v):(k/2*v*Math.sqrt(4*I/k-v*v))/I);
 const bjt=xs.map(v=>Math.tanh(v/(2*VT)));
 plot($('#dPlot'),{x0:xs[0]*1e3,x1:xs[240]*1e3,y0:-1.1,y1:1.1,lgl:1,xl:'V_in1 − V_in2 (mV)',yl:'ΔI / I_SS',v:[{v:-vmax*1e3,c:'vm'},{v:vmax*1e3,c:'vm',l:'±√2·V_ov'}],
  s:[{x:xs.map(x=>x*1e3),y:mos,c:'s1',l:'MOS'},{x:xs.map(x=>x*1e3),y:bjt,c:'s2',l:T('Bipolar (aynı I_SS)','Bipolar (same I_SS)')}]});
 $('#dOut').innerHTML=kv('g<sub>m1,2</sub>',eng(gm,'S'))+kv('V<sub>ov</sub>',eng(vov,'V'))+kv('A<sub>v</sub> = g<sub>m</sub>(r<sub>on</sub>∥r<sub>op</sub>)',fx(Av,1)+' ('+fx(20*Math.log10(Av),1)+' dB)')
  +kv('|A<sub>CM</sub>| ≈ 1/(2g<sub>m3</sub>R<sub>SS</sub>)',fx(Acm,4))+kv('CMRR',fx(20*Math.log10(cmrr),1)+' dB')+kv(T('Tam anahtarlama','Full switching'),'±'+eng(vmax,'V'))+kv(T('Bipolar karşılığı','Bipolar counterpart'),'≈ ±4V<sub>T</sub> = ±'+eng(4*VT,'V'))}
seg('#mTyp',ayna);['#mI','#mW1','#mK','#mLam','#mVth'].forEach(i=>$(i).addEventListener('input',ayna));['#dI','#dW','#dWp','#dLam'].forEach(i=>$(i).addEventListener('input',cift));

// ================================================================ 3. frekans cevabı
function frekCS(){const Rs=P('#fRs',1e3),gm=P('#fGm',5)*1e-3,RD=P('#fRD',2e3),Cgs=P('#fCgs',20)*1e-15,Cgd=P('#fCgd',5)*1e-15,Cdb=P('#fCdb',10)*1e-15;
 const els=[{t:'R',a:1,b:0,v:Rs},{t:'C',a:1,b:0,v:Cgs},{t:'C',a:1,b:2,v:Cgd},{t:'R',a:2,b:0,v:RD},{t:'C',a:2,b:0,v:Cdb},{t:'G',a:2,b:0,c:1,d:0,v:gm}];
 const A0=gm*RD,xi=Cgs*Cgd+Cgs*Cdb+Cgd*Cdb,b2=Rs*RD*xi,b1=Rs*(1+gm*RD)*Cgd+Rs*Cgs+RD*(Cgd+Cdb);
 const dsc=b1*b1-4*b2,w1=dsc>=0?(b1-Math.sqrt(dsc))/(2*b2):NaN,w2=dsc>=0?(b1+Math.sqrt(dsc))/(2*b2):NaN;
 const win=1/(Rs*(Cgs+(1+gm*RD)*Cgd)),wout=1/(RD*(Cdb+Cgd*(1+1/(gm*RD)))),wz=gm/Cgd,wdom=1/b1,wnd=b1/b2;
 const fs=logsp(1e6,1e12,301),H=fs.map(f=>{const V=mna(2,els,[[1,[1/Rs,0]]],2*Math.PI*f);return V[2]});
 const mag=H.map(h=>20*Math.log10(cabs(h))),ph=unwrap(H.map(carg)).map(deg);const ph0=ph[0];
 const mil=fs.map(f=>{const w=2*Math.PI*f;return 20*Math.log10(A0/Math.hypot(1,w/win)/Math.hypot(1,w/wout))});
 let f3=NaN;for(let i=1;i<fs.length;i++)if(mag[i]<mag[0]-3){const a=mag[i-1],b=mag[i];f3=fs[i-1]*Math.pow(fs[i]/fs[i-1],(mag[0]-3-a)/(b-a));break}
 const top=Math.ceil(mag[0]/10)*10+5;
 plot($('#fPlot'),{xlog:1,x0:1e6,x1:1e12,y0:top-80,y1:top,xl:T('Frekans (Hz)','Frequency (Hz)'),yl:'|H| (dB)',y2:{y0:-270,y1:0,l:T('faz (°)','phase (°)')},
  v:[{v:w1/2/Math.PI,c:'vm',l:'p1'},{v:w2/2/Math.PI,c:'vm',l:'p2'},{v:wz/2/Math.PI,c:'vz',l:'z'}],
  s:[{x:fs,y:mag,c:'s1',l:T('Tam çözüm','Exact')},{x:fs,y:mil,c:'s1d',l:'Miller'},{x:fs,y:ph.map(p=>p-ph0-0),c:'s2',ax:2,l:T('Faz (tam)','Phase (exact)')}]});
 const F=w=>eng(w/2/Math.PI,'Hz');
 $('#fOut').innerHTML=kv(T('DC kazanç','DC gain'),fx(-A0,2)+' ('+fx(20*Math.log10(A0),1)+' dB)')+kv2(T('Giriş kutbu p₁','Input pole p₁'),'Miller '+F(win)+' · '+T('baskın','dominant')+' '+F(wdom),F(w1))
  +kv2(T('Çıkış kutbu p₂','Output pole p₂'),'Miller '+F(wout)+' · b₁/b₂ '+F(wnd),F(w2))+kv(T('Sağ yarı düzlem sıfırı','RHP zero')+' g<sub>m</sub>/C<sub>GD</sub>',F(wz))
  +kv('f<sub>−3 dB</sub>',eng(f3,'Hz'))+kv(T('Miller ile C<sub>in</sub>','Miller C<sub>in</sub>'),eng(Cgs+(1+gm*RD)*Cgd,'F'))+kv('f<sub>T</sub> = g<sub>m</sub>/2π(C<sub>GS</sub>+C<sub>GD</sub>)',eng(gm/(2*Math.PI*(Cgs+Cgd)),'Hz'))}
['#fRs','#fGm','#fRD','#fCgs','#fCgd','#fCdb'].forEach(i=>$(i).addEventListener('input',frek));seg('#fTop',frek);
const fm3=(fs,mag)=>{for(let i=1;i<fs.length;i++)if(mag[i]<mag[0]-3){const a=mag[i-1],b=mag[i];return fs[i-1]*Math.pow(fs[i]/fs[i-1],(mag[0]-3-a)/(b-a))}return NaN};
function frek(){const tp=segv('#fTop');schFrek(tp);$('#fRDl').innerHTML=tp==='cs'?'R<sub>D</sub> ∥ r<sub>o</sub> (Ω)':tp==='sf'?'R<sub>L</sub> (Ω)':'R<sub>D</sub> (Ω)';if(tp==='cs')return frekCS();
 const Rs=P('#fRs',1e3),gm=P('#fGm',5)*1e-3,RD=P('#fRD',2e3),Cgs=P('#fCgs',20)*1e-15,Cgd=P('#fCgd',5)*1e-15,Cdb=P('#fCdb',10)*1e-15;
 let els,n,out;
 if(tp==='cg'){els=[{t:'R',a:1,b:0,v:Rs},{t:'C',a:1,b:0,v:Cgs},{t:'G',a:2,b:1,c:0,d:1,v:gm},{t:'R',a:2,b:0,v:RD},{t:'C',a:2,b:0,v:Cgd+Cdb}];n=2;out=2}
 if(tp==='sf'){els=[{t:'R',a:1,b:0,v:Rs},{t:'C',a:1,b:0,v:Cgd},{t:'C',a:1,b:2,v:Cgs},{t:'G',a:0,b:2,c:1,d:2,v:gm},{t:'R',a:2,b:0,v:RD},{t:'C',a:2,b:0,v:Cdb}];n=2;out=2}
 if(tp==='cas'){els=[{t:'R',a:1,b:0,v:Rs},{t:'C',a:1,b:0,v:Cgs},{t:'C',a:1,b:2,v:Cgd},{t:'G',a:2,b:0,c:1,d:0,v:gm},{t:'C',a:2,b:0,v:Cdb+Cgs},{t:'G',a:3,b:2,c:0,d:2,v:gm},{t:'R',a:3,b:0,v:RD},{t:'C',a:3,b:0,v:Cgd+Cdb}];n=3;out=3}
 const csE=[{t:'R',a:1,b:0,v:Rs},{t:'C',a:1,b:0,v:Cgs},{t:'C',a:1,b:2,v:Cgd},{t:'R',a:2,b:0,v:RD},{t:'C',a:2,b:0,v:Cdb},{t:'G',a:2,b:0,c:1,d:0,v:gm}];
 const fs=logsp(1e6,1e12,301),W=f=>2*Math.PI*f;
 const H=fs.map(f=>mna(n,els,[[1,[1/Rs,0]]],W(f))[out]),Hc=fs.map(f=>mna(2,csE,[[1,[1/Rs,0]]],W(f))[2]);
 const mag=H.map(h=>20*Math.log10(cabs(h))),magc=Hc.map(h=>20*Math.log10(cabs(h))),ph=unwrap(H.map(carg)).map(deg),ph0=ph[0];
 const f3=fm3(fs,mag),f3c=fm3(fs,magc),F=x=>eng(x,'Hz'),tw=2*Math.PI;
 let A0,hp=[],extra='';
 if(tp==='cg'){A0=gm*RD/(1+gm*Rs);hp=[[T('Giriş kutbu','Input pole')+' 1/(R<sub>sig</sub>∥g<sub>m</sub><sup>−1</sup>)C<sub>GS</sub>',1/(tw*par(Rs,1/gm)*Cgs)],[T('Çıkış kutbu','Output pole')+' 1/R<sub>D</sub>(C<sub>GD</sub>+C<sub>DB</sub>)',1/(tw*RD*(Cgd+Cdb))]]}
 if(tp==='cas'){A0=gm*RD;hp=[[T('Giriş kutbu (Miller ×2)','Input pole (Miller ×2)'),1/(tw*Rs*(Cgs+2*Cgd))],[T('X düğümü kutbu','Node X pole')+' g<sub>m</sub>/(C<sub>GS</sub>+C<sub>DB</sub>+2C<sub>GD</sub>)',gm/(tw*(Cgs+Cdb+2*Cgd))],[T('Çıkış kutbu','Output pole'),1/(tw*RD*(Cgd+Cdb))]]}
 if(tp==='sf'){A0=gm*RD/(1+gm*RD);hp=[[T('Giriş kutbu (Miller, C<sub>GS</sub>(1−A<sub>v</sub>))','Input pole (Miller, C<sub>GS</sub>(1−A<sub>v</sub>))'),1/(tw*Rs*(Cgd+Cgs*(1-A0)))],[T('Çıkış kutbu','Output pole')+' (g<sub>m</sub>+1/R<sub>L</sub>)/C<sub>L</sub>',(gm+1/RD)/(tw*Cdb)],[T('Sıfır','Zero')+' g<sub>m</sub>/C<sub>GS</sub>',gm/(tw*Cgs)]];
  const eZ=els.filter(e=>!(e.t==='C'&&e.b===0)),Z=f=>cabs(mna(2,eZ,[[2,[1,0]]],W(f))[2]),z0=Z(1e6),z1=Z(Math.min(1e12,10*gm/(tw*Cgs)));
  extra=kv(T('Z<sub>out</sub> (yalnız C<sub>GS</sub>) düşük → yüksek frekans','Z<sub>out</sub> (C<sub>GS</sub> only) low → high frequency'),eng(z0,'Ω')+' → '+eng(z1,'Ω'))+kv(T('Çıkış davranışı','Output behaviour'),z1>z0*1.05?T('endüktif (R<sub>sig</sub> > 1/g<sub>m</sub>)','inductive (R<sub>sig</sub> > 1/g<sub>m</sub>)'):T('endüktif değil','not inductive'),z1>z0*1.05?'bad':'good')}
 const top=Math.ceil(Math.max(mag[0],magc[0])/10)*10+5;
 plot($('#fPlot'),{xlog:1,x0:1e6,x1:1e12,y0:top-80,y1:top,xl:T('Frekans (Hz)','Frequency (Hz)'),yl:'|H| (dB)',y2:{y0:-270,y1:90,l:T('faz (°)','phase (°)')},
  v:hp.map((h,i)=>({v:h[1],c:i===2&&tp==='sf'?'vz':'vm',l:i===2&&tp==='sf'?'z':'p'+(i+1)})),
  s:[{x:fs,y:mag,c:'s1',l:T('Tam çözüm','Exact')},{x:fs,y:magc,c:'s1d',l:T('CS, aynı değerler','CS, same values')},{x:fs,y:ph.map(p=>p-ph0),c:'s2',ax:2,l:T('Faz (tam)','Phase (exact)')}]});
 $('#fOut').innerHTML=kv(T('DC kazanç','DC gain'),fx(tp==='cas'?-A0:A0,3)+' ('+fx(20*Math.log10(A0),1)+' dB)')+kv('f<sub>−3 dB</sub>',F(f3))+kv(T('Aynı değerlerle CS','CS with same values'),F(f3c))
  +hp.map(h=>kv(h[0],F(h[1]))).join('')+extra}


// ================================================================ 4. geri besleme
const GU={vv:['V/V','V/V'],vi:['Ω','S'],iv:['S','Ω'],ii:['A/A','A/A']};
function gb(){const tp=$('#gTop').value,A0=P('#gA',1e3),fA=P('#gF',100)*1e3,B=P('#gB',0.1),Ri=P('#gRi',1e4),Ro=P('#gRo',1e3),dA=P('#gD',20);
 $('#gAu').textContent=GU[tp][0];$('#gBu').textContent=GU[tp][1];
 const T0=A0*B,Acl=A0/(1+T0),fc=fA*(1+T0);schGb(tp,A0,B,Acl);
 const rin=tp==='vv'||tp==='iv'?Ri*(1+T0):Ri/(1+T0),rout=tp==='vv'||tp==='vi'?Ro/(1+T0):Ro*(1+T0);
 const A2=A0*(1+dA/100),Acl2=A2/(1+A2*B);
 const fs=logsp(1e2,1e10,241),mo=fs.map(f=>20*Math.log10(A0/Math.hypot(1,f/fA))),mc=fs.map(f=>20*Math.log10(Acl/Math.hypot(1,f/fc)));
 const top=Math.ceil(20*Math.log10(A0)/20)*20+10;
 plot($('#gPlot'),{xlog:1,x0:1e2,x1:1e10,y0:top-120,y1:top,xl:T('Frekans (Hz)','Frequency (Hz)'),yl:'|A| (dB)',v:[{v:fA,c:'vm',l:'f_A'},{v:fc,c:'vm',l:'f_A(1+T)'}],
  s:[{x:fs,y:mo,c:'s1d',l:T('Açık çevrim','Open loop')},{x:fs,y:mc,c:'s1',l:T('Kapalı çevrim','Closed loop')}]});
 const arrow=(a,b)=>b>a?'↑':'↓';
 $('#gOut').innerHTML=kv(T('Döngü kazancı','Loop gain')+' T = A<sub>0</sub>β',fx(T0,2)+' ('+fx(20*Math.log10(T0),1)+' dB)')+kv(T('Kapalı çevrim kazancı','Closed-loop gain'),fx(Acl,4)+' '+GU[tp][0]+' · 1/β = '+fx(1/B,3))
  +kv(T('Bant genişliği','Bandwidth'),eng(fA,'Hz')+' → '+eng(fc,'Hz'))+kv(T('Kazanç × bant genişliği','Gain × bandwidth'),eng(A0*fA,'')+' = '+eng(Acl*fc,''))
  +kv('R<sub>in</sub> '+arrow(Ri,rin),eng(Ri,'Ω')+' → '+eng(rin,'Ω'))+kv('R<sub>out</sub> '+arrow(Ro,rout),eng(Ro,'Ω')+' → '+eng(rout,'Ω'))
  +kv(T('Duyarsızlaşma','Desensitization'),T(`A %${fx(dA,0)} değişince A<sub>cl</sub> %${fx((Acl2/Acl-1)*100,3)} değişir`,`A changes ${fx(dA,0)}% → A<sub>cl</sub> changes ${fx((Acl2/Acl-1)*100,3)}%`))}
['#gTop','#gA','#gF','#gB','#gRi','#gRo','#gD'].forEach(i=>$(i).addEventListener('input',gb));

// ================================================================ 5. kararlılık
function polyroots(c){/* monik değil: c[0]+c[1]x+..+c[n]x^n, Durand–Kerner */const n=c.length-1,a=c.map(x=>[x/c[n],0]);
 let z=[...Array(n)].map((_,i)=>{const r=1+Math.max(...c.slice(0,n).map(x=>Math.abs(x/c[n])));return[r*Math.cos(2*Math.PI*i/n+0.4),r*Math.sin(2*Math.PI*i/n+0.4)]});
 const ev=x=>{let s=[0,0];for(let k=n;k>=0;k--)s=cadd(cmul(s,x),a[k]);return s};
 for(let it=0;it<500;it++){let mx=0;z=z.map((zi,i)=>{let d=[1,0];z.forEach((zj,j)=>{if(j!==i)d=cmul(d,csub(zi,zj))});const st=cdiv(ev(zi),d);mx=Math.max(mx,cabs(st)/(1+cabs(zi)));return csub(zi,st)});if(mx<1e-14)break}
 return z}
function loopAt(f,A0,B,ps){let h=[A0*B,0];for(const p of ps)h=cdiv(h,[1,f/p]);return h}
function margins(A0,B,ps){const L=f=>cabs(loopAt(f,A0,B,ps)),Ph=f=>{let s=0;for(const p of ps)s-=Math.atan(f/p);return s};
 let fu=NaN,f180=NaN;if(A0*B>1){let a=1,b=1e15;for(let i=0;i<200;i++){const m=Math.sqrt(a*b);if(L(m)>1)a=m;else b=m}fu=Math.sqrt(a*b)}
 if(ps.length>=3){let a=1,b=1e16;for(let i=0;i<200;i++){const m=Math.sqrt(a*b);if(Ph(m)>-Math.PI)a=m;else b=m}f180=Math.sqrt(a*b)}
 return{fu,pm:isFinite(fu)?180+deg(Ph(fu)):NaN,f180,gm:isFinite(f180)?-20*Math.log10(L(f180)):Infinity}}
function kar(){const A0=10**(P('#sA',60)/20),B=P('#sB',1),ps=[P('#s1',1),P('#s2',500)].concat($('#s3on').checked?[P('#s3',3000)]:[]).map(x=>x*1e6);
 const M=margins(A0,B,ps),fs=logsp(1e4,1e11,281);
 const lg=fs.map(f=>20*Math.log10(cabs(loopAt(f,A0,B,ps)))),ph=fs.map(f=>{let s=0;for(const p of ps)s-=Math.atan(f/p);return deg(s)});
 const top=Math.ceil(20*Math.log10(A0*B)/20)*20+10;
 plot($('#sBode'),{xlog:1,x0:1e4,x1:1e11,y0:top-140,y1:top,xl:T('Frekans (Hz)','Frequency (Hz)'),yl:'|βA| (dB)',y2:{y0:-270,y1:0,l:T('faz (°)','phase (°)')},
  h:[{v:0,c:'ref'},{v:-180,c:'ref2',ax:2}],v:[{v:M.fu,c:'vm',l:'f_u'},{v:M.f180,c:'vz',l:'f_180'}],
  s:[{x:fs,y:lg,c:'s1',l:'|βA|'},{x:fs,y:ph,c:'s2',ax:2,l:T('∠βA','∠βA')}]});
 // kapalı çevrim: A0/(D(s)+βA0), D=∏(1+s/ωp). x = s/ωu ölçeklemesi
 const wu=2*Math.PI*(isFinite(M.fu)?M.fu:ps[0]),wp=ps.map(p=>2*Math.PI*p/wu);let D=[1];
 for(const w of wp){const nd=Array(D.length+1).fill(0);D.forEach((c,i)=>{nd[i]+=c;nd[i+1]+=c/w});D=nd}
 const Pc=D.slice();Pc[0]+=B*A0;const r=polyroots(Pc),yinf=A0/Pc[0];
 const dP=x=>{let s=[0,0];for(let k=Pc.length-1;k>=1;k--)s=cadd(cmul(s,x),[k*Pc[k],0]);return s};
 const stable=r.every(z=>z[0]<0);schKar(r,wp.map(w=>-w),stable);const tmax=stable?Math.min(60,12/Math.min(...r.map(z=>-z[0]))):25;
 const ts=[...Array(401)].map((_,i)=>i*tmax/400),ys=ts.map(t=>{let s=yinf;for(const z of r){const res=cdiv([A0,0],cmul(z,dP(z)));const e=Math.exp(z[0]*t);s+=cmul(res,[e*Math.cos(z[1]*t),e*Math.sin(z[1]*t)])[0]}return s/yinf});
 let os=Math.max(...ys)-1,ts2=NaN;if(stable){for(let i=ys.length-1;i>=0;i--)if(Math.abs(ys[i]-1)>0.02){ts2=ts[Math.min(i+1,400)];break}}
 const tsc=1/wu;
 plot($('#sStep'),{x0:0,x1:tmax*tsc*1e9,y0:stable?Math.min(0,Math.min(...ys)-0.05):-2,y1:stable?Math.max(1.2,Math.max(...ys)+0.1):3,xl:T('Zaman (ns)','Time (ns)'),yl:'y(t) / y(∞)',h:[{v:1,c:'ref'}],
  s:[{x:ts.map(t=>t*tsc*1e9),y:ys,c:'s1',l:T('Basamak cevabı','Step response')}]});
 const pmC=M.pm>=60?'good':M.pm>=45?'':'bad';
 $('#sOut').innerHTML=kv(T('Döngü kazancı βA<sub>0</sub>','Loop gain βA<sub>0</sub>'),fx(20*Math.log10(A0*B),1)+' dB')+kv(T('Birim kazanç frekansı','Unity-gain freq.')+' f<sub>u</sub>',eng(M.fu,'Hz'))
  +kv(T('Faz payı','Phase margin'),fx(M.pm,1)+'°',pmC)+kv(T('Kazanç payı','Gain margin'),isFinite(M.gm)?fx(M.gm,1)+' dB':'∞',M.gm<0?'bad':'')
  +kv(T('Kararlılık','Stability'),stable?T('kararlı','stable'):T('KARARSIZ','UNSTABLE'),stable?'good':'bad')+kv(T('Aşma','Overshoot'),stable?fx(Math.max(0,os)*100,1)+' %':'—')
  +kv(T('%2 yerleşme','2% settling'),stable&&isFinite(ts2)?eng(ts2*tsc,'s'):'—')}
$('#sComp').addEventListener('click',()=>{const A0=10**(P('#sA',60)/20),B=P('#sB',1),rest=[P('#s2',500)].concat($('#s3on').checked?[P('#s3',3000)]:[]).map(x=>x*1e6);
 let a=1e-3,b=rest[0]*0.999;if(margins(A0,B,[b,...rest]).pm>=60){$('#s1').value=+(b/1e6).toPrecision(3);kar();return}
 for(let i=0;i<100;i++){const m=Math.sqrt(a*b);if(margins(A0,B,[m,...rest]).pm>60)a=m;else b=m}$('#s1').value=+(a/1e6).toPrecision(3);kar()});
['#sA','#sB','#s1','#s2','#s3','#s3on'].forEach(i=>$(i).addEventListener('input',kar));

// ================================================================ 6. iki katlı op-amp
function opamp(){const GBW=P('#oG',50)*1e6,CL=P('#oCL',2)*1e-12,SR=P('#oSR',50)*1e6,VDD=P('#oV',1.8),ov6=P('#oOv',0.2),lam=P('#oLam',0.1),C1=P('#oC1',100)*1e-15,rz=$('#oRz').value;
 schOpamp(rz!=='0');const Cc=0.22*CL,I5=SR*Cc,gm1=2*Math.PI*GBW*Cc,WL1=gm1*gm1/(UN*I5),ov1=I5/gm1,gm6=Math.max(10*gm1,2.2*gm1*CL/Cc),I6=gm6*ov6/2,WL6=gm6/(UP*ov6);
 const R1=1/(2*lam*I5/2),R2=1/(2*lam*I6),A1=gm1*R1,A2=gm6*R2,Rz=rz==='0'?0:rz==='1'?1/gm6:(1+CL/Cc)/gm6;
 const steps=[[T('Kompanzasyon kapasitörü','Compensation capacitor'),'C<sub>c</sub> = 0.22·C<sub>L</sub>',eng(Cc,'F')],[T('Kuyruk akımı (slew)','Tail current (slew)'),'I<sub>5</sub> = SR·C<sub>c</sub>',eng(I5,'A')],
  [T('Giriş geçiş iletkenliği','Input transconductance'),'g<sub>m1</sub> = 2π·GBW·C<sub>c</sub>',eng(gm1,'S')],[T('Giriş çifti boyutu','Input pair size'),'(W/L)<sub>1</sub> = g<sub>m1</sub>²/(μ<sub>n</sub>C<sub>ox</sub>I<sub>5</sub>)',fx(WL1,1)+' (V<sub>ov1</sub> = '+eng(ov1,'V')+')'],
  [T('İkinci kat g<sub>m</sub>','Second-stage g<sub>m</sub>'),'g<sub>m6</sub> = max(10, 2.2·C<sub>L</sub>/C<sub>c</sub>)·g<sub>m1</sub>',eng(gm6,'S')],[T('Çıkış katı akımı','Output-stage current'),'I<sub>6</sub> = g<sub>m6</sub>V<sub>ov6</sub>/2',eng(I6,'A')+' · (W/L)<sub>6</sub> = '+fx(WL6,1)],
  [T('Sıfırlama direnci','Nulling resistor'),rz==='0'?T('yok: sağ yarı düzlem sıfırı g<sub>m6</sub>/C<sub>c</sub>','none: RHP zero at g<sub>m6</sub>/C<sub>c</sub>'):rz==='1'?'R<sub>z</sub> = 1/g<sub>m6</sub>':'R<sub>z</sub> = (1 + C<sub>L</sub>/C<sub>c</sub>)/g<sub>m6</sub>',rz==='0'?eng(gm6/Cc/2/Math.PI,'Hz'):eng(Rz,'Ω')],
  [T('Kazanç','Gain'),'g<sub>m1</sub>(r<sub>o2</sub>∥r<sub>o4</sub>)·g<sub>m6</sub>(r<sub>o6</sub>∥r<sub>o7</sub>)',fx(A1,0)+' × '+fx(A2,0)+' = '+fx(20*Math.log10(A1*A2),1)+' dB'],
  [T('Güç','Power'),'V<sub>DD</sub>(I<sub>5</sub> + I<sub>6</sub>)',eng(VDD*(I5+I6),'W')]];
 $('#oSteps').innerHTML=steps.map(s=>`<li><span>${s[0]}</span><code>${s[1]}</code><b>${s[2]}</b></li>`).join('');
 // MNA: 1 = birinci kat çıkışı, 2 = çıkış, 3 = Rz–Cc ara düğümü
 const els=[{t:'R',a:1,b:0,v:R1},{t:'C',a:1,b:0,v:C1},{t:'G',a:2,b:0,c:1,d:0,v:gm6},{t:'R',a:2,b:0,v:R2},{t:'C',a:2,b:0,v:CL}];
 if(Rz>0)els.push({t:'C',a:1,b:3,v:Cc},{t:'R',a:3,b:2,v:Rz});else els.push({t:'C',a:1,b:2,v:Cc});
 const n=Rz>0?3:2,H=f=>mna(n,els,[[1,[gm1,0]]],2*Math.PI*f)[2];
 const fs=logsp(1e2,1e11,361),Hs=fs.map(H),mag=Hs.map(h=>20*Math.log10(cabs(h))),ph=unwrap(Hs.map(carg)).map(deg),ph0=ph[0];
 let fu=NaN,pm=NaN;for(let i=1;i<fs.length;i++)if(mag[i]<0&&mag[i-1]>=0){const t=mag[i-1]/(mag[i-1]-mag[i]);fu=fs[i-1]*Math.pow(fs[i]/fs[i-1],t);const p=ph[i-1]+(ph[i]-ph[i-1])*t;pm=180+(p-ph0);break}
 const top=Math.ceil(mag[0]/20)*20+10;
 plot($('#oPlot'),{xlog:1,x0:1e2,x1:1e11,y0:top-160,y1:top,xl:T('Frekans (Hz)','Frequency (Hz)'),yl:'|A| (dB)',y2:{y0:-270,y1:0,l:T('faz (°)','phase (°)')},h:[{v:0,c:'ref'},{v:-180,c:'ref2',ax:2}],v:[{v:fu,c:'vm',l:'f_u'}],
  s:[{x:fs,y:mag,c:'s1',l:'|A|'},{x:fs,y:ph.map(p=>p-ph0),c:'s2',ax:2,l:'∠A'}]});
 $('#oOut').innerHTML=kv2(T('Birim kazanç frekansı','Unity-gain frequency'),eng(GBW,'Hz'),eng(fu,'Hz'))+kv2(T('Faz payı','Phase margin'),rz==='2'?'≈ 90°':'≈ 60°',fx(pm,1)+'°')+kv2(T('DC kazanç','DC gain'),fx(20*Math.log10(A1*A2),1)+' dB',fx(mag[0],1)+' dB')
  +kv(T('İkinci kutup','Second pole')+' g<sub>m6</sub>/C<sub>L</sub>',eng(gm6/CL/2/Math.PI,'Hz'))}
['#oG','#oCL','#oSR','#oV','#oOv','#oLam','#oC1','#oRz'].forEach(i=>$(i).addEventListener('input',opamp));


// ================================================================ 1. diyot devreleri
function diyot(){const typ=segv('#yTyp');schDiyot(typ);$('#diyot').dataset.typ=typ;
 const Vp=P('#yVp',5),f=P('#yF',60),Vd=P('#yVd',0.8),RL=P('#yRL',100),C=P('#yC',1000)*1e-6,VB=P('#yVB',2),Tp=1/f,w=2*Math.PI*f,N=2400,dt=3*Tp/N;
 const ts=[],vi=[],vo=[];
 if(typ==='l'){const hi=VB+Vd;for(let i=0;i<=N;i++){const t=i*dt,v=Vp*Math.sin(w*t);ts.push(t*1e3);vi.push(v);vo.push(Math.max(-hi,Math.min(hi,v)))}
  plot($('#yPlot'),{x0:0,x1:3*Tp*1e3,y0:-Vp*1.15,y1:Vp*1.15,xl:T('Zaman (ms)','Time (ms)'),yl:'V',h:[{v:0,c:'ref'}],s:[{x:ts,y:vi,c:'s1d',l:'v_in'},{x:ts,y:vo,c:'s1',l:'v_out'}]});
  const fr=hi<Vp?1-2*Math.asin(hi/Vp)/Math.PI:0;
  $('#yOut').innerHTML=kv(T('Kırpma seviyeleri','Clipping levels'),'± (V<sub>B</sub> + V<sub>D,on</sub>) = ±'+eng(hi,'V'))+kv(T('Kırpılan süre','Time clipped'),fx(fr*100,1)+' %')+kv(T('Diyot','Diode'),T('iki ters paralel diyot + V<sub>B</sub>','two anti-parallel diodes + V<sub>B</sub>'));return}
 const full=typ==='f',Von=(full?2:1)*Vd,Vo=Vp-Von;let v=0,cond=0,ip=0,vmax=-1e9,vmin=1e9;
 for(let i=0;i<=N;i++){const t=i*dt,vin=Vp*Math.sin(w*t),src=full?Math.abs(vin):vin,last=t>=2*Tp;let ch=false;
  if(src-Von>v){const nv=src-Von;if(last)ip=Math.max(ip,C*(nv-v)/dt+nv/RL);v=nv;ch=true}else v*=Math.exp(-dt/(RL*C));
  if(last){vmax=Math.max(vmax,v);vmin=Math.min(vmin,v);if(ch)cond+=dt}ts.push(t*1e3);vi.push(vin);vo.push(v)}
 const fr=full?2*f:f,Vr=Vo/(RL*C*fr),dT=Math.sqrt(2*Vr/Vo)/w,Ip=C*w*Vo*Math.sqrt(2*Vr/Vo)+Vo/RL,piv=full?Vp-Vd:2*Vp-Vd;
 plot($('#yPlot'),{x0:0,x1:3*Tp*1e3,y0:-Vp*1.15,y1:Vp*1.15,xl:T('Zaman (ms)','Time (ms)'),yl:'V',h:[{v:0,c:'ref'}],s:[{x:ts,y:vi,c:'s1d',l:'v_in'},{x:ts,y:vo,c:'s1',l:'v_out'}]});
 const n=full?2:1;
 $('#yOut').innerHTML=kv(T('Çıkış tepe','Output peak'),eng(Vo,'V'))+kv2(T('Dalgalanma','Ripple')+' V<sub>R</sub>',eng(Vr,'V')+' = V<sub>p</sub>/(R<sub>L</sub>C<sub>1</sub>'+(full?'·2f':'·f')+')',eng(vmax-vmin,'V'))
  +kv(T('Ortalama çıkış','Average output'),eng(Vo-(vmax-vmin)/2,'V'))+kv2(T('İletim süresi / periyot','Conduction time / period'),eng(dT,'s'),eng(cond/n,'s'))
  +kv2(T('Tepe diyot akımı','Peak diode current'),eng(Ip,'A'),eng(ip,'A'))+kv(T('Tepe ters gerilim (PIV)','Peak inverse voltage (PIV)'),eng(piv,'V')+(full?'':' = 2V<sub>p</sub> − V<sub>D,on</sub>'))
  +(Vr>0.3*Vo?kv(T('Uyarı','Warning'),T('V<sub>R</sub> ≪ V<sub>p</sub> varsayımı bozuldu: formüller yaklaşık değil','V<sub>R</sub> ≪ V<sub>p</sub> broken: formulas no longer hold'),'bad'):'')}
seg('#yTyp',diyot);['#yVp','#yF','#yVd','#yRL','#yC','#yVB'].forEach(i=>$(i).addEventListener('input',diyot));

// ================================================================ 3. kaskod
function kaskod(){const m=segv('#kDev')==='mos',ld=segv('#kLd');schKaskod(m,ld);$('#kaskod').dataset.dev=m?'mos':'bjt';
 const I=P('#kI',0.2)*1e-3,VDD=P('#kVDD',1.8);let gm,ro,rpi=Infinity,beta=Infinity,vsat;
 if(m){const WL=P('#kWL',40),lam=P('#kLam',0.1);gm=Math.sqrt(2*UN*WL*I);vsat=2*I/gm;ro=1/(lam*I)}else{beta=P('#kB',100);gm=I/VT;rpi=beta/gm;ro=P('#kVA',10)/I;vsat=0.3}
 const rx=par(ro,rpi),Rcas=ro*(1+gm*rx)+rx,Rld=ld==='i'?Infinity:ld==='c'?Rcas:ro;
 const cas=(load)=>{const e=[{t:'R',a:1,b:0,v:1},{t:'R',a:2,b:0,v:ro},{t:'G',a:2,b:0,c:1,d:0,v:gm},{t:'R',a:3,b:2,v:ro},{t:'G',a:3,b:2,c:0,d:2,v:gm}];
  if(!m)e.push({t:'R',a:1,b:0,v:rpi},{t:'R',a:2,b:0,v:rpi});if(load&&isFinite(Rld))e.push({t:'R',a:3,b:0,v:Rld});return e};
 const cs=(load)=>{const e=[{t:'R',a:1,b:0,v:1},{t:'R',a:2,b:0,v:ro},{t:'G',a:2,b:0,c:1,d:0,v:gm}];if(load&&isFinite(Rld))e.push({t:'R',a:2,b:0,v:Rld});return e};
 const Av=mna(3,cas(true),[[1,[1,0]]],0)[3][0],Ro=mna(3,cas(false),[[3,[1,0]]],0)[3][0],Avc=mna(2,cs(true),[[1,[1,0]]],0)[2][0];
 const hA=-gm*par(Rcas,Rld),hAc=-gm*par(ro,Rld);
 const nst=ld==='i'?0:ld==='c'?2:1,swc=VDD-2*vsat-nst*vsat,sws=VDD-vsat-Math.min(nst,1)*vsat,dB=x=>fx(20*Math.log10(Math.abs(x)),1)+' dB';
 $('#kOut').innerHTML=kv('g<sub>m</sub> · r<sub>o</sub>',eng(gm,'S')+' · '+eng(ro,'Ω'))+kv2(T('Kaskod R<sub>out</sub>','Cascode R<sub>out</sub>'),eng(Rcas,'Ω')+' = r<sub>o</sub>(1+g<sub>m</sub>'+(m?'r<sub>o</sub>':'(r<sub>o</sub>∥r<sub>π</sub>)')+')+…',eng(Ro,'Ω'))
  +kv(T('CS R<sub>out</sub>','CS R<sub>out</sub>'),eng(ro,'Ω'))+kv2(T('Kaskod kazancı','Cascode gain'),fx(hA,0),fx(Av,0)+' ('+dB(Av)+')')+kv2(T('CS kazancı (aynı yük)','CS gain (same load)'),fx(hAc,0),fx(Avc,0)+' ('+dB(Avc)+')')
  +kv(T('Kazanç oranı','Gain ratio'),'× '+fx(Av/Avc,1))+(m?'':kv(T('Bipolar sınırı','Bipolar limit')+' βr<sub>o</sub>',eng(beta*ro,'Ω')))
  +kv(T('Çıkış salınımı, kaskod','Output swing, cascode'),swc>0?eng(swc,'V'):T('yetersiz V<sub>DD</sub>','V<sub>DD</sub> too low'),swc>0?'':'bad')+kv(T('Çıkış salınımı, CS','Output swing, CS'),eng(Math.max(0,sws),'V'))}
seg('#kDev',kaskod);seg('#kLd',kaskod);['#kI','#kWL','#kLam','#kB','#kVA','#kVDD'].forEach(i=>$(i).addEventListener('input',kaskod));

// ================================================================ 8. op-amp uygulamaları
function opuyg(){const typ=segv('#uTyp');schOpu(typ);$('#opuyg').dataset.typ=typ;$('#uR2l').innerHTML=typ==='g'?'R<sub>F</sub> (kΩ, 0 = '+T('yok','none')+')':'R<sub>2</sub> (kΩ)';
 const R1=P('#uR1',1)*1e3,R2r=P('#uR2',9)*1e3,C=P('#uC',10)*1e-9,Vi=P('#uVi',0.5),f=P('#uF',100)*1e3,A0=10**(P('#uA',100)/20),GBW=P('#uG',10)*1e6,SR=P('#uSR',2)*1e6,Vos=P('#uOs',2)*1e-3,IB=P('#uIB',50)*1e-9,Vs=P('#uVs',12);
 const w=2*Math.PI*f,Tp=1/f,R2=typ==='g'?(R2r>0?R2r:Infinity):R2r,NG=1+R2/R1,G=typ==='n'?NG:-R2/R1,wa=2*Math.PI*GBW/A0;
 const rate0=Math.abs(Vos/(R1*C))+Math.abs(IB/C),per=typ==='g'?Math.round(Math.min(3000,Math.max(40,isFinite(R2)?6*R2*C/Tp:1.3*Vs/rate0/Tp))):3,tmax=per*Tp,dt=typ==='g'?Tp/40:Math.min(Tp/400,0.2/(2*Math.PI*GBW)),N=Math.min(3e6,Math.ceil(tmax/dt)),dd=tmax/N,ev=Math.max(1,Math.floor(N/700));
 const u=tmax<2e-3?1e6:1e3,ul=u===1e6?'µs':'ms',ts=[],yi=[],yr=[];let vo=0,omax=-1e9,omin=1e9;
 const Rp=par(R1,R2);
 for(let i=0;i<=N;i++){const t=i*dd,vin=Vi*Math.sin(w*t);let dv;
  if(typ==='g'){dv=-((vin-Vos)/R1+(isFinite(R2)?(vo-Vos)/R2:0)-IB)/C*dd}
  else{const vp=(typ==='n'?vin:0)+Vos,vm=(vo*R1+(typ==='i'?vin*R2:0))/(R1+R2)-IB*Rp;dv=wa*(A0*(vp-vm)-vo)*dd}
  dv=Math.max(-SR*dd,Math.min(SR*dd,dv));vo=Math.max(-Vs,Math.min(Vs,vo+dv));
  if(t>=tmax-Tp){omax=Math.max(omax,vo);omin=Math.min(omin,vo)}
  if(i%ev===0){ts.push(t*u);yr.push(vo);yi.push(typ==='g'?Vi/(w*R1*C)*Math.cos(w*t):G*vin)}}
 const yl=Math.max(Vs*0.05,...yr.map(Math.abs),...yi.map(Math.abs))*1.1;
 plot($('#uPlot'),{x0:0,x1:tmax*u,y0:-yl,y1:yl,xl:T('Zaman','Time')+' ('+ul+')',yl:'v_out (V)',h:[{v:0,c:'ref'}],s:[{x:ts,y:yi,c:'s1d',l:T('İdeal','Ideal')},{x:ts,y:yr,c:'s2',l:T('Gerçek','Real')}]});
 const amp=(omax-omin)/2;
 if(typ==='g'){const rate=Math.abs(Vos/(R1*C))+Math.abs(IB/C),wu=1/(R1*C);
  $('#uOut').innerHTML=kv(T('Birim kazanç frekansı','Unity-gain frequency')+' 1/2πR<sub>1</sub>C',eng(wu/2/Math.PI,'Hz'))+kv(T('İdeal genlik','Ideal amplitude')+' V<sub>in</sub>/ωR<sub>1</sub>C',eng(Vi/(w*R1*C),'V'))
   +(isFinite(R2)?kv(T('DC kazanç','DC gain')+' −R<sub>F</sub>/R<sub>1</sub>',fx(-R2/R1,1))+kv(T('Köşe frekansı','Corner')+' 1/2πR<sub>F</sub>C',eng(1/(2*Math.PI*R2*C),'Hz'))+kv(T('Çıkış ofseti','Output offset'),eng(Vos*NG+IB*R2,'V'))
    :kv(T('Ofsetten sürüklenme','Offset drift'),eng(rate,'V/s'))+kv(T('Doymaya kadar','Time to saturate'),eng(Vs/rate,'s'),'bad'))
   +kv(T('Son periyotta çıkış','Output in last period'),eng(omin,'V')+' … '+eng(omax,'V'));return}
 const Greal=G/(1+NG/A0),bw=GBW/NG,fpbw=SR/(2*Math.PI*Math.abs(G)*Vi),slew=SR<w*Math.abs(G)*Vi;
 $('#uOut').innerHTML=kv(T('İdeal kazanç','Ideal gain'),fx(G,3))+kv(T('Sonlu A<sub>0</sub> ile kazanç','Gain with finite A<sub>0</sub>'),fx(Greal,4)+' ('+T('hata','error')+' '+fx((Greal/G-1)*100,4)+' %)')
  +kv(T('Kapalı çevrim bant genişliği','Closed-loop bandwidth')+' GBW/(1+R<sub>2</sub>/R<sub>1</sub>)',eng(bw,'Hz'))+kv(T('Tam güç bant genişliği','Full-power bandwidth')+' SR/2πV<sub>o,p</sub>',eng(fpbw,'Hz'),slew?'bad':'')
  +kv(T('Çıkış ofseti','Output offset')+' V<sub>os</sub>(1+R<sub>2</sub>/R<sub>1</sub>)+I<sub>B</sub>R<sub>2</sub>',eng(Vos*NG+IB*R2,'V'))+kv2(T('Çıkış genliği','Output amplitude'),eng(Math.abs(G)*Vi,'V'),eng(amp,'V'))
  +kv(T('Durum','Status'),slew?T('slew sınırlı: çıkış üçgenleşiyor','slew-limited: output turns triangular'):Math.abs(G)*Vi>Vs?T('doyma','saturation'):f>bw?T('bant dışında: genlik düşüyor','beyond bandwidth: amplitude drops'):T('doğrusal','linear'),slew||Math.abs(G)*Vi>Vs?'bad':'good')}
seg('#uTyp',opuyg);['#uR1','#uR2','#uC','#uVi','#uF','#uA','#uG','#uSR','#uOs','#uIB','#uVs'].forEach(i=>$(i).addEventListener('input',opuyg));

// ================================================================ şema çizim yardımcıları
const Z={
 w:(...p)=>`<path d="M${p.map(q=>q.join(' ')).join('L')}"/>`,
 t:(x,y,s,c='')=>`<text x="${x}" y="${y}" class="${c}">${s}</text>`,
 dot:(x,y)=>`<circle class="dot" cx="${x}" cy="${y}" r="2.8"/>`,
 gnd:(x,y)=>`<path d="M${x} ${y}v6M${x-10} ${y+6}h20M${x-6} ${y+11}h12M${x-2} ${y+16}h4"/>`,
 rail:(x1,x2,y,l='V<tspan dy="3" font-size="9">DD</tspan>')=>`<path d="M${x1} ${y}H${x2}"/><text x="${x2+4}" y="${y+4}">${l}</text>`,
 rv:(x,y,L,l,c='')=>{const m=y+L/2;return `<path class="${c}" d="M${x} ${y}V${m-18}l6 3-12 6 12 6-12 6 12 6-12 6 6 3V${y+L}"/>`+(l?`<text x="${x+10}" y="${m+4}">${l}</text>`:'')},
 rh:(x,y,L,l,c='')=>{const m=x+L/2;return `<path class="${c}" d="M${x} ${y}H${m-18}l3 -6 6 12 6 -12 6 12 6 -12 6 12 3 -6H${x+L}"/>`+(l?`<text x="${m-8}" y="${y-10}">${l}</text>`:'')},
 cv:(x,y,L,l,c='')=>{const m=y+L/2;return `<path class="${c}" d="M${x} ${y}V${m-3}M${x-10} ${m-3}h20M${x-10} ${m+3}h20M${x} ${m+3}V${y+L}"/>`+(l?`<text class="${c}" x="${x+13}" y="${m+4}">${l}</text>`:'')},
 ch:(x,y,L,l,c='')=>{const m=x+L/2;return `<path class="${c}" d="M${x} ${y}H${m-3}M${m-3} ${y-10}v20M${m+3} ${y-10}v20M${m+3} ${y}H${x+L}"/>`+(l?`<text class="${c}" x="${m-8}" y="${y-14}">${l}</text>`:'')},
 // diyot: A'dan B'ye (anot → katot), herhangi bir açıda
 di:(A,B,l='')=>{const dx=B[0]-A[0],dy=B[1]-A[1],L=Math.hypot(dx,dy),a=Math.atan2(dy,dx)*180/Math.PI,m=L/2;
  return `<g transform="translate(${A[0]} ${A[1]}) rotate(${a})"><path d="M0 0H${m-7}M${m+7} 0H${L}"/><path class="fil" d="M${m-7} -8L${m+7} 0L${m-7} 8Z"/><path d="M${m+7} -8v16"/></g>`+(l?`<text x="${(A[0]+B[0])/2+8}" y="${(A[1]+B[1])/2-6}">${l}</text>`:'')},
 isrc:(x,y,L,l)=>{const m=y+L/2;return `<path d="M${x} ${y}V${m-11}M${x} ${m+11}V${y+L}M${x} ${m+6}V${m-5}M${x-4} ${m-1}l4 -6 4 6"/><circle cx="${x}" cy="${m}" r="11"/>`+(l?`<text x="${x+15}" y="${m+4}">${l}</text>`:'')},
 vsrc:(x,y,l='v<tspan dy="3" font-size="9">in</tspan>')=>`<circle class="src" cx="${x}" cy="${y}" r="10"/><path class="src" d="M${x-6} ${y}q3 -7 6 0t6 0"/><text x="${x<50?x+14:x-34}" y="${x<50?y-13:y+4}">${l}</text>`,
 bat:(x,y,up=true)=>`<path d="M${x} ${y-12}V${y-3}M${x-(up?10:5)} ${y-3}h${up?20:10}M${x-(up?5:10)} ${y+3}h${up?10:20}M${x} ${y+3}V${y+12}"/><text x="${x+13}" y="${y+4}">${up?'V<tspan dy="3" font-size="9">B</tspan>':'V<tspan dy="3" font-size="9">B</tspan>'}</text>`,
 // MOS: x,y kanal ortası; flip yatay ayna. uç noktaları: g, top, bot
 mos:(x,y,p=false,f=false,l='')=>{const s=f?-1:1,X=v=>x+s*v;
  let d=`M${X(-26)} ${y}H${X(p?-13:-7)}M${X(-7)} ${y-15}V${y+15}M${X(0)} ${y-20}V${y+20}M${X(0)} ${y-13}H${X(18)}V${y-26}M${X(0)} ${y+13}H${X(18)}V${y+26}`;
  let g=`<path d="${d}"/>`+(p?`<circle cx="${X(-10)}" cy="${y}" r="3"/>`:'')+(p?`<path class="fil" d="M${X(10)} ${y-13}l-6 -4v8z"/>`:`<path class="fil" d="M${X(12)} ${y+13}l-6 -4v8z"/>`);
  return {s:g+(l?`<text x="${X(24)}" y="${y+4}"${f?' text-anchor="end"':''}>${l}</text>`:''),g:[X(-26),y],top:[X(18),y-26],bot:[X(18),y+26]}},
 bjt:(x,y,p=false,f=false,l='')=>{const s=f?-1:1,X=v=>x+s*v;
  let d=`M${X(-26)} ${y}H${X(0)}M${X(0)} ${y-14}V${y+14}M${X(0)} ${y-6}L${X(18)} ${y-16}V${y-26}M${X(0)} ${y+6}L${X(18)} ${y+16}V${y+26}`;
  const ar=p?`<path class="fil" d="M${X(4)} ${y-8}l7 -1 -3 6z"/>`:`<path class="fil" d="M${X(17)} ${y+16}l-8 -1 4 -6z"/>`;
  return {s:`<path d="${d}"/>`+ar+(l?`<text x="${X(24)}" y="${y+4}"${f?' text-anchor="end"':''}>${l}</text>`:''),g:[X(-26),y],top:[X(18),y-26],bot:[X(18),y+26]}},
 oa:(x,y,flip=false)=>{const a=flip?'+':'−',b=flip?'−':'+';return{s:`<path d="M${x} ${y-28}L${x} ${y+28}L${x+52} ${y}Z" class="oa"/><text x="${x+5}" y="${y-8}">${a}</text><text x="${x+5}" y="${y+18}">${b}</text>`,i1:[x,y-12],i2:[x,y+12],o:[x+52,y]}},
 box:(x,y,w,h,s,c='blk')=>`<rect class="${c}" x="${x}" y="${y}" width="${w}" height="${h}" rx="6"/><text class="bt" x="${x+w/2}" y="${y+h/2+5}" text-anchor="middle">${s}</text>`,
 ar:(x1,y1,x2,y2)=>`<path d="M${x1} ${y1}L${x2} ${y2}" marker-end="url(#anAh)"/>`,
 sum:(x,y)=>`<circle cx="${x}" cy="${y}" r="13"/><path d="M${x-6} ${y}h12M${x} ${y-6}v12"/>`,
 out:(x,y,l='v<tspan dy="3" font-size="9">out</tspan>')=>`<circle class="dot" cx="${x}" cy="${y}" r="3"/><text x="${x-6}" y="${y-9}">${l}</text>`};
const sub=s=>s.replace(/_(\w+)/g,'<tspan dy="3" font-size="9">$1</tspan><tspan dy="-3"></tspan>');
const draw=(id,h,s)=>{const e=$(id);e.setAttribute('viewBox',`0 0 300 ${h}`);e.innerHTML=s};

function schDiyot(typ){let s='';
 if(typ==='h'){s=Z.vsrc(40,120)+Z.w([40,110],[40,60],[90,60])+Z.di([90,60],[130,60],'D<tspan dy="3" font-size="9">1</tspan>')+Z.w([130,60],[250,60])+Z.dot(170,60)+Z.dot(220,60)
  +Z.cv(170,60,120,'C<tspan dy="3" font-size="9">1</tspan>')+Z.rv(220,60,120,'R<tspan dy="3" font-size="9">L</tspan>')+Z.w([40,130],[40,180],[220,180])+Z.gnd(130,180)+Z.out(250,60)}
 if(typ==='f'){s=Z.vsrc(30,110)+Z.w([30,100],[30,40],[130,40])+Z.w([30,120],[30,180],[130,180])
  +Z.di([130,40],[180,110])+Z.di([130,180],[180,110])+Z.di([80,110],[130,40])+Z.di([80,110],[130,180])+Z.dot(130,40)+Z.dot(130,180)
  +Z.w([180,110],[270,110])+Z.dot(220,110)+Z.cv(220,110,90,'C<tspan dy="3" font-size="9">1</tspan>')+Z.rv(262,110,90,'R<tspan dy="3" font-size="9">L</tspan>')
  +Z.w([80,110],[80,212],[262,212],[262,200])+Z.w([220,200],[220,212])+Z.gnd(170,212)+Z.out(280,110,'+')+Z.t(108,114,'×4','muted')}
 if(typ==='l'){s=Z.vsrc(30,120)+Z.w([30,110],[30,60],[50,60])+Z.rh(50,60,70,'R<tspan dy="3" font-size="9">1</tspan>')+Z.w([120,60],[260,60])+Z.dot(160,60)+Z.dot(220,60)
  +Z.di([160,60],[160,110])+Z.w([160,110],[160,128])+Z.bat(160,140)+Z.w([160,152],[160,190])
  +Z.di([220,110],[220,60])+Z.w([220,110],[220,128])+Z.bat(220,140,false)+Z.w([220,152],[220,190])+Z.w([30,130],[30,190],[220,190])+Z.gnd(120,190)+Z.out(262,60)}
 draw('#ySch',230,s)}

function schKaskod(m,ld){const T_=m?Z.mos:Z.bjt,x=150,M2=T_(x,166,false,false,m?'M<tspan dy="3" font-size="9">2</tspan>':'Q<tspan dy="3" font-size="9">2</tspan>'),M1=T_(x,222,false,false,m?'M<tspan dy="3" font-size="9">1</tspan>':'Q<tspan dy="3" font-size="9">1</tspan>');
 let s=Z.rail(120,200,14)+M2.s+M1.s+Z.w(M2.bot,M1.top)+Z.dot(168,194)+Z.t(176,198,'X','muted')+Z.w(M1.bot,[168,256])+Z.gnd(168,256)
  +Z.w(M2.g,[100,166])+Z.t(62,170,'V<tspan dy="3" font-size="9">b</tspan>')+Z.w(M1.g,[110,222])+Z.vsrc(100,222,'')+Z.t(54,226,'v<tspan dy="3" font-size="9">in</tspan>')+Z.w(M2.top,[168,128])+Z.dot(168,128)+Z.w([168,128],[230,128])+Z.out(230,128);
 if(ld==='i')s+=Z.isrc(168,14,114,'I<tspan dy="3" font-size="9">0</tspan>');
 if(ld==='s'){const P=T_(x,72,true,false,m?'M<tspan dy="3" font-size="9">3</tspan>':'Q<tspan dy="3" font-size="9">3</tspan>');s+=P.s+Z.w([168,14],P.top)+Z.w(P.bot,[168,128])+Z.w(P.g,[106,72])+Z.t(70,76,'V<tspan dy="3" font-size="9">b3</tspan>')}
 if(ld==='c'){const P1=T_(x,46,true,false,m?'M<tspan dy="3" font-size="9">4</tspan>':'Q<tspan dy="3" font-size="9">4</tspan>'),P2=T_(x,100,true,false,m?'M<tspan dy="3" font-size="9">3</tspan>':'Q<tspan dy="3" font-size="9">3</tspan>');
  s+=P1.s+P2.s+Z.w([168,14],P1.top)+Z.w(P1.bot,P2.top)+Z.w(P2.bot,[168,128])+Z.w(P1.g,[106,46])+Z.w(P2.g,[106,100])+Z.t(70,50,'V<tspan dy="3" font-size="9">b4</tspan>')+Z.t(70,104,'V<tspan dy="3" font-size="9">b3</tspan>')}
 draw('#kSch',275,s)}

function schAyna(cas){const L=l=>`M<tspan dy="3" font-size="9">${l}</tspan>`;let s='';
 const M1=Z.mos(110,170,false,true,L(1)),M2=Z.mos(190,170,false,false,L(2));
 s+=M1.s+M2.s+Z.w(M1.g,M2.g)+Z.w([150,170],[150,144],[92,144])+Z.dot(150,170)+Z.dot(92,144)+Z.w(M1.bot,[92,214],[208,214],M2.bot)+Z.gnd(150,214);
 if(!cas){s+=Z.rail(70,120,16)+Z.isrc(92,16,128,'I<tspan dy="3" font-size="9">REF</tspan>')+Z.w(M2.top,[208,60])+Z.out(208,60,'I<tspan dy="3" font-size="9">out</tspan>')}
 else{const M3=Z.mos(110,118,false,true,L(3)),M4=Z.mos(190,118,false,false,L(4));s+=M3.s+M4.s+Z.w(M3.g,M4.g)+Z.w([150,118],[150,92],[92,92])+Z.dot(150,118)+Z.dot(92,92)
  +Z.w(M3.bot,M1.top)+Z.w(M4.bot,M2.top)+Z.rail(70,120,16)+Z.isrc(92,16,76,'I<tspan dy="3" font-size="9">REF</tspan>')+Z.w(M4.top,[208,50])+Z.out(208,50,'I<tspan dy="3" font-size="9">out</tspan>')}
 draw('#mSch',235,s)}
function schCift(){const L=l=>`M<tspan dy="3" font-size="9">${l}</tspan>`;
 const M1=Z.mos(110,160,false,false,L(1)),M2=Z.mos(190,160,false,true,L(2)),M3=Z.mos(110,76,true,false,L(3)),M4=Z.mos(190,76,true,true,L(4));
 let s=M1.s+M2.s+M3.s+M4.s+Z.rail(110,190,22)+Z.w([128,22],M3.top)+Z.w([172,22],M4.top)+Z.w(M3.bot,M1.top)+Z.w(M4.bot,M2.top)
  +Z.w(M3.g,[84,40],[216,40],M4.g)+Z.w([84,76],[84,116],[128,116])+Z.dot(128,116)+Z.dot(172,116)+Z.w([172,116],[240,116])+Z.out(240,116)
  +Z.w(M1.bot,[128,186],[172,186],M2.bot)+Z.dot(150,186)+Z.isrc(150,186,50,'I<tspan dy="3" font-size="9">SS</tspan>')+Z.gnd(150,236)
  +Z.t(40,164,'v<tspan dy="3" font-size="9">in1</tspan>')+Z.t(226,164,'v<tspan dy="3" font-size="9">in2</tspan>');
 draw('#dSch',256,s)}

function schFrek(tp){const P='par',M=Z.mos(150,130,false,false,'M<tspan dy="3" font-size="9">1</tspan>');let s='';
 const Rs=(y,x2)=>Z.vsrc(30,y+40,'')+Z.w([30,y+30],[30,y],[40,y])+Z.rh(40,y,60,'R<tspan dy="3" font-size="9">sig</tspan>')+Z.w([100,y],[x2,y])+Z.w([30,y+50],[30,200]);
 if(tp==='cs'){s=Z.rail(150,200,14)+Z.rv(168,14,56,'R<tspan dy="3" font-size="9">D</tspan>')+M.s+Z.w([168,70],M.top)+Z.w(M.bot,[168,200])+Rs(130,124)+Z.dot(112,130)
  +Z.cv(112,130,70,'C<tspan dy="3" font-size="9">GS</tspan>',P)+Z.w([112,130],[112,110])+Z.cv(112,84,26,'',P)+Z.t(70,100,'C<tspan dy="3" font-size="9">GD</tspan>','par')+Z.w([112,84],[240,84])+Z.dot(168,84)+Z.dot(215,84)
  +Z.cv(215,84,116,'C<tspan dy="3" font-size="9">DB</tspan>+C<tspan dy="3" font-size="9">L</tspan>',P)+Z.w([30,200],[215,200])+Z.gnd(120,200)+Z.out(240,84)}
 if(tp==='cg'){const G=Z.mos(150,104,false,false,'M<tspan dy="3" font-size="9">1</tspan>');s=Z.rail(150,200,14)+Z.rv(168,14,40,'R<tspan dy="3" font-size="9">D</tspan>')+G.s+Z.w([168,54],G.top)+Z.w(G.g,[112,104],[112,118])+Z.gnd(112,118)
  +Z.w(G.bot,[168,150])+Rs(150,168)+Z.dot(140,150)+Z.cv(140,150,50,'C<tspan dy="3" font-size="9">GS</tspan>',P)+Z.dot(168,64)+Z.w([168,64],[240,64])+Z.dot(215,64)+Z.cv(215,64,136,'C<tspan dy="3" font-size="9">GD</tspan>+C<tspan dy="3" font-size="9">DB</tspan>',P)
  +Z.w([30,200],[215,200])+Z.gnd(100,200)+Z.out(240,64)}
 if(tp==='sf'){const F=Z.mos(150,96,false,false,'M<tspan dy="3" font-size="9">1</tspan>');s=Z.rail(150,200,24)+F.s+Z.w([168,24],F.top)+Rs(96,124)+Z.dot(112,96)+Z.cv(112,40,56,'C<tspan dy="3" font-size="9">GD</tspan>',P)+Z.w([112,40],[112,24],[150,24])
  +Z.w(F.bot,[168,140])+Z.dot(168,140)+Z.w([112,96],[112,112])+Z.cv(112,112,28,'',P)+Z.t(66,130,'C<tspan dy="3" font-size="9">GS</tspan>','par')+Z.w([112,140],[240,140])+Z.dot(210,140)+Z.rv(168,140,60,'R<tspan dy="3" font-size="9">L</tspan>')
  +Z.cv(210,140,60,'C<tspan dy="3" font-size="9">L</tspan>',P)+Z.w([30,200],[210,200])+Z.gnd(120,200)+Z.out(240,140)}
 if(tp==='cas'){const A=Z.mos(150,170,false,false,'M<tspan dy="3" font-size="9">1</tspan>'),B=Z.mos(150,100,false,false,'M<tspan dy="3" font-size="9">2</tspan>');
  s=Z.rail(150,200,14)+Z.rv(168,14,38,'R<tspan dy="3" font-size="9">D</tspan>')+B.s+A.s+Z.w([168,52],B.top)+Z.w(B.bot,A.top)+Z.w(A.bot,[168,214])+Z.w(B.g,[112,100])+Z.t(84,104,'V<tspan dy="3" font-size="9">b</tspan>')
  +Rs(170,124)+Z.dot(112,170)+Z.cv(112,170,44,'',P)+Z.w([112,170],[112,150])+Z.cv(112,136,14,'',P)+Z.w([112,136],[168,136])+Z.dot(168,136)+Z.t(118,128,'C<tspan dy="3" font-size="9">GD1</tspan>','par')+Z.t(66,196,'C<tspan dy="3" font-size="9">GS1</tspan>','par')
  +Z.w([168,136],[205,136])+Z.cv(205,136,78,'C<tspan dy="3" font-size="9">X</tspan>',P)+Z.dot(168,60)+Z.w([168,60],[250,60])+Z.dot(228,60)+Z.cv(228,60,154,'C<tspan dy="3" font-size="9">out</tspan>',P)
  +Z.w([30,214],[228,214])+Z.w([30,210],[30,214])+Z.gnd(130,214)+Z.out(250,60)+Z.t(176,132,'X','muted')}
 draw('#fSch',235,s)}

const GBQ={vv:['v','v',T2('gerilim','voltage'),T2('gerilim (seri)','voltage (series)')],vi:['i','v',T2('gerilim','voltage'),T2('akım (paralel)','current (shunt)')],iv:['v','i',T2('akım','current'),T2('gerilim (seri)','voltage (series)')],ii:['i','i',T2('akım','current'),T2('akım (paralel)','current (shunt)')]};
function T2(a,b){return[a,b]}
function schGb(tp,A0,B,Acl){const q=GBQ[tp],tx=a=>T(a[0],a[1]);
 const s=Z.ar(8,80,46,80)+Z.t(8,70,q[0]+'<tspan dy="3" font-size="9">in</tspan>')+Z.sum(60,80)+Z.ar(73,80,104,80)+Z.box(104,58,76,44,'A<tspan dy="3" font-size="9">0</tspan>')+Z.w([180,80],[228,80])+Z.dot(212,80)+Z.ar(228,80,284,80)+Z.t(250,70,q[1]+'<tspan dy="3" font-size="9">out</tspan>')
  +Z.w([212,80],[212,160])+Z.ar(212,160,172,160)+Z.box(112,140,60,40,'β')+Z.w([112,160],[60,160])+Z.ar(60,160,60,94)+Z.t(64,112,'−','bt')
  +Z.t(8,214,T('algılama: ','sense: ')+tx(q[2]),'muted')+Z.t(8,230,T('geri dönüş: ','return: ')+tx(q[3]),'muted')
  +Z.t(112,36,'A<tspan dy="3" font-size="9">0</tspan><tspan dy="-3"> = '+fx(A0,0)+'</tspan>','muted')+Z.t(120,200,'β = '+fx(B,4),'muted')+Z.t(200,112,'A<tspan dy="3" font-size="9">cl</tspan><tspan dy="-3"> = '+fx(Acl,3)+'</tspan>','muted');
 draw('#gSch',240,s)}

function schKar(roots,ol,stable){const W=300,H=240,cx=200,cy=120;let mx=Math.max(1.2,...roots.map(z=>Math.max(Math.abs(z[0]),Math.abs(z[1]))),...ol.map(Math.abs));mx=Math.min(mx,60);const k=105/mx;
 const X=v=>cx+Math.max(-190,Math.min(95,v*k)),Y=v=>cy-Math.max(-110,Math.min(110,v*k));
 let s=`<path class="axis" d="M10 ${cy}H290M${cx} 10V230"/>`+Z.t(276,cy-6,'σ','muted')+Z.t(cx+6,20,'jω','muted')+`<path class="unit" d="M${cx} ${cy-k}A${k} ${k} 0 0 0 ${cx} ${cy+k}"/>`+Z.t(cx-k-2,cy+16,'−ω<tspan dy="3" font-size="9">u</tspan>','muted');
 for(const p of ol)s+=`<path class="olp" d="M${X(p)-5} ${cy-5}l10 10M${X(p)+5} ${cy-5}l-10 10"/>`;
 for(const z of roots){const x=X(z[0]),y=Y(z[1]);s+=`<path class="${z[0]<0?'clp':'clpb'}" d="M${x-7} ${y-7}l14 14M${x+7} ${y-7}l-14 14"/>`}
 s+=Z.t(10,20,T('kapalı çevrim kutupları (s/ω<tspan dy="3" font-size="9">u</tspan><tspan dy="-3">)</tspan>','closed-loop poles (s/ω<tspan dy="3" font-size="9">u</tspan><tspan dy="-3">)</tspan>'),'muted')+Z.t(10,228,T('gri: açık çevrim kutupları','grey: open-loop poles'),'muted');
 draw('#sSch',H,s)}

function schOpu(typ){const O=Z.oa(130,110,typ==='n');let s=O.s+Z.w(O.o,[250,110])+Z.dot(220,110)+Z.out(250,110);
 if(typ==='n'){s+=Z.vsrc(40,98)+Z.w([50,98],O.i1)+Z.w(O.i2,[100,122],[100,170])+Z.dot(100,170)+Z.rh(100,170,90,'R<tspan dy="3" font-size="9">2</tspan>')+Z.w([190,170],[220,170],[220,110])+Z.rv(100,170,50,'R<tspan dy="3" font-size="9">1</tspan>')+Z.gnd(100,220)}
 else{s+=Z.vsrc(20,130)+Z.w([20,120],[20,98],[30,98])+Z.rh(30,98,60,'R<tspan dy="3" font-size="9">1</tspan>')+Z.w([90,98],O.i1)+Z.dot(104,98)+Z.w(O.i2,[110,122],[110,150])+Z.gnd(110,150)+Z.w([20,140],[20,150])+Z.gnd(20,150)+Z.w([104,98],[104,50]);
  if(typ==='i')s+=Z.rh(104,50,116,'R<tspan dy="3" font-size="9">2</tspan>')+Z.w([220,50],[220,110]);
  else s+=Z.ch(104,50,116,'C')+Z.w([220,50],[220,110])+Z.dot(104,50)+Z.dot(220,50)+Z.w([104,50],[104,18])+Z.rh(104,18,116,'R<tspan dy="3" font-size="9">F</tspan>',P('#uR2',0)>0?'':'dash')+Z.w([220,18],[220,50])}
 draw('#uSch',230,s)}

function schOpamp(rz){const L=l=>`M<tspan dy="3" font-size="9">${l}</tspan>`;
 const M3=Z.mos(50,62,true,false,L(3)),M4=Z.mos(150,62,true,true,L(4)),M1=Z.mos(50,140,false,false,L(1)),M2=Z.mos(150,140,false,true,L(2)),M6=Z.mos(244,100,true,false,L(6));
 let s=Z.rail(68,262,16)+M3.s+M4.s+M1.s+M2.s+M6.s+Z.w([68,16],M3.top)+Z.w([132,16],M4.top)+Z.w([262,16],M6.top)+Z.w(M3.bot,M1.top)+Z.w(M4.bot,M2.top)
  +Z.w(M3.g,[24,36],[176,36],M4.g)+Z.w([24,62],[24,100],[68,100])+Z.dot(68,100)+Z.w([132,100],M6.g)+Z.dot(132,100)+Z.dot(196,100)
  +Z.w(M1.bot,[68,166],[132,166],M2.bot)+Z.dot(100,166)+Z.isrc(100,166,56,'I<tspan dy="3" font-size="9">5</tspan>')+Z.gnd(100,222)
  +Z.w(M6.bot,[262,160])+Z.dot(262,160)+Z.isrc(262,160,60,'')+Z.t(236,196,'I<tspan dy="3" font-size="9">6</tspan>')+Z.gnd(262,220)+Z.w([262,160],[292,160])+Z.out(288,160,'')+Z.t(270,180,'v<tspan dy="3" font-size="9">out</tspan>')
  +(rz?Z.rv(196,100,44,'R<tspan dy="3" font-size="9">z</tspan>'):Z.w([196,100],[196,144]))+Z.ch(196,144,66,'C<tspan dy="3" font-size="9">c</tspan>')+Z.dot(262,144)
  +Z.t(2,144,'v<tspan dy="3" font-size="9">in−</tspan>')+Z.t(160,178,'v<tspan dy="3" font-size="9">in+</tspan>')+Z.t(136,94,'1','muted');
 draw('#oSch',240,s)}

const all=()=>{$$('option[data-tr]').forEach(o=>o.textContent=T(o.dataset.tr,o.dataset.en));diyot();tek();kaskod();ayna();cift();frek();opuyg();gb();kar();opamp()};document.addEventListener('langchange',all);all();
"""

CSS = """
/* analog tezgahı */
.tool h3{font:700 18px/1.3 var(--display);margin:22px 0 4px}
.an-grid{display:grid;grid-template-columns:300px minmax(0,1fr);gap:22px;align-items:start;margin-top:10px}
@media(max-width:760px){.an-grid{grid-template-columns:minmax(0,1fr)}.an-sch{max-width:300px}}
.an-sch svg{width:100%;display:block;color:var(--ink);background:var(--zone);border-radius:12px}
.an-sch path,.an-sch line{fill:none;stroke:currentColor;stroke-width:1.6}
.an-sch .ring{fill:none;stroke:currentColor;stroke-opacity:.35}
.an-sch .src{fill:none;stroke:var(--hot);stroke-width:1.6}.an-sch .dot{fill:var(--cob)}
.an-sch text{font:12px var(--mono);fill:currentColor}
.an-sch circle{fill:none;stroke:currentColor;stroke-width:1.6}.an-sch circle.dot{fill:var(--cob);stroke:none}.an-sch path.fil{fill:currentColor;stroke:none}
.an-sch .par{stroke:var(--hot)}.an-sch text.par{fill:var(--hot);stroke:none}.an-sch .blk{fill:none;stroke:var(--cob);stroke-width:1.8}.an-sch .bt{font:600 16px var(--display)}
.an-sch .dash{stroke-dasharray:4 4;opacity:.45}.an-sch .axis{stroke:currentColor;stroke-opacity:.35}.an-sch .unit{fill:none;stroke:var(--cob);stroke-dasharray:3 4;stroke-opacity:.6}
.an-sch .olp{stroke:currentColor;stroke-opacity:.45;stroke-width:2}.an-sch .clp{stroke:var(--cob);stroke-width:3}.an-sch .clpb{stroke:var(--hot);stroke-width:3}.an-sch text.muted{fill:var(--muted)}
.ahm{fill:var(--ink)}.an-sch .oa{fill:none}.an-sch .ttl{font:700 15px var(--display);fill:var(--cob)}.an-sch .cap{font:12px var(--sans);fill:var(--muted)}
#tek[data-dev=mos] .bj,#tek[data-dev=bjt] .mo,#kaskod[data-dev=mos] .bj,#kaskod[data-dev=bjt] .mo{display:none}
#diyot[data-typ=l] .ry,#diyot:not([data-typ=l]) .ly,#opuyg:not([data-typ=g]) .gy{display:none}
#tek[data-top=sf] .nsf{display:none}
.an-fig{margin:12px 0}
.an-fig svg{width:100%;display:block;color:var(--ink);background:var(--panel);border:1px solid var(--line);border-radius:14px}
.an-fig text{font:11.5px var(--mono);fill:currentColor}.an-fig text.t2{fill:var(--hot)}.an-fig text.vl{fill:var(--muted)}
.an-fig .bgp{fill:none}.an-fig .lgb{fill:var(--panel);fill-opacity:.88;stroke:var(--line)}.an-fig .gl{stroke:currentColor;stroke-opacity:.12}
.an-fig path{fill:none;stroke-width:2.2;stroke-linejoin:round}
.an-fig .s1{stroke:var(--cob)}.an-fig .s1d{stroke:var(--cob);stroke-dasharray:6 5;stroke-width:1.8;opacity:.75}.an-fig .s2{stroke:var(--hot)}
.an-fig line.s1,.an-fig line.s1d,.an-fig line.s2{stroke-width:2.4}
.an-fig .vm{stroke:var(--muted);stroke-dasharray:3 4}.an-fig .vz{stroke:var(--hot);stroke-dasharray:3 4;stroke-opacity:.7}
.an-fig .ref{stroke:currentColor;stroke-opacity:.45}.an-fig .ref2{stroke:var(--hot);stroke-opacity:.35}
.an-two{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:14px}
@media(max-width:860px){.an-two{grid-template-columns:minmax(0,1fr)}}
.kv i{font:500 12px var(--mono);color:var(--muted);font-style:normal}
.fields label.wide2{grid-column:span 2}
@media(max-width:520px){.fields label.wide2{grid-column:1/-1}}
ol.steps{margin:14px 0;padding-left:22px;display:grid;gap:6px}
ol.steps li{display:grid;grid-template-columns:minmax(150px,1fr) minmax(0,1.6fr) minmax(110px,auto);gap:10px;align-items:baseline;padding:6px 0;border-top:1px solid var(--line)}
ol.steps li span{font-weight:600}ol.steps li code{font:13px var(--mono);color:var(--ink2);background:none}ol.steps li b{font:600 14px var(--mono);color:var(--cob);text-align:right}
@media(max-width:700px){ol.steps li{grid-template-columns:minmax(0,1fr)}ol.steps li b{text-align:left}}
"""
