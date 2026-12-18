import base64, sys
V='v01'; D='2026-12-18'
IT='DARI SHREDDED CHEESE 8 X 450 G'
def f64(p): return base64.b64encode(open(p,'rb').read()).decode()
FONTS=''.join(f"@font-face{{font-family:Inter;font-weight:{w};src:url(data:font/woff2;base64,{f64(f'package/files/inter-latin-{w}-normal.woff2')}) format('woff2')}}" for w in (400,700,800,900))
FONTS+=''.join(f"@font-face{{font-family:NotoAr;font-weight:{w};src:url(data:font/woff2;base64,{f64(f'ar/package/files/noto-sans-arabic-arabic-{w}-normal.woff2')}) format('woff2')}}" for w in (400,700,800))
BASE=open('base.css').read()
# slot: (cartons, item, prio) ; prio 1 = most likely error, 2 = possible, 0 = other item, None empty
K=1000
B19={'E':[(400,IT,2)]*6,'D':[(800,IT,2)]+[(400,IT,2)]*4+[(250,IT,2)],'C':[(800,IT,2)]*4+[(600,IT,1.5)],'B':[(325,IT,1)],'A':[]}
NOTE={('B19','D',6):'جرد 18/12: موجود (كان مشطوباً)',('B19','B',1):'لو 350 يطابق تماماً',('B19','C',5):'لو 625 يطابق'}
CAP={'A':6,'B':6,'C':6,'D':6,'E':6}
def rack(rk,m):
    rows=''
    for l in 'EDCBA':
        n=CAP[l]; sl=m[l]; cnt=sum(1 for s in sl if s)
        boxes=''
        for i in range(1,n+1):
            s=sl[i-1] if i-1<len(sl) else None
            note=NOTE.get((rk,l,i),'')
            if s is None:
                cls='bsl big empty'; it=''; q=''; tag='<span class="tk2"></span>'
            else:
                q=f'{s[0]:,}'; it=s[1]
                cls='bsl big'+(' p1' if s[2]==1 else ' p15' if s[2]==1.5 else ' p2' if s[2]==2 else ' oth')
                tag={1:'<span class="pr pr1">① الأرجح</span>',1.5:'<span class="pr pr15">②</span>',2:'<span class="pr pr2">③</span>',0:'<span class="pr pr0">≠ صنف آخر</span>'}[s[2]]+'<span class="tk2 on">✔</span>'
            boxes+=f'''<div class="{cls}"><div class="hd"><span class="no">{rk}-{l}-{i}</span>{tag}</div>
<span class="ln it" dir="ltr"><b>Item</b><i class="v it">{it}</i></span>
<span class="ln q" dir="ltr"><b>Qty</b><i class="v">{q}</i><b class="rc">Recount</b><i></i></span>
</div>'''
        rows+=f'''<div class="blvl{' ground' if l=='A' else ''}" style="flex:{1 if l=='A' else 1.22}"><div class="lt"><b>{rk}-{l}</b><small>{'أرضي · Floor' if l=='A' else 'مستوى · Level'}<br>{n} أماكن · {n} places</small><span class="cnt">عدد الطبالي · Pallets <u>{cnt}</u></span></div><div class="bslots" style="grid-template-columns:repeat({n},minmax(0,1fr))">{boxes}</div></div>'''
    tot=sum(s[0] for l in m for s in m[l] if s and s[1]==IT); pal=sum(1 for l in m for s in m[l] if s and s[1]==IT)
    return f'''<section class="bpage"><div class="bph"><div class="code"><b>{rk}</b><span>الراك · Rack</span></div>
<div class="ttl"><div class="t1">نموذج تسجيل الراك – يدوي · كرتون وبلاستيك</div><div class="t2">Rack recording form — manual · Cartons &amp; plastic · Dry store · Al-Munajem Foods</div></div>
<div class="flds"><span>التاريخ · Date<i class="v">18/12/2026</i></span><span>المسجّل · By<i class="v">Ahmed Sadat</i></span><span>Main item (EN)<i class="v sm">{IT}</i></span><span>إجمالي الطبالي · Total pallets<i class="v" style="font-size:8pt;min-width:16mm">{pal} / {tot:,}</i></span></div></div>
<div class="strip"><span>استلام المورد للصنف · Supplier receipts <b>9,200</b></span><span>الموجود على B19 · Count <b>9,175</b></span><span>الفرق · Diff <b class="dn">−25 نقص جرد</b></span><span class="lg"><span class="pr pr1">① الأرجح</span> <span class="pr pr15">②</span> <span class="pr pr2">③</span> احتمال الخطأ · Error likelihood</span></div>
<div class="bframe">{rows}</div>
<div class="floor" style="display:flex;justify-content:space-between;font-size:7pt;color:var(--mut)"><span>◀ الواجهة · Front (P1)</span><span>الأرض · Floor</span><span>الخلف · Back ▶</span></div>
<div class="bfoot"><span>ملاحظات · Notes<i></i></span><span>الرافعة · Forklift: ARMAN<i></i></span><span>التوقيع · Signature<i></i></span></div></section>'''
SUM=f'''<section class="bpage sum"><div class="bph"><div class="code"><b>B19</b><span>الصنف · Item</span></div>
<div class="ttl"><div class="t1">نموذج تسجيل الراك – ملخص الصنف والمطابقة</div><div class="t2">Item summary & receiving match · {IT}</div></div>
<div class="flds"><span>التاريخ · Date<i class="v">18/12/2026</i></span><span>المسجّل · By<i class="v">Ahmed Sadat</i></span><span>المورد · Suppliers<i class="v sm">Easternpak · Future</i></span><span>الحالة · Status<i class="v" style="color:#b42318">نقص جرد − لحين التأكد</i></span></div></div>
<div class="grid">
<div class="box"><h3>1 · استلام المورد حسب المستندات · Supplier receipts (documents)</h3>
<table><thead><tr><th>المستند · Document</th><th>المورد · Supplier</th><th>التاريخ · Date</th><th>تفصيل البالتات · Pallets</th><th>بالت</th><th>كرتون · Ctn</th></tr></thead><tbody>
<tr><td dir="ltr">Invoice CRL22616043<br><small>Manifest 577128</small></td><td>Easternpak</td><td>19/11/2026</td><td dir="ltr">8×500 + 250</td><td>9</td><td><b>4,250</b></td></tr>
<tr><td dir="ltr">DN 206277/1</td><td>Future</td><td>16/11/2026</td><td dir="ltr">4×1000 + 950</td><td>5</td><td><b>4,950</b></td></tr>
</tbody><tfoot><tr><td colspan="4">الإجمالي · Total (12 كامل + كسر 250 و950)</td><td>14</td><td>9,200</td></tr></tfoot></table>
<p class="hint">أمر الشراء: Easternpak 4,000 (المستلم 4,250 · بزيادة +250) · Future 4,000 (المستلم 4,950 · بزيادة +950) · المورد سلّم كامل والنقص في الراك.</p></div>
<div class="box"><h3>2 · ورقة العدّ 18/12 · Count sheet</h3>
<table><thead><tr><th>المستوى · Level</th><th>تفصيل · Detail</th><th>بالت</th><th>كرتون · Ctn</th></tr></thead><tbody>
<tr><td><b>B19-E</b></td><td dir="ltr">6×400</td><td>6</td><td>2,400</td></tr>
<tr><td><b>B19-D</b></td><td dir="ltr">4×400 + 800 + 250</td><td>6</td><td>2,650</td></tr>
<tr><td><b>B19-C</b></td><td dir="ltr">4×800 + 600</td><td>5</td><td>3,800</td></tr>
<tr><td><b>B19-B</b></td><td dir="ltr">325</td><td>1</td><td>325</td></tr>
<tr><td><b>B19-A</b></td><td>فاضي · Empty</td><td>0</td><td>0</td></tr>
</tbody><tfoot><tr><td colspan="2">الإجمالي · Total</td><td>18</td><td>9,175</td></tr></tfoot></table>
<p class="hint">بالت 250 في B19-D كان مشطوباً بالورقة، وأكّد أحمد وجوده 18/12 · أسماء المستويات C وD كانت معدّلة بالقلم في نموذج 16/12.</p></div>
<div class="box res"><h3>3 · النتيجة · Result</h3>
<div class="kp"><div><small>المستلم · Received</small><b>9,200</b></div><div><small>المعدود · Counted</small><b>9,175</b></div><div><small>نقص جرد · Count shortage</small><b class="dn" dir="ltr">−25</b></div><div><small>النسبة · Rate</small><b>0.27%</b></div></div>
<p><b class="dn">نقص جرد −25</b> · معتمد لحين التأكد بالعدّ · كان −275 قبل إضافة بالت 250.</p></div>
<div class="box"><h3>4 · احتمالية مكان النقص · Where are the −25?</h3>
<table class="pt"><thead><tr><th>#</th><th>الموقع · Location</th><th>السبب · Why</th><th>المتوقع</th><th>إعادة العد · Recount</th></tr></thead><tbody>
<tr><td><span class="pr pr1">①</span></td><td dir="ltr"><b>B19-B-1</b></td><td>بالت تجميع بواقي القص (325)</td><td><b>350</b></td><td class="w"></td></tr>
<tr><td><span class="pr pr15">②</span></td><td dir="ltr"><b>B19-C-5</b></td><td>بالت كسر (600)</td><td><b>625</b></td><td class="w"></td></tr>
<tr><td><span class="pr pr2">③</span></td><td>أحد بالتات الـ 400 أو الـ 800</td><td>نقص 25 كرتونة لا يظهر في ارتفاع البالت</td><td><b>400 / 800</b></td><td class="w"></td></tr>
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
.bph .flds i.v{font-style:normal;font-weight:800;color:var(--ink);font-size:9.5pt;padding:0 1mm;height:auto;direction:ltr;text-align:center}.bph .flds i.v.sm{font-size:7pt;white-space:normal;line-height:1.15;min-width:0}.bph .flds span{min-width:0}.bph .flds i.ok{color:#1b7f3b}
.bsl.big .ln i.v{font-style:normal;font-weight:800;color:var(--ink);font-size:9pt;height:auto;line-height:1.1;padding-bottom:.3mm;text-align:center}
.bsl.big .ln i.v.it{font-size:5.9pt;white-space:normal;text-align:left;line-height:1.15}
.bsl.big .ln .rc{font-size:6.4pt;color:var(--mut);font-weight:700}
.bsl .nt{font-size:6.2pt;font-weight:800;color:#b42318;text-align:center}
.bsl.p1{border:0.9mm solid #c0392b;background:#fdecea}.bsl.p2{background:#f3f7fc}.bsl.oth{background:repeating-linear-gradient(45deg,#fff,#fff 2mm,#eef0f3 2mm,#eef0f3 4mm);border-style:dashed}.bsl.oth .v{color:#5b6475!important}.pr0{background:#6d28d9!important;color:#fff!important}.bsl.oth{border:0.7mm dashed #6d28d9!important;background:repeating-linear-gradient(45deg,#fff,#fff 2mm,#ede9fe 2mm,#ede9fe 4mm)!important}.bw .pr0{background:#000!important}.bw .bsl.oth{border-color:#000!important;background:repeating-linear-gradient(45deg,#fff,#fff 2mm,#ddd 2mm,#ddd 4mm)!important}
.bsl.empty{background:#fff}
.tk2.on{display:inline-flex;align-items:center;justify-content:center;font-size:8pt;font-weight:900;color:#1b7f3b}
.pr{display:inline-block;border-radius:2mm;padding:0 1.4mm;font-size:6.4pt;font-weight:900;line-height:1.5;white-space:nowrap}
.pr1{background:#c0392b;color:#fff}.pr2{background:#0f4c81;color:#fff}.pr0{background:#8a94a6;color:#fff}.pr15{background:#d97706;color:#fff}.bsl.p15{border:0.8mm solid #d97706;background:#fff7ed}.bw .pr15{background:#555;color:#fff!important}.bw .bsl.p15{background:#fff;border:0.8mm dashed #000}.dn{color:#b42318}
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
<title>Rack Form · Shredded Cheese 8x450 G · B19 · {V} {D}</title>
<style>:root{{--ink:#14213d;--mut:#5b6475;--line:#c9d1de;--bg:#eef2f7;--acc:#0f4c81}}*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink)}}{FONTS}{BASE}{EXTRA}</style></head>
<body class="{'bw' if mode=='BW' else ''}"><div class="pages">{SUM}{rack('B19',B19)}</div></body></html>'''
    open(f'Rack_Form_Shredded_Cheese_8x450G_B19_{V}_{D}_{mode}.html','w').write(html)
print('ok')
