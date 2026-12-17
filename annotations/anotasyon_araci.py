"""Anotasyon aracı: bir öğrencinin gold kararları için çevrimdışı HTML sayfası üretir.

Kullanım (grup3/ içinden):
    python annotations/anotasyon_araci.py "Umut Çağlar Çelik"

Sayfa outputs/private/ altına yazılır (karar metni içerir, repoya girmez, internete bağlanmaz).
Etiketleri öğrenci verir; araç etiket önermez. Bitince indirilen annot_*.csv ve missed_*.csv
dosyaları annotations/ klasörüne konur.
"""
import json
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import g3utils as g3

HTML = r"""<!DOCTYPE html>
<html lang="tr"><head><meta charset="utf-8"><title>Anotasyon – __NAME__</title>
<style>
*{box-sizing:border-box}body{margin:0;font:15px/1.5 system-ui,sans-serif;color:#1c2430;background:#f4f5f7;height:100vh;display:flex;flex-direction:column}
header{background:#fff;border-bottom:1px solid #d5d9e0;padding:10px 16px;display:flex;gap:12px;align-items:center;flex-wrap:wrap}
header b{margin-right:auto}main{flex:1;display:grid;grid-template-columns:270px 1fr 430px;min-height:0}
main>div{overflow:auto;padding:14px}#list{background:#fff;border-right:1px solid #d5d9e0;padding:6px}
#list button{display:block;width:100%;text-align:left;border:0;background:none;padding:7px 8px;font-size:12.5px;border-radius:6px}
#list button.on{background:#dfe9fb}#list small{color:#5a6472}#text{white-space:pre-wrap;background:#fff;line-height:1.75}
#side{border-left:1px solid #d5d9e0}.card{background:#fff;border:1px solid #d5d9e0;border-radius:8px;padding:10px 12px;margin-bottom:10px}
.card.sel{border-color:#2563c9;box-shadow:0 0 0 1px #2563c9}.card h4{margin:0 0 4px}.raw{font-size:12.5px;color:#4a5462;margin:0 0 8px}
button{cursor:pointer;font:inherit}.b{border:1px solid #b7bfcb;background:#fff;border-radius:6px;padding:4px 9px;font-size:13px;margin:0 4px 4px 0}
.b.on{background:#2563c9;border-color:#2563c9;color:#fff}.p{background:#1c2430;color:#fff;border-color:#1c2430}
input[type=text]{font:inherit;font-size:13px;padding:4px 7px;border:1px solid #b7bfcb;border-radius:6px;width:100%;margin:3px 0}
mark{background:#ffd84d;padding:1px 0}u{text-decoration:underline dotted #7a8494;text-underline-offset:4px}
.need{color:#b3261e;font-size:12.5px}h3{margin:14px 0 6px;font-size:15px}label{font-size:13.5px}
@media(max-width:1000px){main{grid-template-columns:1fr 1fr;grid-template-rows:150px 1fr}#list{grid-column:1/3;border-right:0;border-bottom:1px solid #d5d9e0}}
</style></head><body>
<header><b>__NAME__</b><span id="warn" class="need" hidden>Bu görünümde otomatik kayıt yok; sayfayı Chrome veya Edge’de açın.</span><span id="prog"></span><button class="b" id="prev">← Önceki</button><button class="b" id="next">Sonraki →</button><button class="b p" id="dl">CSV dosyalarını indir</button></header>
<main><div id="list"></div><div id="text"></div><div id="side"></div></main>
<script>
const D=__DATA__, KEY="g3-annot-"+D.slug;
const V={correct:"Doğru",wrong_law:"Yanlış kanun",wrong_article:"Yanlış madde",not_statute:"Kanun atfı değil"};
let S=D.init||{v:{},m:[],ok:{}},cur=0,sel=0,canSave=true;
try{S=JSON.parse(localStorage.getItem(KEY)||"null")||S;localStorage.setItem(KEY,JSON.stringify(S))}catch(e){canSave=false}
const save=()=>{if(canSave)localStorage.setItem(KEY,JSON.stringify(S))};
const $=i=>document.getElementById(i), esc=s=>String(s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const k=r=>r.decision_id+"#"+r.ref_seq;
function refOk(r){const a=S.v[k(r)]||{};return !!a.v&&!(a.v=="wrong_law"&&!(a.law||"").trim())&&!(a.v=="wrong_article"&&!(a.art||"").trim())}
const mOk=m=>m.law_id.trim()&&m.raw_text.trim();
const decOk=d=>d.refs.every(refOk)&&!!S.ok[d.id]&&S.m.filter(m=>m.decision_id==d.id).every(mOk);
// Kanun/madde geçebilecek yerler: yalnızca göz için noktalı çizgi
const PAT=/\d{3,4}\s*(?:sayılı|s\.|SK)|(?:TCK|TCY|CMK|CMUK|CYY|CMUY|HMK|HUMK|İİK|TMK|MK|TBK|BK|TTK|KTK|SSK)(?![A-Za-zçğıöşüÇĞİÖŞÜ])|\d+(?:\/[\d\w-]+)*\.?\s*(?:maddes?\S*|mad\.|md\.)|(?:geçici|ek)\s+\d+|Kanun(?:u|un)\S*/gi;
const deco=s=>{let o="",p=0;for(const m of s.matchAll(PAT)){o+=esc(s.slice(p,m.index))+"<u>"+esc(m[0])+"</u>";p=m.index+m[0].length}return o+esc(s.slice(p))};
function span(d,r){if(!r.raw_text)return null;const i=d.text.indexOf(r.raw_text);if(i<0)return null;
 const art=(r.article_id.split(":")[1]||"").replace(/^[GE]/,"")||r.law_id,j=r.raw_text.indexOf(art);return[i,i+(j<0?Math.min(60,r.raw_text.length):j+art.length)]}
function drawText(scroll){const d=D.decs[cur],r=d.refs[sel],s=r&&span(d,r);
 $("text").innerHTML=s?deco(d.text.slice(0,s[0]))+'<mark id="hit">'+esc(d.text.slice(...s))+"</mark>"+deco(d.text.slice(s[1])):deco(d.text);
 if(scroll){const h=$("hit");h?h.scrollIntoView({block:"center"}):$("text").scrollTop=0}}
function status(){$("warn").hidden=canSave;$("prog").textContent=D.decs.filter(decOk).length+"/"+D.decs.length+" karar, "+D.decs.flatMap(d=>d.refs).filter(refOk).length+"/"+D.decs.flatMap(d=>d.refs).length+" atıf tamam";
 $("list").innerHTML=D.decs.map((d,i)=>`<button data-i="${i}" class="${i==cur?"on":""}">${decOk(d)?"✓":"○"} ${esc(d.id)}<br><small>${d.branch}, ${d.period}, ${d.refs.length} atıf</small></button>`).join("");
 document.querySelectorAll("#list button").forEach(b=>b.onclick=()=>go(+b.dataset.i))}
function drawSide(){const d=D.decs[cur];let h="<h3>1. Sistemin çıkardığı atıflar</h3>"+(d.refs.length?"":"<p>Sistem bu kararda atıf çıkarmamış.</p>");
 d.refs.forEach((r,i)=>{const a=S.v[k(r)]||{},art=r.article_id.split(":")[1];
 h+=`<div class="card ${i==sel?"sel":""}" data-r="${i}"><h4>${i+1}. Kanun ${esc(r.law_id)}, ${art?"madde "+esc(r.provision_id.split(":")[1]||art):"madde yok (kanun düzeyi)"}</h4><p class="raw">${r.raw_text?esc(r.raw_text.slice(0,110))+"…":"Veride kesit yok; metinde kendin ara."}</p>`+
 Object.entries(V).map(([c,t])=>`<button class="b ${a.v==c?"on":""}" data-v="${c}">${t}</button>`).join("")+
 (a.v=="wrong_law"?`<input type="text" data-f="law" placeholder="Doğru kanun no (zorunlu), ör. 5271" value="${esc(a.law||"")}">`:"")+
 (a.v=="wrong_article"?`<input type="text" data-f="art" placeholder="Doğru madde no (zorunlu), ör. 231" value="${esc(a.art||"")}">`:"")+"</div>"});
 h+='<h3>2. Sistemin kaçırdığı atıflar</h3><p class="raw">Metinde ilgili yeri fareyle seçip ekle. Noktalı çizgiler yalnızca kanun/madde geçebilecek yerleri gösterir; hepsi atıf değildir ve bazı atıflar çizgisiz kalabilir.</p><button class="b" id="add">Seçili metni ekle</button>';
 S.m.forEach((m,i)=>{if(m.decision_id!=d.id)return;h+=`<div class="card" data-m="${i}"><input type="text" data-g="raw_text" placeholder="Metin kesiti" value="${esc(m.raw_text)}"><input type="text" data-g="law_id" placeholder="Kanun no" value="${esc(m.law_id)}"><input type="text" data-g="article" placeholder="Madde no (geçici 3 = G3, ek 4 = E4; metinde yoksa boş)" value="${esc(m.article)}"><button class="b" data-del>Sil</button></div>`});
 h+=`<h3>3. Onay</h3><label><input type="checkbox" id="ok" ${S.ok[d.id]?"checked":""}> Metnin tamamını okudum, kaçırılan atıfları kontrol ettim.</label>`;
 $("side").innerHTML=h;
 document.querySelectorAll("[data-r]").forEach(c=>{const i=+c.dataset.r,key=k(d.refs[i]);c.onclick=e=>{if(e.target.tagName=="INPUT")return;sel=i;const v=e.target.dataset.v;if(v){S.v[key]={...S.v[key],v};save()}drawSide();drawText(true);status()};
  c.querySelectorAll("input").forEach(x=>x.oninput=()=>{S.v[key][x.dataset.f]=x.value;save();status()})});
 document.querySelectorAll("[data-m]").forEach(c=>{const i=+c.dataset.m;c.querySelectorAll("input").forEach(x=>x.oninput=()=>{S.m[i][x.dataset.g]=x.value;save();status()});c.querySelector("[data-del]").onclick=()=>{S.m.splice(i,1);save();drawSide();status()}});
 $("add").onmousedown=e=>e.preventDefault();
 $("add").onclick=()=>{S.m.push({decision_id:d.id,raw_text:String(getSelection()).replace(/\s+/g," ").trim(),law_id:"",article:""});save();drawSide();status()};
 $("ok").onchange=e=>{S.ok[d.id]=e.target.checked;save();status()}}
function go(i){cur=Math.max(0,Math.min(D.decs.length-1,i));sel=0;drawSide();drawText(true);status();$("side").scrollTop=0}
const csv=(cols,rows)=>[cols,...rows.map(r=>cols.map(c=>r[c]??""))].map(r=>r.map(x=>/[",\r\n]/.test(x)?'"'+String(x).replace(/"/g,'""')+'"':x).join(",")).join("\n")+"\n";
function build(){const rows=D.decs.flatMap(d=>d.refs).map(r=>{const a=S.v[k(r)]||{};return{...r,annot_verdict:a.v||"",annot_correct_law_id:a.v=="wrong_law"?(a.law||"").trim():"",annot_correct_article:a.v=="wrong_article"?(a.art||"").trim():"",annotator:D.name}});
 return{annot:csv(D.cols,rows),missed:csv(["decision_id","raw_text","law_id","article","annotator"],S.m.map(m=>({...m,law_id:m.law_id.trim(),article:m.article.trim(),annotator:D.name})))}}
$("dl").onclick=()=>{const n=D.decs.filter(d=>!decOk(d)).length;
 // confirm() gömülü tarayıcıda otomatik iptal ediliyor; onun yerine ikinci tıklama istenir
 if(n&&!$("dl").dataset.sure){$("dl").dataset.sure=1;$("dl").textContent=n+" karar eksik (○). Yine de indirmek için tekrar tıkla";setTimeout(()=>{delete $("dl").dataset.sure;$("dl").textContent="CSV dosyalarını indir"},6000);return}
 const f=build();for(const t in f){const a=document.createElement("a");a.href=URL.createObjectURL(new Blob([f[t]],{type:"text/csv"}));a.download=t+"_"+D.slug+".csv";a.click()}};
$("prev").onclick=()=>go(cur-1);$("next").onclick=()=>go(cur+1);go(0);
</script></body></html>"""


def main(name: str) -> Path:
    mine = g3.my_gold_decisions(name)
    both = pd.concat([mine["anotator_1"], mine["anotator_2"]])
    name = both[both.map(g3.normalize_name) == g3.normalize_name(name)].iloc[0]  # listedeki yazım
    slug = "_".join(w.capitalize() for w in g3.normalize_name(name).split())
    refs = pd.read_csv(g3.GOLD_DIR / "gold_references_to_check.csv", dtype=str, keep_default_na=False)
    decs = g3.load_gold()["decisions"]
    decs = decs[decs["decision_id"].isin(mine["decision_id"])].sort_values(["branch", "period", "decision_id"])
    saved = g3.PRIVATE_DIR / f"anotasyon_{slug}_kayit.json"  # varsa önceki ilerleme
    data = {
        "init": json.loads(saved.read_text(encoding="utf-8")) if saved.exists() else None,
        "name": name, "slug": slug, "cols": list(refs.columns),
        "decs": [{"id": d.decision_id, "branch": d.branch, "period": d.period, "text": d.decision_text,
                  "refs": refs[refs["decision_id"] == d.decision_id].to_dict("records")} for d in decs.itertuples()],
    }
    page = HTML.replace("__NAME__", name).replace("__DATA__", json.dumps(data, ensure_ascii=False).replace("</", "<\\/"))
    g3.PRIVATE_DIR.mkdir(parents=True, exist_ok=True)
    out = g3.PRIVATE_DIR / f"anotasyon_{slug}.html"
    out.write_text(page, encoding="utf-8")
    print(f"{name}: {len(decs)} karar, {sum(len(d['refs']) for d in data['decs'])} atıf -> {out}")
    return out


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit('Kullanım: python annotations/anotasyon_araci.py "Ad Soyad"')
    main(sys.argv[1])
