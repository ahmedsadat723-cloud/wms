import base64, sys
V='v01'; D='2026-12-18'
IT='DARI LARGE SHRIMP TAIL ON PROFESSIONAL 5 X 2 KG'
LP='DARI LARGE SHRIMP PROFESSIONAL 5 X 2 KG'
LW='DARI LARGE SHRIMP PROFESSIONAL WITHOUT TAIL 5 X 2 KG'
def f64(p): return base64.b64encode(open(p,'rb').read()).decode()
FONTS=''.join(f"@font-face{{font-family:Inter;font-weight:{w};src:url(data:font/woff2;base64,{f64(f'package/files/inter-latin-{w}-normal.woff2')}) format('woff2')}}" for w in (400,700,800,900))
FONTS+=''.join(f"@font-face{{font-family:NotoAr;font-weight:{w};src:url(data:font/woff2;base64,{f64(f'ar/package/files/noto-sans-arabic-arabic-{w}-normal.woff2')}) format('woff2')}}" for w in (400,700,800))
BASE=open('base.css').read()
# slot: (cartons, item, prio) ; prio 1 = most likely error, 2 = possible, 0 = other item, None empty
K=1000
C14={'D':[(400,IT,2)]*6,'C':[(800,LP,0)]*3+[(410,IT,1),(400,IT,2)],'B':[(800,LP,0),(800,LP,0),(600,LP,0),(333,LP,0)],'A':[(K,LW,0)]*5}
NOTE={('C14','D',5):'جرد 18/12: 400 (مطبوع 495)',('C14','C',4):'المفروض 400 · Expected 400',('C14','C',5):'البالت الثامن – من هامش الورقة',('C14','B',3):'صنف آخر · 600 (مطبوع 800)'}
for i in range(1,4): NOTE[('C14','C',i)]='صنف آخر – Professional'
for i in (1,2,4): NOTE[('C14','B',i)]='صنف آخر – Professional'
for i in range(1,6): NOTE[('C14','A',i)]='صنف آخر – Without Tail'
CAP={'A':5,'B':4,'C':5,'D':6}
def rack(rk,m):
    rows=''
    for l in 'DCBA':
        n=CAP[l]; sl=m[l]; cnt=sum(1 for s in sl if s)
        boxes=''
        for i in range(1,n+1):
            s=sl[i-1] if i-1<len(sl) else None
            note=NOTE.get((rk,l,i),'')
            if s is None:
                cls='bsl big empty'; it=''; q=''; tag='<span class="tk2"></span>'
            else:
                q=f'{s[0]:,}'; it=s[1]
                cls='bsl big'+(' p1' if s[2]==1 else ' p2' if s[2]==2 else ' oth')
                tag={1:'<span class="pr pr1">① الأرجح</span>',2:'<span class="pr pr2">②</span>',0:'<span class="pr pr0">≠ صنف آخر</span>'}[s[2]]+'<span class="tk2 on">✔</span>'
            boxes+=f'''<div class="{cls}"><div class="hd"><span class="no">{rk}-{l}-{i}</span>{tag}</div>
<span class="ln it" dir="ltr"><b>Item</b><i class="v it">{it}</i></span>
<span class="ln q" dir="ltr"><b>Cartons</b><i class="v">{q}</i><b class="rc">Recount</b><i></i></span>
</div>'''
        rows+=f'''<div class="blvl{' ground' if l=='A' else ''}" style="flex:{1 if l=='A' else 1.22}"><div class="lt"><b>{rk}-{l}</b><small>{'أرضي · Floor' if l=='A' else 'مستوى · Level'}<br>{n} أماكن · {n} places</small><span class="cnt">عدد الطبالي · Pallets <u>{cnt}</u></span></div><div class="bslots" style="grid-template-columns:repeat({n},minmax(0,1fr))">{boxes}</div></div>'''
    tot=sum(s[0] for l in m for s in m[l] if s and s[1]==IT); pal=sum(1 for l in m for s in m[l] if s and s[1]==IT)
    return f'''<section class="bpage"><div class="bph"><div class="code"><b>{rk}</b><span>الراك · Rack</span></div>
<div class="ttl"><div class="t1">نموذج تسجيل الراك – يدوي · كرتون</div><div class="t2">Rack recording form — manual · Cartons · Dry store · Al-Munajem Foods</div></div>
<div class="flds"><span>التاريخ · Date<i class="v">18/12/2026</i></span><span>المسجّل · By<i class="v">Ahmed Sadat</i></span><span>Main item (EN)<i class="v sm">{IT}</i></span><span>إجمالي الطبالي · Total pallets<i class="v" style="font-size:8.5pt">{pal} / {tot:,}</i></span></div></div>
<div class="strip"><span>استلام المورد للصنف · Supplier receipts <b>3,200</b></span><span>الموجود على C14 · Count <b>3,210</b></span><span>الفرق · Diff <b class="up">+10 زيادة مورد</b></span><span class="lg"><span class="pr pr1">① الأرجح</span> <span class="pr pr2">②</span> احتمال الخطأ · Error likelihood <span class="pr pr0">≠</span> صنف آخر</span></div>
<div class="bframe">{rows}</div>
<div class="floor" style="display:flex;justify-content:space-between;font-size:7pt;color:var(--mut)"><span>◀ الواجهة · Front (P1)</span><span>الأرض · Floor</span><span>الخلف · Back ▶</span></div>
<div class="bfoot"><span>ملاحظات · Notes<i></i></span><span>الرافعة · Forklift: ARMAN<i></i></span><span>التوقيع · Signature<i></i></span></div></section>'''
SUM=f'''<section class="bpage sum"><div class="bph"><div class="code"><b>C14</b><span>الصنف · Item</span></div>
<div class="ttl"><div class="t1">نموذج تسجيل الراك – ملخص الصنف والمطابقة</div><div class="t2">Item summary & receiving match · {IT}</div></div>
<div class="flds"><span>التاريخ · Date<i class="v">18/12/2026</i></span><span>المسجّل · By<i class="v">Ahmed Sadat</i></span><span>المورد · Supplier<i class="v sm">Easternpak</i></span><span>الحالة · Status<i class="v ok">مطابق ✔ Matched</i></span></div></div>
<div class="grid">
<div class="box"><h3>1 · استلام المورد حسب المستندات · Supplier receipts (documents)</h3>
<table><thead><tr><th>المستند · Document</th><th>المورد · Supplier</th><th>التاريخ · Date</th><th>تفصيل البالتات · Pallets</th><th>بالت</th><th>كرتون · Ctn</th></tr></thead><tbody>
<tr><td dir="ltr">Invoice CRL22616047<br><small>Manifest 577134</small></td><td>Easternpak</td><td>15/11/2026</td><td dir="ltr">6×500 + 200</td><td>7</td><td><b>3,200</b></td></tr>
</tbody><tfoot><tr><td colspan="4">الإجمالي · Total</td><td>7</td><td>3,200</td></tr></tfoot></table>
<p class="hint">اسم الصنف في الفاتورة LARGE SHRIMP TAIL ON PROFESSIONAL 5 X 2 KG · في ملف الاستلام مكتوب «LARGE SHRIMP PROFESSIONAL» ويُصحح.</p></div>
<div class="box"><h3>2 · الموجود على الراك حسب الورقة النهائية · Rack count (final sheet)</h3>
<table><thead><tr><th>المستوى · Level</th><th>المواقع · Locations</th><th>تفصيل · Detail</th><th>بالت</th><th>كرتون · Ctn</th></tr></thead><tbody>
<tr><td><b>C14-D</b></td><td dir="ltr">D-1 … D-6</td><td dir="ltr">6×400</td><td>6</td><td><b>2,400</b></td></tr>
<tr><td><b>C14-C</b></td><td dir="ltr">C-4 · C-5</td><td dir="ltr">410 + 400</td><td>2</td><td><b>810</b></td></tr>
</tbody><tfoot><tr><td colspan="3">الإجمالي · Total = 7×400 + 410</td><td>8</td><td>3,210</td></tr></tfoot></table>
<p class="hint">تعديلات 18/12: D-5 من 495 إلى 400 · C-4 = 410 · البالت الثامن في C-5 (المستوى C صار 5 بالتات). باقي C14 أصناف أخرى (Professional وWithout Tail) خارج الحساب.</p></div>
<div class="box res"><h3>3 · النتيجة · Result</h3>
<div class="kp"><div><small>المستلم · Received</small><b>3,200</b></div><div><small>المعدود · Counted</small><b>3,210</b></div><div class="up"><small>زيادة المورد · Supplier excess</small><b dir="ltr">+10</b></div><div><small>النسبة · Rate</small><b>0.31%</b></div></div>
<p>الصنف <b>مطابق ✔</b> · الزيادة مقبولة وتُسجّل «زيادة من المورد» ولا تُحسب خطأ مخزن.</p></div>
<div class="box"><h3>4 · احتمالية مكان الخطأ · Where is the +10?</h3>
<table class="pt"><thead><tr><th>#</th><th>الموقع · Location</th><th>السبب · Why</th><th>المتوقع</th><th>إعادة العد · Recount</th></tr></thead><tbody>
<tr><td><span class="pr pr1">①</span></td><td dir="ltr"><b>C14-C-4</b></td><td>قص 6 بالتات من 500 إلى 400 ينزّل 600، ومع بالت الـ 200 = 800 = بالتين 400 · كل الثمانية المفروض 400، والمعدود 410</td><td><b>400</b></td><td class="w"></td></tr>
<tr><td><span class="pr pr2">②</span></td><td>أحد بالتات الـ 400 (7 بالتات)</td><td>زيادة 10 كراتين لا تظهر في ارتفاع البالت – تُكشف بعدّ الطبقات</td><td><b>400</b></td><td class="w"></td></tr>
<tr><td><span class="pr pr2">③</span></td><td dir="ltr"><b>C14-D-5</b></td><td>كان مطبوعاً 495 وصُحح إلى 400 – يُتأكد منه</td><td><b>400</b></td><td class="w"></td></tr>
</tbody></table></div>
</div>
<div class="bfoot"><span>ملاحظات · Notes<i></i></span><span>الرافعة · Forklift: ARMAN<i></i></span><span>التوقيع · Signature<i></i></span></div></section>'''
EXTRA='''
body{font-family:Inter,NotoAr,"Segoe UI",Tahoma,"DejaVu Sans",sans-serif;-webkit-print-color-adjust:exact;print-color-adjust:exact}
@page{size:A4 landscape;margin:0}
.pages{display:flex;flex-direction:column;align-items:center;gap:8mm;padding:8mm 0}
.code{background:var(--acc);color:#fff;border-radius:3mm;min-width:44mm;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:2mm 4mm}
.code b{font-size:30pt;letter-spacing:1px;line-height:1;direction:ltr}.code span{font-size:8.5pt;opacity:.85;margin-top:1mm}
.sum .code b{font-size:20pt}
.ttl{flex:1;display:flex;flex-direction:column;justify-content:center}.ttl .t1{font-size:15pt;font-weight:800;white-space:nowrap}.ttl .t2{font-size:10pt;color:var(--mut);direction:ltr;text-align:right}
.bph .flds i.v{font-style:normal;font-weight:800;color:var(--ink);font-size:9.5pt;padding:0 1mm;height:auto;direction:ltr;text-align:center}.bph .flds i.v.sm{font-size:7pt}.bph .flds i.ok{color:#1b7f3b}
.bsl.big .ln i.v{font-style:normal;font-weight:800;color:var(--ink);font-size:9pt;height:auto;line-height:1.1;padding-bottom:.3mm;text-align:center}
.bsl.big .ln i.v.it{font-size:5.9pt;white-space:normal;text-align:left;line-height:1.15}
.bsl.big .ln .rc{font-size:6.4pt;color:var(--mut);font-weight:700}
.bsl .nt{font-size:6.2pt;font-weight:800;color:#b42318;text-align:center}
.bsl.p1{border:0.9mm solid #c0392b;background:#fdecea}.bsl.p2{background:#f3f7fc}.bsl.oth{background:repeating-linear-gradient(45deg,#fff,#fff 2mm,#eef0f3 2mm,#eef0f3 4mm);border-style:dashed}.bsl.oth .v{color:#5b6475!important}.pr0{background:#6d28d9!important;color:#fff!important}.bsl.oth{border:0.7mm dashed #6d28d9!important;background:repeating-linear-gradient(45deg,#fff,#fff 2mm,#ede9fe 2mm,#ede9fe 4mm)!important}.bw .pr0{background:#000!important}.bw .bsl.oth{border-color:#000!important;background:repeating-linear-gradient(45deg,#fff,#fff 2mm,#ddd 2mm,#ddd 4mm)!important}
.bsl.empty{background:#fff}
.tk2.on{display:inline-flex;align-items:center;justify-content:center;font-size:8pt;font-weight:900;color:#1b7f3b}
.pr{display:inline-block;border-radius:2mm;padding:0 1.4mm;font-size:6.4pt;font-weight:900;line-height:1.5;white-space:nowrap}
.pr1{background:#c0392b;color:#fff}.pr2{background:#0f4c81;color:#fff}.pr0{background:#8a94a6;color:#fff}
.strip{display:flex;gap:5mm;align-items:center;justify-content:space-between;background:#eef2f7;border:0.4mm solid var(--line);border-radius:2mm;padding:1.4mm 3mm;font-size:8.5pt}
.strip b{font-size:10.5pt}.strip .up,.kp .up b{color:#1b7f3b}.strip .lg{font-size:7.5pt;color:var(--mut)}
.grid{flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:auto auto;gap:4mm;min-height:0}
.box{border:0.45mm solid #9aa7b8;border-radius:2mm;padding:2.5mm 3mm;display:flex;flex-direction:column;gap:2mm}
.box h3{margin:0;font-size:10.5pt;font-weight:800;border-bottom:0.6mm solid var(--acc);padding-bottom:1mm}
table{border-collapse:collapse;width:100%;font-size:8.5pt}th{background:var(--ink);color:#fff;font-weight:700;padding:1.3mm;font-size:7.5pt}
td{border-bottom:0.3mm solid var(--line);padding:1.3mm;text-align:center}tfoot td{font-weight:900;border-top:0.6mm solid var(--ink);border-bottom:0;font-size:9.5pt}
td small{color:var(--mut);font-size:6.5pt}.hint{margin:0;font-size:7.5pt;color:var(--mut)}
.pt td:nth-child(3){text-align:right;font-size:7.8pt}.pt td.w{width:24mm;border:0.4mm solid #14213d;background:#fff}
.kp{display:grid;grid-template-columns:repeat(4,1fr);gap:2mm}.kp div{border:0.4mm solid var(--line);border-radius:2mm;text-align:center;padding:2mm}.kp small{display:block;font-size:7.5pt;color:var(--mut)}.kp b{font-size:17pt}
.res p{margin:0;font-size:9.5pt}
/* black & white */
.blvl .lt .cnt u{font-weight:900;font-size:10pt;text-align:center;line-height:6mm}
.bw .bpage *{color:#000!important}.bw .code{background:#000!important}.bw .code *{color:#fff!important}
.bw .bsl.p1{background:#fff;border:1.1mm solid #000}.bw .bsl.p2,.bw .strip{background:#fff}.bw .pr1{background:#000}.bw .pr1,.bw .pr2,.bw .pr0{color:#fff!important}.bw .pr2{background:#fff;color:#000!important;border:0.4mm solid #000}.bw .pr0{background:#777}
.bw th{background:#000;color:#fff!important}.bw .blvl .lt{background:#fff}.bw .box h3{border-color:#000}
@media print{.pages{padding:0;gap:0}.bpage{box-shadow:none;break-after:page}.bpage:last-child{break-after:auto}}
'''
for mode in ('Color','BW'):
    html=f'''<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><!-- VERSION: {V} | {D} -->
<title>Rack Form · Large Shrimp Tail On Professional · C14 · {V} {D}</title>
<style>:root{{--ink:#14213d;--mut:#5b6475;--line:#c9d1de;--bg:#eef2f7;--acc:#0f4c81}}*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink)}}{FONTS}{BASE}{EXTRA}</style></head>
<body class="{'bw' if mode=='BW' else ''}"><div class="pages">{SUM}{rack('C14',C14)}</div></body></html>'''
    open(f'Rack_Form_Large_Shrimp_Tail_On_C14_{V}_{D}_{mode}.html','w').write(html)
print('ok')
