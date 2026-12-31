import html,pathlib,json,datetime as DT
R=pathlib.Path(__file__).resolve().parent.parent;D2=R.parent/'ders2/src';I=json.loads((R/'src/info.json').read_text())
AY=['Oca','Şub','Mar','Nis','May','Haz','Tem','Ağu','Eyl','Eki','Kas'];tl=lambda v:f'{int(round(v)):,}'.replace(',','.')
b=(D2/'body.html').read_text(encoding='utf-8')
pre=b[:b.index('<!-- 1 COVER -->')].replace('</style>',(R/'src/ek.css').read_text(encoding='utf-8')+'</style>',1)
cover=b[b.index('<!-- 1 COVER -->'):b.index('<!-- 2 RECAP -->')].replace('2. Hafta','3. Hafta').replace('Yapay zekâyla sunum kurmak','Krizden projeye')
i=b.index('<script>');js=b[i:b.index('/* prompt builder */',i)].replace('.jc,.cpw','.cpw,.sl,.cd')
nav=b[b.index('</div>\n\n<nav'):i]
P=lambda n:html.escape((R/f'src/istem{n}.txt').read_text(encoding='utf-8').strip(),quote=False)
def sl(k,h,g,body,cls='',src=''):
    return f'<section class="slide {cls}" style="gap:20px">\n<p class="kick r">{k}</p>\n<h2 class="r" style="font-size:42px;max-width:30ch">{h} <span class="g">{g}</span></h2>\n{body}\n'+(f'<p class="src3 r">Kaynak: {src}</p>\n' if src else '')+'</section>\n\n'
def sec(n,k,h,l):return f'<section class="slide sec"><div class="secn">{n}</div><p class="kick r">{k}</p><h2 class="r sech">{h}</h2><p class="lead r" style="font-size:24px;color:var(--ink2)">{l}</p><div class="secline"></div></section>\n\n'
TQ,YE,GR,PU,CO='#1E9A95','#B97F14','#3F9A7A','#7A68B3','#D9564A';EC={'Stok Ekibi':TQ,'Sistem Ekibi':PU,'İletişim ve Takip Ekibi':CO,'Ortak':'#5B6B7A'}
s=cover
SC=['Zaman yönetimi ve doğru planlama','Etkili toplantı nasıl yönetilir?','Neden erteliyoruz?','İş hayatında protokol ve nezaket','Zaman yönetimi',"Mars'ta yaşam mümkün mü?"]
s+=sl('1. sınıfların sunumları','Sahne','sizin','<div class="sched r"><div class="sl" id="sl">'+''.join(f'<button><i>{j+1}</i>{t}</button>' for j,t in enumerate(SC))+'</div><button class="cd" id="cd">5:00</button></div>')
s+=sec('01','İkinci ders','Karışık klasör','Bir şirket para kaybediyor. Neden olduğunu bu klasör biliyor.')
F=[('giderler_son_SON.xlsx',4,6,-4,GR),('mailler kopyala yapıştır.txt',34,2,3,CO),('Kitap1.xlsx',70,8,-3,GR),('siparis dokum (3).xlsx',60,30,5,GR),('ses kaydı 7 aralık.txt',8,33,4,CO),('personel listesi 2025den kalma GUNCEL.xlsx',22,55,-2,GR),('taslak_v2.pdf',73,54,-6,PU),('ses kaydı 14 aralık.txt',5,78,-3,CO),('cuma listesi.xlsx',41,80,3,GR),('görevler taslak.xlsx',68,79,-2,GR)]
s+=sl('Defne Ofis Malzemeleri','Müdürün masanıza bıraktığı','10 dosya','<div class="mess">'+''.join(f'<div class="mf" style="left:{x}%;top:{y}%;--a:{a}deg;--c:{c};--n:{n}"><i></i>{t}</div>' for n,(t,x,y,a,c) in enumerate(F))+'</div><a class="dl r" href="{{F_Defne_Ofis_KARISIK.zip}}" download="Defne_Ofis_KARISIK.zip">Klasörü indir</a>')
Q=['Ne oldu, ne zaman başladı?','Kaç para kaybettik, nerede?','Sorun gerçekten kimde ya da nerede?','Hangi işler yanlış yapıldı?','Yeni proje ne, neden gerekli?','Ekipler kim, başkanları kim?','Kim neyi hangi tarihe yapacak?','Bütçe ne kadar, nasıl bölündü?']
s+=sl('Beklenti','Tek bir sunum,','sekiz cevap','<div class="ask"><div class="bubm r"><small>Müdür Nermin Aksoy</small>Bu klasörden bana tek bir sunum çıkarın. Şirketi hiç tanımayan biri bile bakınca her şeyi anlasın.</div><div class="q8">'+''.join(f'<div class="bi" style="--c:{TQ if j<4 else CO}">{q}</div>' for j,q in enumerate(Q))+'</div></div>','build')
W=[(TQ,'Tanı','Klasörde ne var, neler çelişiyor?'),(GR,'Hesapla','Bozulma hangi ayda, hangi kalemde?'),(YE,'Kanıtla','Şüphe doğru mu? İş nerede koptu?'),(PU,'Planla','Proje, ekip, görev, tarih, bütçe.'),(CO,'Sun','Tek sunumda baştan sona anlat.')]
s+=sl('Yöntem','Hemen “sunum yap” demiyoruz.','Önce anlıyoruz','<div class="way">'+''.join(f'<div class="bi" style="--c:{c}"><i>{j+1}</i><b>{a}</b><span>{t}</span></div>' for j,(c,a,t) in enumerate(W))+'</div>','build')
PT=[('Klasörü','tanı','Rakam istemiyoruz. Önce neyimiz olduğunu görüyoruz.'),('Krizi','hesapla','Sayı ile oran aynı şey değil. 5. maddeye dikkat.'),('Kanıtla','ve planla','Çelişkide son tarihli mail geçerli.'),('Sunuma','dönüştür','Başlıklar konu değil, sonuç söylüyor.')]
for n,(a,g,t) in enumerate(PT,1):
    s+=sl(f'{n}. istem',a,g,f'<div class="pr2 r"><div class="cpw"><pre class="pq" id="p{n}">{P(n)}</pre><button class="cpb" data-copy="p{n}">Kopyala</button></div><div class="sd"><a href="https://claude.ai/new" target="_blank" rel="noopener">{{{{L_claude}}}}Claude’u aç</a><p>{t}</p></div></div>')
s+=sec('02','Ortaya çıkan sunum','Defne Ofis: krizden projeye','Aynı 10 dosyadan çıkan sonuç.')
ku3,in3=sum(I['kurye'][8:]),sum(I['ind'][8:]);ra,rb=[round(100*x[0]/x[1]) for x in(I['A'],I['B'])]
s+=sl('Tek bakışta','Ağustosta kâr eden şirket','kasımda zararda',f'''<div class="k4"><div class="bi" style="--c:{CO}"><b>−{tl(-I['kar'][10])} TL</b><span>Kasım zararı. Ağustosta {tl(I['kar'][7])} TL kâr vardı.</span></div><div class="bi" style="--c:{YE}"><b>%{ra} → %{rb}</b><span>Geciken sözleşmeli sipariş oranı, eylül öncesi ve sonrası.</span></div><div class="bi" style="--c:{PU}"><b>{tl(ku3+in3)} TL</b><span>Eylül–Kasım’da acil kuryeye ve geç teslim indirimine giden para.</span></div><div class="bi" style="--c:{TQ}"><b>{I['n']-I['y']} / {I['n']} hafta</b><span>Eylülden sonra stok listesinin güncellenmediği cuma sayısı.</span></div></div>''','build','gelir, gider, sipariş ve cuma listesi tabloları')
# kar grafigi
def bars(v,w=1180,h=410):
    mx,mn=max(v),min(v);top,bot=36,40;sc=(h-top-bot-28)/(mx-mn);z=top+mx*sc;o=f'<svg class="cht" viewBox="0 0 {w} {h}"><line x1="0" x2="{w}" y1="{z}" y2="{z}" stroke="#1F2A37" stroke-width="1.5"/>';st=w/len(v)
    for j,x in enumerate(v):
        H=abs(x)*sc;y=z-H if x>=0 else z;c='#2BB5B0' if x>=0 else '#E4675A';cx=st*j+st/2
        o+=f'<rect class="gr" style="transition-delay:{j*70}ms;transform-origin:50% {"100%" if x>=0 else "0%"}" x="{cx-34}" y="{y:.1f}" width="68" height="{max(H,2):.1f}" rx="7" fill="{c}"/><text x="{cx}" y="{(y-9) if x>=0 else (y+H+21):.1f}" text-anchor="middle" font-size="16" font-weight="700">{("−" if x<0 else "")+tl(abs(x)/1000)}</text><text x="{cx}" y="{h-6}" text-anchor="middle" font-size="16">{AY[j]}</text>'
    return o+'</svg>'
s+=sl('Kriz · Aylık kâr (bin TL)','Kâr eylülde eridi,','ekimde zarar başladı',f'<div class="r">{bars(I["kar"])}</div>','anim','Kitap1.xlsx (gelir), giderler_son_SON.xlsx')
def stack(a,c,w=1180,h=370):
    mx=max(x+y for x,y in zip(a,c));sc=(h-76)/mx;st=w/11;o=f'<svg class="cht" style="height:{h}px" viewBox="0 0 {w} {h}">'
    for j,(x,y) in enumerate(zip(a,c)):
        cx=st*j+st/2;b0=h-34;o+=f'<g class="gr" style="transition-delay:{j*70}ms;transform-origin:50% 100%"><rect x="{cx-34}" y="{b0-x*sc:.1f}" width="68" height="{x*sc:.1f}" fill="#7A68B3"/><rect x="{cx-34}" y="{b0-(x+y)*sc:.1f}" width="68" height="{y*sc:.1f}" fill="#E9A93A"/></g><text x="{cx}" y="{b0-(x+y)*sc-9:.1f}" text-anchor="middle" font-size="16" font-weight="700">{(x+y)/1000:.0f}</text><text x="{cx}" y="{h-6}" text-anchor="middle" font-size="16">{AY[j]}</text>'
    return o+'</svg>'
s+=sl('Kriz · İki gider (bin TL)','Maaş ve kira aynı kaldı.','Büyüyen iki kalem var',f'<div class="r">{stack(I["kurye"],I["ind"])}</div><div class="wkl r" style="margin:0"><span><i style="background:#7A68B3"></i>Acil kurye: Eylül–Kasım {tl(ku3)} TL</span><span><i style="background:#E9A93A"></i>Geç teslim indirimi: Eylül–Kasım {tl(in3)} TL</span></div>','anim','giderler_son_SON.xlsx')
c,d=I['ks']['Cem Uslu'],I['ks']['Derya Kılınç'];pc,pd_=[round(100*x[0]/x[1]) for x in(c,d)]
s+=sl('Kanıt · İlk şüphe','“Geciken siparişlerde hep Cem’in adı var.”','Peki oran?',f'''<div class="two r"><div class="pan"><h3>Geciken sipariş sayısı</h3><div class="rt">Cem<i style="--c:#8FA7CC" data-w="{100}">{c[0]}</i></div><div class="rt">Derya<i style="--c:#8FA7CC" data-w="{100*d[0]/c[0]:.0f}">{d[0]}</i></div><p style="margin:0;font-size:18px">Cem suçlu gibi görünüyor.</p></div><div class="pan"><h3>Hazırladığı siparişlerin yüzde kaçı gecikti?</h3><div class="rt">Cem<i style="--c:{TQ}" data-w="{pc/pd_*100:.0f}">%{pc}</i></div><div class="rt">Derya<i style="--c:{TQ}" data-w="100">%{pd_}</i></div><p style="margin:0;font-size:18px">Cem {c[1]}, Derya {d[1]} sipariş hazırlamış. <b>Sorun kişide değil.</b></p></div></div>''','anim','siparis dokum (3).xlsx, Eylül–Kasım')
s+=sl('Kanıt · Gerçek neden','Stok listesi eylülde','güncellenmez oldu',f'''<div class="pan r"><h3>Her kare bir cuma, Ocak–Kasım</h3><div class="wk">{''.join(f'<i{"" if x else " class=x"}></i>' for x in I['log'])}</div><div class="wkl"><span><i style="background:#2BB5B0"></i>Güncellendi</span><span><i style="background:#E4675A"></i>Güncellenmedi</span></div></div><div class="big2"><div class="bi"><b>{I['ned']} / {I['B'][0]}</b>gecikmenin nedeni aynı: “Listede var, rafta yok.”</div><div class="bi"><b>Lale → Burak</b>Görev eylülde el değiştirdi, yazıya dökülmedi.</div><div class="bi"><b>Kök neden</b>Bir kişi değil, belirsiz bir görev devri.</div></div>''','build','cuma listesi.xlsx, siparis dokum (3).xlsx, mailler')
T5=[(TQ,'31 Ağustos','Lale satışa geçiyor. Mailde “yardım lazım olursa bakarsın” yazıyor.'),(YE,'Eylül','Liste güncellenmiyor. Kurye gideri üç katını aşıyor.'),(PU,'22 Ekim','Vadi Koleji üçüncü geç teslimi yazıyor, ayrılmakla uyarıyor.'),(CO,'6 Kasım','Cem uyarıyor: listede 40 koli, rafta 6. Düzelten yok.'),('#1F2A37','7 Aralık','Kriz toplantısı. İşin sahipsiz kaldığı ortaya çıkıyor.')]
assert I['kurye'][8]>3*I['kurye'][7]
s+=sl('Kanıt · Olayların sırası','Küçük bir belirsizlik','üç ayda krize döndü','<div class="tm5">'+''.join(f'<div class="bi" style="--c:{c}"><b>{a}</b>{t}</div>' for c,a,t in T5)+'</div>','build','mailler, ses kaydı 7 aralık.txt')
s+=sl('Bulunan hatalar','Yanlış yapılan','dört iş',f'''<table class="tt r"><tr><th>Ne yanlış yapıldı?</th><th>Kanıtı</th><th>Doğrusu</th></tr><tr><td><b>Görev sözle devredildi</b></td><td>31 Ağustos maili</td><td>Yazılı devir, bir asıl ve bir yedek sorumlu</td></tr><tr><td><b>Liste {I['n']-I['y']} hafta güncellenmedi</b></td><td>cuma listesi.xlsx</td><td>Barkodla kendiliğinden güncellenen stok</td></tr><tr><td><b>Uyarı cevapsız kaldı</b></td><td>6 ve 9 Kasım mailleri</td><td>Haftalık durum notu</td></tr><tr><td><b>İki fatura ikişer kez girildi, {tl(I['dup'])} TL</b></td><td>{' ve '.join(x[0] for x in I['dl'])}</td><td>Muhasebe kontrolü; iki kez ödendi mi, sorulacak</td></tr></table>''','','giderler_son_SON.xlsx, mailler, cuma listesi.xlsx')
s+=sl('Proje','Zamanında','Teslim',f'''<p class="lead3 r">Stok listesini güvenilir hâle getirmek ve siparişleri söz verilen günde teslim etmek. <b>11 Ocak – 26 Şubat 2027.</b></p><div class="hd"><div class="bi"><b>%{rb} → %5 altı</b>Geciken sipariş oranı</div><div class="bi"><b>{tl(I['kurye'][10])} → yaklaşık {tl(sum(I['kurye'][5:8])/3)} TL</b>Aylık acil kurye gideri, yaz ayları seviyesi</div><div class="bi"><b>Her iş, 2 isim</b>Yazılı bir sorumlu ve bir yedek</div></div>''','build','taslak_v2.pdf, ses kaydı 14 aralık.txt, 17 Aralık maili')
ini=lambda n:''.join(x[0] for x in n.split())
s+=sl('Proje · Ekipler','Üç ekip,','yedi kişi','<div class="org"><div class="top r">Nermin Aksoy<span>Müdür, proje sahibi</span></div>'+''.join(f'<div class="tm bi" style="--c:{EC[e[0]]}"><h3>{e[0]}</h3><div class="pp"><i>{ini(e[1])}</i>{e[1]} <small>Başkan</small></div>'+''.join(f'<div class="pp"><i>{ini(m)}</i>{m}</div>' for m in e[2])+f'<p>{e[3]}</p></div>' for e in I['ekip'])+'</div>','build','ses kaydı 14 aralık.txt, taslak_v2.pdf')
pdt=lambda x:DT.date(*reversed([int(q) for q in x.split('.')]));kt=lambda x:f'{pdt(x).day} {["Ocak","Şubat"][pdt(x).month-1]}'
GV=sorted(I['gorev'],key=lambda g:(pdt(g[3]),pdt(g[4])))
s+=sl('Proje · Kişi kişi görevler','Kim, neyi,','ne zamana kadar?','<table class="tt sm r"><tr><th>Sorumlu</th><th>Görev</th><th>Ekip</th><th>Son tarih</th></tr>'+''.join(f'<tr><td><b>{g[2]}</b></td><td>{g[1]}</td><td><span class="pill" style="--c:{EC[g[0]]}"></span>{g[0]}</td><td><b>{kt(g[4])}</b></td></tr>' for g in GV)+'</table>','','görevler taslak.xlsx; raf etiketleme 21 Aralık mailiyle Derya’ya geçti')
def gantt():
    a,z=DT.date(2027,1,11),DT.date(2027,2,26);w,h,L=1180,420,390;X=lambda d:L+(d-a).days/((z-a).days+1)*(w-L);o=f'<svg class="cht" style="height:{h}px" viewBox="0 0 {w} {h}">'
    d=a
    while d<=z:o+=f'<line x1="{X(d):.0f}" x2="{X(d):.0f}" y1="30" y2="{h}" stroke="#D9D3C6"/><text x="{X(d)+5:.0f}" y="19" font-size="15" font-weight="600">{d.day} {["Oca","Şub"][d.month-1]}</text>';d+=DT.timedelta(7)
    for j,g in enumerate(GV):
        y=38+j*42.4;x1,x2=X(pdt(g[3])),X(pdt(g[4])+DT.timedelta(1));o+=f'<text x="0" y="{y+22}" font-size="16.5" font-weight="600">{g[1].replace("Çift faturaların kontrolü ve bütçe takibi","Çift fatura ve bütçe takibi")}</text><g class="gr" style="transition-delay:{j*90}ms;transform-origin:50% 100%"><rect x="{x1:.0f}" y="{y}" width="{x2-x1:.0f}" height="32" rx="9" fill="{EC[g[0]]}"/>'+(f'<text x="{x1+8:.0f}" y="{y+21.5}" font-size="14" font-weight="700" style="fill:#fff">{g[2].split()[0]}</text>')+'</g>'
    return o+'</svg>'
s+=sl('Proje · Takvim','Sayım bitmeden','program kurulmuyor',f'<div class="r">{gantt()}</div>','anim','görevler taslak.xlsx, 17 ve 21 Aralık mailleri')
bt={}
for e,k,v in I['butce']:bt.setdefault(e,[]).append((k,v))
mxb=max(sum(v for _,v in q) for q in bt.values())
s+=sl('Proje · Bütçe',f'{tl(I["top"])} TL,','üst sınırın altında','<div class="two r" style="grid-template-columns:1fr 1.15fr"><div class="pan"><h3>Ekiplere göre</h3>'+''.join(f'<div class="rt" style="grid-template-columns:150px 1fr"><span>{e}</span><i style="--c:{EC[e]};min-width:118px" data-w="{100*sum(v for _,v in q)/mxb:.0f}">{tl(sum(v for _,v in q))}</i></div>' for e,q in bt.items())+f'<p style="margin:0;font-size:17.5px">Üst sınır 110.000 TL. Taslakta {tl(I["top0"])} TL yazıyordu.</p></div><table class="tt"><tr><th>Kalem</th><th>TL</th></tr>'+''.join(f'<tr><td>{k}</td><td>{tl(v)}</td></tr>' for _,k,v in I['butce'])+f'<tr><td><b>Toplam</b></td><td><b>{tl(I["top"])}</b></td></tr></table></div>','anim','taslak_v2.pdf, 18 Aralık maili')
s+=sl('Kontrol','Dosyalar üç yerde','birbiriyle çelişiyordu',f'''<div class="ans2"><div class="bi"><b>Başlangıç</b><s>4 Ocak (taslak)</s><u>→</u><em>11 Ocak (17 Aralık maili)</em></div><div class="bi"><b>Bütçe</b><s>{tl(I['top0'])} TL (taslak)</s><u>→</u><em>{tl(I['top'])} TL (18 Aralık maili)</em></div><div class="bi"><b>Etiketleme</b><s>Cem (görev listesi)</s><u>→</u><em>Derya, Cem izinli (21 Aralık maili)</em></div></div><p class="lead3 r">Yapay zekâ taslağı okuyup geçebilir. <b>Bunu yakalamak sizin işiniz.</b></p>''','build')
s+=sl('Riskler','Proje nerede','takılabilir?','<table class="tt r"><tr><th>Risk</th><th>Belirtisi</th><th>Önlem</th></tr><tr><td><b>Sayım yetişmez</b></td><td>15 Ocak’ta yarısı bitmemişse</td><td>Program kurulumu beklesin, satıştan bir kişi destek versin</td></tr><tr><td><b>Program kullanılmaz</b></td><td>Okutulmayan ürün artıyorsa</td><td>Eğitim ve ilk iki hafta günlük kontrol</td></tr><tr><td><b>Yine sahipsiz iş kalır</b></td><td>Durum notunda boş satır varsa</td><td>Her görevde yazılı yedek isim</td></tr></table>')
s+=sec('03','Gelecek haftaya','Şimdi sıra sizde','Dört şirket, dört kriz, dört proje.')
C4=[(TQ,'Karaincir Gıda','Paketler geri dönüyor. Müşteri ürünü raftan topluyor.'),('#8A5F0C','Rotamavi Tur','En yoğun yaz geçti ama kasada para yok.'),(PU,'Dişpınar Polikliniği','Takvim dolu, gelir düşüyor.'),(CO,'Meşeli Mobilya','Satış artıyor, maaşlar krediyle ödeniyor.')]
s+=sl('Ödev','Dört şirket,','dört ayrı kriz','<div class="co4">'+''.join(f'<div class="bi" style="--c:{c}"><small>{j+1}. Şirket</small><b>{a}</b><span>{t}</span></div>' for j,(c,a,t) in enumerate(C4))+'</div>','build')
s+=sl('Teslim','Haftaya','üç şey istiyorum','<div class="hd"><div class="bi"><b>HTML sunum</b>10–14 slayt. Krizi, kanıtı, projeyi, ekibi, görevleri ve bütçeyi anlatsın.</div><div class="bi"><b>Müdüre e-posta</b>En fazla 150 kelime. Sorun, öneri ve istediğiniz karar.</div><div class="bi"><b>İki yakalama</b>Yapay zekânın yanıldığı ya da eksik bıraktığı iki yer.</div></div>','build')
s+='''<section class="slide" style="justify-content:center">
<p class="endq r" style="font-size:66px;max-width:20ch">Klasör karışık olabilir. <span class="g">Sizin sunumunuz olmayacak.</span></p>
<p class="r" style="font:700 22px Sora;margin-top:24px">Harun Eymen Vural</p>
<p class="r" style="font-size:16px;color:var(--mute);margin-top:-8px">Teşekkürler.</p>
</section>

'''
js+='''/* presentations: click a title, five minutes start */
{let t=null,left=300;const cd=$('cd'),B=[...$('sl').children];const draw=()=>{cd.textContent=Math.floor(left/60)+':'+String(left%60).padStart(2,'0');cd.classList.toggle('run',!!t);cd.classList.toggle('end',left===0)};
const stop=()=>{clearInterval(t);t=null};const go=()=>{stop();left=300;const end=Date.now()+300000;t=setInterval(()=>{left=Math.max(0,Math.ceil((end-Date.now())/1000));if(!left)stop();draw()},250);draw()};
cd.onclick=()=>{if(t){stop();left=300;draw()}else go()};
B.forEach(b=>b.onclick=()=>{if(b.classList.contains('on')){b.classList.remove('on');b.classList.add('done');stop();left=300;draw();return}B.forEach(x=>{if(x.classList.contains('on')){x.classList.remove('on');x.classList.add('done')}});b.classList.remove('done');b.classList.add('on');go()})}

const onEnter=s=>{if(!s.classList.contains('anim'))return;s.classList.remove('go');s.querySelectorAll('.rt i').forEach(x=>x.style.width='0');setTimeout(()=>{s.classList.add('go');s.querySelectorAll('.rt i').forEach(x=>x.style.width=x.dataset.w+'%')},450)};
const h=parseInt(location.hash.slice(1),10);
show(h>0&&h<=S.length?h-1:0,1);
}
</script>
</body>
</html>
'''
(R/'src/body.html').write_text(pre+s+nav+js,encoding='utf-8')
