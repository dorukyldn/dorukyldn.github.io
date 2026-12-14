"""Etkileşimli araç sayfaları: RF hesap makinesi, Smith abağı, faz dizisi oyun alanı.

Her fonksiyon sayfa gövdesini (HTML + JS) döndürür; build.py page() ile yazar.
Formüller: Pozar, Microwave Engineering (mikroşerit, L-ağı, Friis); Wen/Ghione-Naldi (topraklı CPW, eliptik integral).
"""

COMMON_JS = r"""
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const EN=()=>document.documentElement.dataset.lang==='en';
const T=(tr,en)=>EN()?en:tr;
const num=id=>{const v=parseFloat(String($(id).value).replace(',','.'));return isFinite(v)?v:NaN};
const fx=(v,d=2)=>!isFinite(v)?'—':(Math.abs(v)>=1e4||(Math.abs(v)<1e-3&&v!==0))?v.toExponential(2):v.toFixed(d);
const db10=x=>10*Math.log10(x),lin=d=>Math.pow(10,d/10);
"""


def head(t, b, kicker, h_tr, h_en, p_tr, p_en):
    return f"""<div class="page-head"><p class="kicker">{kicker}</p><h1 class="page-title">{t(h_tr, h_en)}</h1>
{b("p", p_tr, p_en, 'class="intro"')}</div>"""


# ====================================================================== RF hesap makinesi
def hesap(t, b):
    body = head(t, b, t("Araçlar · Hesap", "Tools · Calculator"), "RF hesap <em>makinesi</em>", "RF <em>calculator</em>",
                "İletim hattı boyutlandırma, uyumsuzluk, güç birimleri ve kaskad bütçe. Sonuçlar kapalı biçimli formüllerdir; kritik hatlar EM benzetimiyle doğrulanmalıdır.",
                "Transmission-line sizing, mismatch, power units and cascade budgets. Results come from closed-form formulas; critical lines should be verified with EM simulation.")
    body += f"""
<nav class="jump" style="margin-top:26px"><a href="#hat">{t("İletim hattı", "Transmission line")}</a><a href="#vswr">VSWR · RL · Γ</a><a href="#guc">{t("Güç birimleri", "Power units")}</a><a href="#kaskad">{t("Kaskad bütçe", "Cascade budget")}</a></nav>

<section class="tool" id="hat">
<h2>{t("İletim hattı genişliği", "Transmission-line width")}</h2>
<div class="seg" id="lineType"><button data-v="ms" aria-pressed="true">{t("Mikroşerit", "Microstrip")}</button><button data-v="gcpw" aria-pressed="false">{t("Topraklı CPW", "Grounded CPW")}</button></div>
<div class="fields">
<label><span>Z<sub>0</sub> (Ω)</span><input id="lZ" value="50" inputmode="decimal"></label>
<label><span>ε<sub>r</sub></span><input id="lEr" value="3.48" inputmode="decimal"></label>
<label><span>h (mm)</span><input id="lH" value="0.508" inputmode="decimal"></label>
<label class="gc"><span>{t("Boşluk", "Gap")} S (mm)</span><input id="lS" value="0.20" inputmode="decimal"></label>
<label><span>f (GHz)</span><input id="lF" value="10" inputmode="decimal"></label>
</div>
<div class="out" id="lOut"></div>
<p class="note">{t("Mikroşerit: Hammerstad–Wheeler kapalı ifadeleri (sıfır iletken kalınlığı, dispersiyon yok), genişlik analiz ifadesinin ikiye bölmeyle tersinden bulunur. Topraklı CPW: eliptik integralli kuasi-statik model, üst toprakların geniş olduğu varsayılır. Örnek değerler: RO4350B, 0.508 mm.",
"Microstrip: Hammerstad–Wheeler closed forms (zero conductor thickness, no dispersion); width is found by bisection on the analysis formula. Grounded CPW: quasi-static elliptic-integral model, assuming wide top grounds. Defaults: RO4350B, 0.508 mm.")}</p>
</section>

<section class="tool" id="vswr">
<h2>VSWR · {t("dönüş kaybı", "return loss")} · |Γ|</h2>
<p class="note">{t("Herhangi bir kutuya yaz, diğerleri güncellenir.", "Type in any box; the others update.")}</p>
<div class="fields">
<label><span>VSWR</span><input id="vV" value="1.5" inputmode="decimal"></label>
<label><span>RL (dB)</span><input id="vR" inputmode="decimal"></label>
<label><span>|Γ|</span><input id="vG" inputmode="decimal"></label>
<label><span>S11 (dB)</span><input id="vS" inputmode="decimal"></label>
</div>
<div class="out" id="vOut"></div>
</section>

<section class="tool" id="guc">
<h2>{t("Güç birimleri", "Power units")}</h2>
<div class="fields">
<label><span>dBm</span><input id="pD" value="30" inputmode="decimal"></label>
<label><span>W</span><input id="pW" inputmode="decimal"></label>
<label><span>dBW</span><input id="pB" inputmode="decimal"></label>
<label><span>V<sub>rms</sub> @ R</span><input id="pV" inputmode="decimal"></label>
<label><span>R (Ω)</span><input id="pR" value="50" inputmode="decimal"></label>
</div>
<div class="out" id="pOut"></div>
</section>

<section class="tool" id="kaskad">
<h2>{t("Kaskad bütçe", "Cascade budget")}</h2>
<p class="note">{t("Pasif kayıplı eleman için G = −kayıp, NF = kayıp yaz, OIP3'ü boş bırak (∞). Friis ve kaskad IP3 (eş fazlı, kötü durum).", "For a lossy passive enter G = −loss, NF = loss and leave OIP3 empty (∞). Friis and cascaded IP3 (in-phase, worst case).")}</p>
<div class="scroll"><table class="casc"><thead><tr><th>#</th><th>{t("Kat", "Stage")}</th><th>G (dB)</th><th>NF (dB)</th><th>OIP3 (dBm)</th><th>{t("Top. G", "Cum. G")}</th><th>{t("Top. NF", "Cum. NF")}</th><th>{t("Top. IIP3", "Cum. IIP3")}</th><th></th></tr></thead><tbody id="cBody"></tbody></table></div>
<div class="row"><button class="btn ghost sm" id="cAdd">+ {t("Kat ekle", "Add stage")}</button><button class="btn ghost sm" id="cReset">{t("Örneğe dön", "Reset example")}</button></div>
<div class="out" id="cOut"></div>
</section>
"""
    js = r"""<script>{""" + COMMON_JS + r"""
/* ---- eliptik integral K(k), AGM ile ---- */
const K=k=>{let a=1,b=Math.sqrt(1-k*k);for(let i=0;i<30;i++){const an=(a+b)/2;b=Math.sqrt(a*b);a=an}return Math.PI/(2*a)};
function msZ(w,h,er){const u=w/h,ee=(er+1)/2+(er-1)/2/Math.sqrt(1+12/u);
 const z=u<=1?60/Math.sqrt(ee)*Math.log(8/u+u/4):120*Math.PI/(Math.sqrt(ee)*(u+1.393+0.667*Math.log(u+1.444)));return[z,ee]}
function gcpwZ(w,s,h,er){const k=w/(w+2*s),kp=Math.sqrt(1-k*k),k3=Math.tanh(Math.PI*w/(4*h))/Math.tanh(Math.PI*(w+2*s)/(4*h)),k3p=Math.sqrt(1-k3*k3);
 const q=K(kp)*K(k3)/(K(k)*K(k3p)),ee=(1+er*q)/(1+q),z=60*Math.PI/Math.sqrt(ee)/(K(k)/K(kp)+K(k3)/K(k3p));return[z,ee]}
function solve(f,Z){let lo=1e-4,hi=50;for(let i=0;i<80;i++){const m=Math.sqrt(lo*hi);if(f(m)[0]>Z)lo=m;else hi=m}return Math.sqrt(lo*hi)}
let lt='ms';
function line(){const Z=num('#lZ'),er=num('#lEr'),h=num('#lH'),S=num('#lS'),f=num('#lF');const o=$('#lOut');
 $$('.gc').forEach(x=>x.hidden=lt!=='gcpw');
 if(![Z,er,h,f].every(v=>v>0)||(lt==='gcpw'&&!(S>0))){o.innerHTML='<p class="warn">'+T('Pozitif değerler gir.','Enter positive values.')+'</p>';return}
 const fn=lt==='ms'?(w=>msZ(w,h,er)):(w=>gcpwZ(w,S,h,er));const w=solve(fn,Z),ee=fn(w)[1];
 const lg=299.792458/(f*Math.sqrt(ee));
 o.innerHTML=`<div class="kv"><span>${T('Genişlik','Width')} W</span><b>${fx(w,3)} mm</b></div><div class="kv"><span>W/h</span><b>${fx(w/h,3)}</b></div>
 <div class="kv"><span>ε<sub>eff</sub></span><b>${fx(ee,3)}</b></div><div class="kv"><span>λ<sub>g</sub> @ ${fx(f,2)} GHz</span><b>${fx(lg,3)} mm</b></div>
 <div class="kv"><span>λ<sub>g</sub>/4</span><b>${fx(lg/4,3)} mm</b></div><div class="kv"><span>${T('Faz hızı','Phase velocity')}</span><b>${fx(1/Math.sqrt(ee),3)} c</b></div>`}
$$('#lineType button').forEach(x=>x.onclick=()=>{lt=x.dataset.v;$$('#lineType button').forEach(y=>y.setAttribute('aria-pressed',y===x));line()});
['#lZ','#lEr','#lH','#lS','#lF'].forEach(i=>$(i).addEventListener('input',line));

/* ---- VSWR ---- */
function vfrom(src){let g;const v=num('#'+src);
 if(src==='vV')g=(v-1)/(v+1);else if(src==='vR')g=Math.pow(10,-v/20);else if(src==='vG')g=v;else g=Math.pow(10,v/20);
 const o=$('#vOut');if(!(g>=0&&g<1)){o.innerHTML='<p class="warn">'+T('Geçerli aralık: 0 ≤ |Γ| < 1, VSWR ≥ 1.','Valid range: 0 ≤ |Γ| < 1, VSWR ≥ 1.')+'</p>';return}
 const set=(id,val)=>{if(id!==src)$('#'+id).value=val};
 set('vV',fx((1+g)/(1-g),3));set('vR',g>0?fx(-20*Math.log10(g),2):'∞');set('vG',fx(g,4));set('vS',g>0?fx(20*Math.log10(g),2):'−∞');
 const ml=-10*Math.log10(1-g*g);
 o.innerHTML=`<div class="kv"><span>${T('Uyumsuzluk kaybı','Mismatch loss')}</span><b>${fx(ml,3)} dB</b></div><div class="kv"><span>${T('Yansıyan güç','Reflected power')}</span><b>${fx(100*g*g,2)} %</b></div><div class="kv"><span>${T('İletilen güç','Transmitted power')}</span><b>${fx(100*(1-g*g),2)} %</b></div>`}
['vV','vR','vG','vS'].forEach(i=>$('#'+i).addEventListener('input',()=>vfrom(i)));

/* ---- güç ---- */
function pfrom(src){const R=num('#pR');let P;const v=num('#'+src);
 if(src==='pD')P=1e-3*Math.pow(10,v/10);else if(src==='pW')P=v;else if(src==='pB')P=Math.pow(10,v/10);else if(src==='pV')P=v*v/R;else P=1e-3*Math.pow(10,num('#pD')/10);
 const o=$('#pOut');if(!(P>0&&R>0)){o.innerHTML='<p class="warn">'+T('Pozitif güç ve direnç gir.','Enter positive power and resistance.')+'</p>';return}
 const set=(id,val)=>{if(id!==src)$('#'+id).value=val};
 set('pD',fx(10*Math.log10(P*1e3),2));set('pW',fx(P,P<1?6:3));set('pB',fx(10*Math.log10(P),2));set('pV',fx(Math.sqrt(P*R),4));
 const vp=Math.sqrt(2*P*R);o.innerHTML=`<div class="kv"><span>${T('V<sub>tepe</sub>','V<sub>peak</sub>')}</span><b>${fx(vp,4)} V</b></div><div class="kv"><span>${T('V<sub>tepe-tepe</sub>','V<sub>pp</sub>')}</span><b>${fx(2*vp,4)} V</b></div><div class="kv"><span>I<sub>rms</sub></span><b>${fx(Math.sqrt(P/R)*1e3,3)} mA</b></div>`}
['pD','pW','pB','pV','pR'].forEach(i=>$('#'+i).addEventListener('input',()=>pfrom(i)));

/* ---- kaskad ---- */
const EX=[["LNA",18,1.2,30],["Filtre / Filter",-2,2,""],["Mikser / Mixer",-7,8,20],["IF amp",20,4,35]];
let rows=EX.map(r=>r.slice());
function crender(){const tb=$('#cBody');tb.innerHTML=rows.map((r,i)=>`<tr><td>${i+1}</td><td><input data-i="${i}" data-c="0" value="${r[0]}"></td><td><input data-i="${i}" data-c="1" value="${r[1]}" inputmode="decimal"></td><td><input data-i="${i}" data-c="2" value="${r[2]}" inputmode="decimal"></td><td><input data-i="${i}" data-c="3" value="${r[3]}" inputmode="decimal" placeholder="∞"></td><td class="c" data-o="g${i}"></td><td class="c" data-o="n${i}"></td><td class="c" data-o="p${i}"></td><td><button class="x" data-del="${i}" aria-label="sil">×</button></td></tr>`).join('');
 tb.querySelectorAll('input').forEach(x=>x.addEventListener('input',()=>{rows[x.dataset.i][x.dataset.c]=x.value;ccalc()}));
 tb.querySelectorAll('[data-del]').forEach(x=>x.onclick=()=>{rows.splice(+x.dataset.del,1);crender()});ccalc()}
function ccalc(){let G=1,F=1,inv=0,ok=true;
 rows.forEach((r,i)=>{const g=parseFloat(String(r[1]).replace(',','.')),n=parseFloat(String(r[2]).replace(',','.')),o=parseFloat(String(r[3]).replace(',','.'));
  if(!isFinite(g)||!isFinite(n)){ok=false;return}
  F+= (lin(n)-1)/G; if(isFinite(o)){const iip=lin(o-g);inv+=G/iip}
  G*=lin(g);
  document.querySelector(`[data-o=g${i}]`).textContent=fx(db10(G),1);document.querySelector(`[data-o=n${i}]`).textContent=fx(db10(F),2);
  document.querySelector(`[data-o=p${i}]`).textContent=inv>0?fx(db10(1/inv),1):'∞'});
 const o=$('#cOut');if(!ok||!rows.length){o.innerHTML='<p class="warn">'+T('Her katta G ve NF gerekli.','Each stage needs G and NF.')+'</p>';return}
 const iip=inv>0?db10(1/inv):Infinity;
 o.innerHTML=`<div class="kv"><span>${T('Toplam kazanç','Total gain')}</span><b>${fx(db10(G),2)} dB</b></div><div class="kv"><span>${T('Toplam NF','Total NF')}</span><b>${fx(db10(F),2)} dB</b></div><div class="kv"><span>T<sub>e</sub></span><b>${fx(290*(F-1),1)} K</b></div><div class="kv"><span>IIP3</span><b>${isFinite(iip)?fx(iip,2)+' dBm':'∞'}</b></div><div class="kv"><span>OIP3</span><b>${isFinite(iip)?fx(iip+db10(G),2)+' dBm':'∞'}</b></div>`}
$('#cAdd').onclick=()=>{rows.push(["",10,3,""]);crender()};$('#cReset').onclick=()=>{rows=EX.map(r=>r.slice());crender()};
function all(){line();vfrom('vV');pfrom('pD');crender()}
document.addEventListener('langchange',all);all();
}</script>"""
    return body + js


# ====================================================================== Smith abağı
def smith(t, b):
    body = head(t, b, t("Araçlar · Smith", "Tools · Smith"), "Canlı Smith <em>abağı</em>", "Live Smith <em>chart</em>",
                "Yük noktasını abak üzerinde sürükle ya da empedansı yaz. Yansıma, VSWR ve iki L-ağı eşleme çözümü eleman değerleriyle birlikte anında hesaplanır; eşleme yolu abağa çizilir.",
                "Drag the load point on the chart or type the impedance. Reflection, VSWR and both L-network matching solutions with component values update instantly, and the matching path is drawn on the chart.")
    body += f"""
<div class="smith-wrap">
<div class="smith-fig"><svg id="sm" viewBox="-1.12 -1.12 2.24 2.24" role="img" aria-label="Smith abağı / Smith chart"></svg>
<p class="note">{t("Noktayı sürükle. Üst yarı endüktif, alt yarı kapasitif.", "Drag the point. Upper half inductive, lower half capacitive.")}</p></div>
<div>
<div class="fields">
<label><span>R<sub>L</sub> (Ω)</span><input id="sR" value="100" inputmode="decimal"></label>
<label><span>X<sub>L</sub> (Ω)</span><input id="sX" value="50" inputmode="decimal"></label>
<label><span>Z<sub>0</sub> (Ω)</span><input id="sZ" value="50" inputmode="decimal"></label>
<label><span>f (GHz)</span><input id="sF" value="2.4" inputmode="decimal"></label>
</div>
<div class="out" id="sOut"></div>
<div class="seg" id="sSol"><button data-v="0" aria-pressed="true">{t("Çözüm 1", "Solution 1")}</button><button data-v="1" aria-pressed="false">{t("Çözüm 2", "Solution 2")}</button></div>
<div class="out" id="sNet"></div>
<p class="note">{t("L-ağı: Pozar, Microwave Engineering, 5.1. r<sub>L</sub> > 1 ise yüke paralel eleman yakın, değilse seri eleman yakın. Kayıpsız ideal elemanlar.", "L-network: Pozar, Microwave Engineering, 5.1. If r<sub>L</sub> > 1 the shunt element sits next to the load, otherwise the series element. Ideal lossless elements.")}</p>
</div></div>"""
    js = r"""<script>{""" + COMMON_JS + r"""
const svg=$('#sm'),NS='http://www.w3.org/2000/svg';
const el=(tag,a,p=svg)=>{const e=document.createElementNS(NS,tag);for(const k in a)e.setAttribute(k,a[k]);p.appendChild(e);return e};
const C=(re,im)=>({re,im}),add=(a,b)=>C(a.re+b.re,a.im+b.im),sub=(a,b)=>C(a.re-b.re,a.im-b.im),
 mul=(a,b)=>C(a.re*b.re-a.im*b.im,a.re*b.im+a.im*b.re),div=(a,b)=>{const d=b.re*b.re+b.im*b.im;return C((a.re*b.re+a.im*b.im)/d,(a.im*b.re-a.re*b.im)/d)};
const G=z=>div(sub(z,C(1,0)),add(z,C(1,0))),Zg=g=>div(add(C(1,0),g),sub(C(1,0),g));
/* ızgara */
const grid=el('g',{class:'sg'});
el('clipPath',{id:'uc'},grid);el('circle',{cx:0,cy:0,r:1},grid.lastChild);
const gc=el('g',{'clip-path':'url(#uc)'},grid);
el('circle',{cx:0,cy:0,r:1,class:'o'},grid);
for(const r of [0.2,0.5,1,2,5])el('circle',{cx:r/(1+r),cy:0,r:1/(1+r)},gc);
for(const x of [0.2,0.5,1,2,5])for(const s of [1,-1])el('circle',{cx:1,cy:-s/x,r:1/x},gc);
el('line',{x1:-1,y1:0,x2:1,y2:0},gc);
for(const r of [0.2,0.5,1,2,5])el('text',{x:(r-1)/(r+1)+0.01,y:-0.015,class:'sl'},grid).textContent=r;
const path=el('g',{});const dot=el('circle',{r:0.04,class:'pt'});el('circle',{cx:0,cy:0,r:0.018,class:'ctr'});
let drag=false;
function toG(ev){const p=svg.createSVGPoint();p.x=ev.clientX;p.y=ev.clientY;const q=p.matrixTransform(svg.getScreenCTM().inverse());let g=C(q.x,-q.y);const m=Math.hypot(g.re,g.im);if(m>0.985)g=C(g.re*0.985/m,g.im*0.985/m);return g}
function fromG(g){const Z0=num('#sZ'),z=Zg(g);$('#sR').value=fx(z.re*Z0,2);$('#sX').value=fx(z.im*Z0,2);upd()}
dot.addEventListener('pointerdown',e=>{drag=true;dot.setPointerCapture(e.pointerId)});
svg.addEventListener('pointermove',e=>{if(drag)fromG(toG(e))});
svg.addEventListener('pointerup',()=>drag=false);
svg.addEventListener('click',e=>{if(e.target!==dot)fromG(toG(e))});
let sol=0;$$('#sSol button').forEach(x=>x.onclick=()=>{sol=+x.dataset.v;$$('#sSol button').forEach(y=>y.setAttribute('aria-pressed',y===x));upd()});
function comp(kind,v,w){ // kind 'X' seri reaktans, 'B' paralel suseptans
 if(Math.abs(v)<1e-12)return T('gerekmez','none');
 if(kind==='X')return v>0?`${T('seri','series')} L = ${fx(v/w*1e9,3)} nH`:`${T('seri','series')} C = ${fx(-1/(w*v)*1e12,3)} pF`;
 return v>0?`${T('paralel','shunt')} C = ${fx(v/w*1e12,3)} pF`:`${T('paralel','shunt')} L = ${fx(-1/(w*v)*1e9,3)} nH`}
function lnet(R,X,Z0){const out=[];
 if(R>Z0){const den=R*R+X*X,sq=Math.sqrt(R/Z0)*Math.sqrt(den-Z0*R);
  for(const s of [1,-1]){const B=(X+s*sq)/den,Xs=1/B+X*Z0/R-Z0/(B*R);out.push({order:'shunt-first',B,X:Xs})}}
 else{const r=Math.sqrt(R*(Z0-R));for(const s of [1,-1]){const Xs=s*r-X,B=s*Math.sqrt((Z0-R)/R)/Z0;out.push({order:'series-first',B,X:Xs})}}
 return out}
const P=(g)=>`${g.re.toFixed(4)},${(-g.im).toFixed(4)}`;
function arc(z0,kind,v,Z0,cls){const pts=[];for(let i=0;i<=48;i++){let z;
  if(kind==='X')z=add(z0,C(0,v*i/48/Z0));else{const y=div(C(1,0),z0);z=div(C(1,0),add(y,C(0,v*Z0*i/48)))}pts.push(P(G(z)))}
 el('polyline',{points:pts.join(' '),class:cls},path);
 if(kind==='X')return add(z0,C(0,v/Z0));const y=div(C(1,0),z0);return div(C(1,0),add(y,C(0,v*Z0)))}
function upd(){const R=num('#sR'),X=num('#sX'),Z0=num('#sZ'),f=num('#sF');path.textContent='';
 if(!(R>0&&Z0>0&&f>0&&isFinite(X))){$('#sOut').innerHTML='<p class="warn">'+T('R > 0, Z0 > 0 ve f > 0 olmalı.','R, Z0 and f must be > 0.')+'</p>';return}
 const z=C(R/Z0,X/Z0),g=G(z),m=Math.hypot(g.re,g.im),ang=Math.atan2(g.im,g.re)*180/Math.PI;
 dot.setAttribute('cx',g.re);dot.setAttribute('cy',-g.im);
 const y=div(C(1,0),C(R,X)),w=2*Math.PI*f*1e9;
 $('#sOut').innerHTML=`<div class="kv"><span>Γ</span><b>${fx(m,3)} ∠ ${fx(ang,1)}°</b></div><div class="kv"><span>VSWR</span><b>${m<1?fx((1+m)/(1-m),3):'∞'}</b></div>
 <div class="kv"><span>RL</span><b>${m>0?fx(-20*Math.log10(m),2)+' dB':'∞'}</b></div><div class="kv"><span>${T('Uyumsuzluk kaybı','Mismatch loss')}</span><b>${fx(-10*Math.log10(1-m*m),3)} dB</b></div>
 <div class="kv"><span>z = Z/Z<sub>0</sub></span><b>${fx(z.re,3)} ${z.im<0?'−':'+'} j${fx(Math.abs(z.im),3)}</b></div><div class="kv"><span>Y</span><b>${fx(y.re*1e3,3)} ${y.im<0?'−':'+'} j${fx(Math.abs(y.im)*1e3,3)} mS</b></div>`;
 if(Math.abs(R-Z0)<1e-9&&Math.abs(X)<1e-9){$('#sNet').innerHTML='<p>'+T('Yük zaten eşleşmiş.','The load is already matched.')+'</p>';return}
 const S=lnet(R,X,Z0)[sol];
 let zz=z,lines;
 if(S.order==='shunt-first'){zz=arc(zz,'B',S.B,Z0,'p1');arc(zz,'X',S.X,Z0,'p2');
  lines=[`1. ${T('Yükün yanına','Next to the load')}: ${comp('B',S.B,w)}`,`2. ${T('Kaynak tarafına','Toward the source')}: ${comp('X',S.X,w)}`]}
 else{zz=arc(zz,'X',S.X,Z0,'p1');arc(zz,'B',S.B,Z0,'p2');
  lines=[`1. ${T('Yükün yanına','Next to the load')}: ${comp('X',S.X,w)}`,`2. ${T('Kaynak tarafına','Toward the source')}: ${comp('B',S.B,w)}`]}
 $('#sNet').innerHTML=lines.map(l=>`<div class="kv wide"><b>${l}</b></div>`).join('')+`<p class="note">B = ${fx(S.B*1e3,4)} mS, X = ${fx(S.X,3)} Ω</p>`}
['#sR','#sX','#sZ','#sF'].forEach(i=>$(i).addEventListener('input',upd));
document.addEventListener('langchange',upd);upd();
}</script>"""
    return body + js


# ====================================================================== faz dizisi
def dizi(t, b):
    body = head(t, b, t("Araçlar · Anten", "Tools · Antenna"), "Faz dizisi <em>oyun alanı</em>", "Phased-array <em>playground</em>",
                "Doğrusal bir dizinin eleman sayısını, aralığını, tarama açısını ve genlik ağırlığını değiştir; dizi faktörü, hüzme genişliği, yan lob seviyesi ve grating lob durumu anında hesaplanır.",
                "Change the element count, spacing, scan angle and amplitude taper of a linear array; the array factor, beamwidth, sidelobe level and grating-lobe status update instantly.")
    body += f"""
<div class="arr-wrap">
<div class="fields arr-ctl">
<label><span>N <output id="oN"></output></span><input id="aN" type="range" min="2" max="64" value="16"></label>
<label><span>d/λ <output id="oD"></output></span><input id="aD" type="range" min="0.2" max="1.5" step="0.01" value="0.5"></label>
<label><span>θ<sub>0</sub> <output id="oT"></output></span><input id="aT" type="range" min="-75" max="75" step="1" value="30"></label>
<label><span>{t("Ağırlık", "Taper")}</span><select id="aW"><option value="u">Uniform</option><option value="c">Cos</option><option value="hn">Hann</option><option value="hm">Hamming</option></select></label>
<label class="chk"><input id="aE" type="checkbox"> {t("Eleman örüntüsü cos θ", "Element pattern cos θ")}</label>
</div>
<figure class="arr-fig"><svg id="af" viewBox="0 0 720 340" role="img" aria-label="Dizi faktörü / Array factor"></svg></figure>
<div class="out" id="aOut"></div>
</div>
<p class="note">{t("AF(θ) = |Σ w<sub>n</sub> e<sup>j n k d (sin θ − sin θ<sub>0</sub>)</sup>| / Σ w<sub>n</sub>; izotropik elemanlar, karşılıklı kuplaj yok. Grating lob koşulu: d/λ < 1/(1 + |sin θ<sub>max</sub>|). Ayrıntı: <a href=\"../../blog/faz-dizisi-grating-lob.html\">grating lob yazısı</a>.",
"AF(θ) = |Σ w<sub>n</sub> e<sup>j n k d (sin θ − sin θ<sub>0</sub>)</sup>| / Σ w<sub>n</sub>; isotropic elements, no mutual coupling. Grating-lobe condition: d/λ < 1/(1 + |sin θ<sub>max</sub>|). More in the <a href=\"../../blog/faz-dizisi-grating-lob.html\">grating-lobe post</a>.")}</p>"""
    js = r"""<script>{""" + COMMON_JS + r"""
const svg=$('#af'),NS='http://www.w3.org/2000/svg',L=56,R=700,TP=18,B=300,MIN=-50;
const el=(tag,a,p=svg)=>{const e=document.createElementNS(NS,tag);for(const k in a)e.setAttribute(k,a[k]);p.appendChild(e);return e};
const X=th=>L+(th+90)/180*(R-L),Y=d=>TP+(Math.max(d,MIN)/MIN)*(B-TP);
function weights(N,w){return Array.from({length:N},(_,n)=>{const x=N>1?n/(N-1):0.5;
 if(w==='c')return Math.sin(Math.PI*(n+0.5)/N);if(w==='hn')return 0.5-0.5*Math.cos(2*Math.PI*(n+1)/(N+1));if(w==='hm')return 0.54-0.46*Math.cos(2*Math.PI*x);return 1})}
function draw(){const N=+$('#aN').value,d=+$('#aD').value,t0=+$('#aT').value,w=$('#aW').value,ep=$('#aE').checked;
 $('#oN').textContent=N;$('#oD').textContent=d.toFixed(2);$('#oT').textContent=t0+'°';
 const W=weights(N,w),S=W.reduce((a,b)=>a+b,0),s0=Math.sin(t0*Math.PI/180),M=1801,th=[],af=[];
 for(let i=0;i<M;i++){const t=-90+180*i/(M-1),ps=2*Math.PI*d*(Math.sin(t*Math.PI/180)-s0);let re=0,im=0;
  for(let n=0;n<N;n++){re+=W[n]*Math.cos(n*ps);im+=W[n]*Math.sin(n*ps)}
  let a=Math.hypot(re,im)/S;if(ep)a*=Math.max(Math.cos(t*Math.PI/180),1e-6);th.push(t);af.push(20*Math.log10(Math.max(a,1e-9)))}
 svg.textContent='';
 for(let t=-90;t<=90;t+=30){el('line',{x1:X(t),y1:TP,x2:X(t),y2:B,class:'gl'});el('text',{x:X(t),y:B+18,'text-anchor':'middle'}).textContent=t+'°'}
 for(let v=0;v>=MIN;v-=10){el('line',{x1:L,y1:Y(v),x2:R,y2:Y(v),class:'gl'});el('text',{x:L-8,y:Y(v)+4,'text-anchor':'end'}).textContent=v}
 el('text',{x:(L+R)/2,y:336,'text-anchor':'middle'}).textContent=T('θ (derece)','θ (degrees)');
 el('text',{transform:`translate(14 ${(TP+B)/2}) rotate(-90)`,'text-anchor':'middle'}).textContent='|AF| (dB)';
 el('line',{x1:X(t0),y1:TP,x2:X(t0),y2:B,class:'sc'});
 el('path',{d:'M'+th.map((t,i)=>X(t).toFixed(1)+','+Y(af[i]).toFixed(1)).join(' L'),class:'af'});
 /* tepe noktaları */
 const pk=[];for(let i=1;i<M-1;i++)if(af[i]>=af[i-1]&&af[i]>af[i+1])pk.push(i);
 if(af[0]>af[1])pk.unshift(0);if(af[M-1]>af[M-2])pk.push(M-1);
 let mi=0;for(let i=0;i<M;i++)if(af[i]>af[mi])mi=i;
 /* ana lob sınırları: tepeden iki yana ilk minimuma */
 let lo=mi,hi=mi;while(lo>0&&af[lo-1]<af[lo])lo--;while(hi<M-1&&af[hi+1]<af[hi])hi++;
 let a3=mi,b3=mi;while(a3>0&&af[a3]>af[mi]-3)a3--;while(b3<M-1&&af[b3]>af[mi]-3)b3++;
 const hp=th[b3]-th[a3];
 const gl=pk.filter(i=>(i<lo||i>hi)&&af[i]>af[mi]-1);
 const sl=pk.filter(i=>(i<lo||i>hi)&&af[i]<=af[mi]-1);let sll=-Infinity;sl.forEach(i=>{if(af[i]>sll)sll=af[i]});
 gl.forEach(i=>{el('circle',{cx:X(th[i]),cy:Y(af[i]),r:6,class:'gm'})});
 const lim=1/(1+Math.abs(s0));
 $('#aOut').innerHTML=`<div class="kv"><span>${T('Ana lob','Main beam')}</span><b>${fx(th[mi],1)}°</b></div><div class="kv"><span>HPBW</span><b>${a3>0&&b3<M-1?fx(hp,1)+'°':'—'}</b></div>
 <div class="kv"><span>${T('En yüksek yan lob','Peak sidelobe')}</span><b>${isFinite(sll)?fx(sll-af[mi],1)+' dB':'—'}</b></div>
 <div class="kv"><span>${T('Grating lob','Grating lobe')}</span><b class="${gl.length?'bad':'good'}">${gl.length?gl.map(i=>fx(th[i],1)+'°').join(', '):T('yok','none')}</b></div>
 <div class="kv"><span>${T('θ0 için d/λ sınırı','d/λ limit for θ0')}</span><b>${fx(lim,3)}</b></div><div class="kv"><span>${T('Açıklık','Aperture')}</span><b>${fx(N*d,2)} λ</b></div>`}
['#aN','#aD','#aT','#aW','#aE'].forEach(i=>$(i).addEventListener('input',draw));
document.addEventListener('langchange',draw);draw();
}</script>"""
    return body + js


CSS = """
/* etkileşimli araçlar */
.kicker{font:600 13px var(--mono);letter-spacing:.08em;text-transform:uppercase;color:#ffd3c6;margin:0 0 6px}
.tool{margin:34px 0;padding:26px 24px;border:1px solid var(--line);border-radius:16px;background:var(--panel)}
.tool h2{font:700 24px/1.2 var(--display);margin:0 0 14px;letter-spacing:-.01em}
.fields{display:grid;grid-template-columns:repeat(auto-fill,minmax(128px,1fr));gap:12px 14px;margin:12px 0}
.fields label{display:flex;flex-direction:column;gap:6px;font:600 13px var(--sans);color:var(--ink2)}
.fields input:not([type=checkbox]):not([type=range]),.fields select,.casc input{font:500 15px var(--mono);padding:9px 11px;border:1px solid var(--line2);border-radius:10px;background:var(--bg);color:var(--ink);width:100%}
.fields input:focus,.casc input:focus,.fields select:focus{outline:none;border-color:var(--cob)}
.fields label.chk{flex-direction:row;align-items:center;gap:8px;align-self:end;padding-bottom:10px}
.fields output{font:600 13px var(--mono);color:var(--cob)}
.fields input[type=range]{accent-color:var(--cob);width:100%}
.out{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:10px;margin:14px 0 6px}
.kv{background:var(--zone);border-radius:10px;padding:10px 14px;display:flex;flex-direction:column;gap:2px}
.kv span{font:500 12.5px var(--sans);color:var(--muted)}
.kv b{font:600 17px var(--mono);color:var(--ink)}
.kv.wide{grid-column:1/-1}.kv.wide b{font:600 15.5px var(--sans)}
.kv b.bad{color:var(--hot)}.kv b.good{color:var(--cob)}
.warn{color:var(--hot);margin:0}
.note{font-size:14px;color:var(--muted)}
.seg{display:inline-flex;border:1px solid var(--line2);border-radius:999px;padding:3px;gap:2px;margin:4px 0}
.seg button{font:600 13.5px var(--sans);border:0;background:transparent;color:var(--ink2);padding:7px 14px;border-radius:999px;cursor:pointer}
.seg button[aria-pressed=true]{background:var(--cob);color:#fff}
.scroll{overflow-x:auto}
table.casc{border-collapse:collapse;width:100%;min-width:760px;font-size:14px}
.casc th{font:600 12.5px var(--sans);color:var(--cob);text-align:left;padding:6px}
.casc td{padding:4px 6px;border-top:1px solid var(--line)}
.casc td.c{font:600 14px var(--mono);white-space:nowrap}
.casc button.x{border:0;background:transparent;color:var(--muted);font-size:20px;cursor:pointer}
.row{display:flex;gap:10px;flex-wrap:wrap;margin-top:12px}
.btn.sm{padding:8px 14px;font-size:14px}
.tool .btn.ghost{color:var(--cob);border-color:var(--line2);background:transparent}
.smith-wrap{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:28px;margin-top:30px;align-items:start}
@media(max-width:860px){.smith-wrap{grid-template-columns:minmax(0,1fr)}}
.smith-fig svg{width:100%;max-width:560px;display:block;margin:0 auto;touch-action:none;cursor:crosshair}
#sm .sg circle,#sm .sg line{fill:none;stroke:var(--ink);stroke-opacity:.18;stroke-width:.006}
#sm .sg circle.o{stroke-opacity:.6;stroke-width:.01}
#sm .sl{font:.045px var(--mono);fill:var(--muted)}
#sm .pt{fill:var(--hot);stroke:#fff;stroke-width:.012;cursor:grab}
#sm .ctr{fill:var(--cob)}
#sm polyline{fill:none;stroke-width:.018;stroke-linecap:round}
#sm .p1{stroke:var(--hot)}#sm .p2{stroke:var(--cob)}
.arr-wrap{margin-top:30px}
.arr-fig{margin:10px 0}
.arr-fig svg{width:100%;display:block;color:var(--ink);background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:8px}
#af text{font:12px var(--mono);fill:currentColor}
#af .gl{stroke:currentColor;stroke-opacity:.13}
#af .sc{stroke:var(--hot);stroke-dasharray:4 4;stroke-opacity:.8}
#af .af{fill:none;stroke:var(--cob);stroke-width:2.2}
#af .gm{fill:none;stroke:var(--hot);stroke-width:2.5}
"""
