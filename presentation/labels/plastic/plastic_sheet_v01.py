import base64,html
from playwright.sync_api import sync_playwright
E=html.escape
F=lambda n:base64.b64encode(open('/home/claude/b/cairo/package/files/'+n,'rb').read()).decode()
R=[("DARI FROZEN SHRIMP JUMBO 400 G","D11-E",74,3,"رول · 24+24+26",48,2,"<bdi>D11-E-1</bdi>: Large مشطوبة ← Jumbo · ابحث عن بالت 26 رول<br><bdi>D11-A-1</bdi> (18 رول) بدون اسم صنف"),
("DARI FROZEN SHRIMP LARGE 400 G","D11-D",72,3,"رول · 3×24",48,2,"بالت ثالث 24 رول غير مسجل"),
("DARI FROZEN SHRIMP MEDIUM 400 G","D11-C",72,3,"رول · 3×24",48,2,"بالت ثالث 24 رول غير مسجل"),
("DARI BREADED SHRIMP REGULAR 750 G","D11-B",66,3,"رول · 3×22",50,2,"<bdi>D11-B-1</bdi> = 26 · <bdi>B-2</bdi> = 24 · بالت ثالث غير مسجل"),
("DARI PRO SHRIMP JUMBO TAIL ON 2 KG","D12-E · D12-D",50,3,"رول",96,4,"<bdi>D12-D</bdi>: Large مشطوبة ← Jumbo وكلمة مشطوبة قبل ON tail<br>لو <bdi>D12-D</bdi> = Jumbo No Tail (40) يصير الفرق <b>+6</b>"),
("DARI PRO SHRIMP LARGE TAIL ON 2 KG","D12-C",56,3,"رول",48,2,"بالت ثالث 8 رول غير مسجل"),
("DARI PRO SHRIMP MEDIUM TAIL ON 2 KG","D12-B",58,3,"رول",48,2,"بالت ثالث 10 رول غير مسجل"),
("DOUX CHICKEN STRIPS CHEESE 700 G","D13-E",62,3,"رول",62,3,"—"),
("DOUX CHICKEN BREADED NUGGETS 700 G","D13-D",64,3,"رول",64,3,"—"),
("DOUX TENDER CHICKEN BREAST 1 KG","D13-C",77,4,"رول",77,4,"—"),
("DOUX TENDER CHICKEN BREAST 2 KG","D13-B",56,3,"رول",56,3,"—"),
("DOUX BREADED CHICKEN TENDER 1 KG","D13-A",54,2,"رول",54,3,"—"),
("DARI TENDER CHICKEN BREAST 2 KG","D14-E · D · C · B-5",373,16,"رول",373,16,"<bdi>D14-E-4</bdi> الرقم غير واضح – اعتُمد 24"),
("DARI TENDER CHICKEN BREAST 1 KG","D14-B-1 → B-4",88,4,"رول",88,4,"—"),
("DARI PRO TENDER CHICKEN BREAST 2 KG","D14-A",108,5,"رول",108,5,"—"),
("CELLULOSE CASINGS SMALL CALIBER 701519086","D3",521,31,"كرتون · Redachem DN-023626",502,25,"<bdi>D3-A-4</bdi> و<bdi>A-5</bdi> بدون عدد (المفروض مجموعهما 19)<br>تأكد من <bdi>D3-A-1</bdi> (09) و<bdi>A-3</bdi> (17)"),
("VINYL GLOVES (BLUE) XL 50 + L 10","—",60,1,"كرتون · Sunpack DN-0740",60,1,"حدد الموقع")]
ROLLS=15
NOT=[("BOTTOM WEB PA/PE CLR PLN 300M",306,7),("DARI PRO CHICKEN STRIPS CALIBRATED 1 KG",66,3),("DARI PRO FORMED NUGGETS 1 KG",68,3),("DARI PRO SHRIMP MEDIUM 2 KG NO TAIL",42,2),("DARI PRO SHRIMP JUMBO 2 KG NO TAIL",40,2),("STRETCH FILM 17MIC X 50CM",2400,12),("SHRINK FILM 52CM X 40µ",425,12),("SHRINK FILM 57CM X 20µ",302,6)]
BAG=[("أصفر · Yellow",1076.75,47,"24 + 23"),("أخضر · Green",1067.70,47,"23 + 24"),("أحمر · Red",232.60,10,"10"),("أزرق · Blue",232.50,10,"10")]
rows=[];tr=tk=ok=0;INV=[];SH=[]
for i,(n,l,rq,rp,de,kq,kp,ch) in enumerate(R,1):
    d=kq-rq;st='ok' if d==0 else 'short' if d<0 else 'over'
    if i<=ROLLS: tr+=rq;tk+=kq;INV.append(max(d,0));SH.append(min(d,0))
    vc,vl={'ok':('ok','مطابق'),'short':('short','نقص جرد'),'over':('inv','زيادة جرد')}[st]
    ok+=vc=='ok'
    lab={'ok':'✔ مطابق','short':'✖ ناقص','over':'▲ زيادة'}[st]
    rows.append(f'<tr class="{st}"><td>{i}</td><td class="n">{E(n)}</td><td>{l}</td><td class="q">{rq:,}</td><td>{rp}</td><td class="sm">{de}</td><td class="q">{kq:,}</td><td>{kp}</td><td class="q d">{"0" if d==0 else f"{d:+,}"}</td><td class="s">{lab}</td><td class="q sp">—</td><td class="v {vc}">{vl}</td><td class="sm">{ch}</td></tr>')
    if i==ROLLS: rows.append(f'<tr><td colspan="3" style="background:#d9e1f2;font-weight:700">إجمالي الرولات · Rolls total</td><td class="q" style="background:#d9e1f2">{tr:,}</td><td style="background:#d9e1f2"></td><td style="background:#d9e1f2"></td><td class="q" style="background:#d9e1f2">{tk:,}</td><td style="background:#d9e1f2"></td><td class="q d" style="background:#d9e1f2">{tk-tr:+,}</td><td colspan="4" style="background:#d9e1f2;font-size:7pt">الأصناف التالية بالكرتون · Cartons below</td></tr>')
assert (tr,tk,sum(INV),sum(SH))==(1330,1268,46,-108),(tr,tk,sum(INV),sum(SH))
nrows=''.join(f'<tr><td>{i}</td><td class="n">{n}</td><td class="q">{q:,}</td><td>{p}</td><td class="sm">مستلم · لا يوجد موقع في نماذج الراك المستلمة (D3 · D11 → D14) · مطلوب تحديد الموقع</td></tr>' for i,(n,q,p) in enumerate(NOT,1))
CW=23.25
brows=''.join(f'<tr class="{"ok" if round(kg/CW)==c else "over"}"><td>{i}</td><td>{n}</td><td class="q">{kg:,.2f}</td><td class="q">{c}</td><td class="sm" style="text-align:center">{sp}</td><td class="q">{kg/c:.2f}</td><td class="q">{round(kg/CW)}</td><td class="q d">{(lambda x:"0" if x==0 else f"{x:+d}")(c-round(kg/CW))}</td><td class="s">{"✔ مطابق" if round(kg/CW)==c else "▲ زيادة تقديرية"}</td></tr>' for i,(n,kg,c,sp) in enumerate(BAG,1))
ff=''.join("@font-face{font-family:Cairo;font-weight:%d;src:url(data:font/woff2;base64,%s)%s}"%(w,F(f'cairo-{s}-{w}-normal.woff2'),';unicode-range:U+0600-06FF,U+FB50-FDFF,U+FE70-FEFF' if s=='arabic' else '') for s in('latin','arabic') for w in(400,700))
doc='<!DOCTYPE html><!-- VERSION: v01 | 2026-12-19 --><html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>Plastic Gaps</title><style>'+ff+'''
@page{size:A4 landscape;margin:8mm} *{margin:0;padding:0;box-sizing:border-box}
body{font-family:Cairo,Arial;font-size:8.5pt;color:#111;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.hd{display:flex;align-items:center;gap:5mm;border-bottom:1mm solid #222;padding-bottom:2mm;margin-bottom:2.5mm}
.bd{background:#222;color:#fff;border-radius:2mm;padding:1mm 4mm;font-size:16pt;font-weight:700;white-space:nowrap;direction:ltr}
h1{font-size:14pt} h2{font-size:8.5pt;font-weight:400;color:#444}
.kp{display:flex;gap:3mm;margin-bottom:2.5mm} .kp div{flex:1;border:.4mm solid #222;border-radius:1.5mm;padding:1mm 3mm}
.kp span{white-space:nowrap} .kp b{font-size:12pt;display:block;direction:ltr;text-align:right} .kp span{font-size:7pt;color:#444}
body{padding:0 .4mm} table{width:100%;border-collapse:collapse} tr{break-inside:avoid} th,td{border:.3mm solid #777;padding:.5mm 1mm;line-height:1.25;text-align:center;vertical-align:middle}
th{background:#1f3864;color:#fff;font-size:7.5pt;line-height:1.2} td.n{text-align:left;direction:ltr;font-weight:700;font-size:7.2pt}
td.q{font-weight:700;font-size:9pt;white-space:nowrap} td.d{font-size:10pt;direction:ltr} td.sm{font-size:6.6pt;text-align:right}
td.s{white-space:nowrap} tr.ok td.s{background:#c6efce;color:#006100;font-weight:700} tr.short td.s{background:#ffc7ce;color:#9c0006;font-weight:700} tr.over td.s{background:#ffeb9c;color:#7a5a00;font-weight:700}
tr.short td.d{color:#9c0006} td.sp{color:#006100} td.v{font-weight:700;font-size:7.6pt;white-space:nowrap;line-height:1.25} td.v small{display:block;font-weight:400;font-size:6.2pt;color:#333} td.v.ok,td.v.sup{background:#c6efce;color:#006100} td.v.inv{background:#ffeb9c;color:#7a5a00} td.v.short{background:#ffc7ce;color:#9c0006} .kp div.g b{color:#006100} .kp div.y b{color:#7a5a00} .kp div.r b{color:#9c0006} tr.over td.d{color:#7a5a00} tr.ok td.d{color:#006100}
tfoot{display:table-row-group} tfoot td{background:#d9e1f2;font-weight:700} h3{font-size:10pt;margin:3mm 0 1.5mm;color:#1f3864}
.nt{font-size:7.2pt;margin-top:2mm;line-height:1.5} .sig{display:flex;justify-content:space-between;margin-top:4mm;font-size:8pt} .sig i{display:inline-block;width:45mm;border-bottom:.3mm solid #555}
</style></head><body>'''+f'''
<div class="hd"><div class="bd">D · Plastic</div><div><h1>ورقة الناقص والأخطاء – البلاستيك ومواد التغليف · مطابقة الاستلام مع الراكات</h1>
<h2>Shortages &amp; discrepancies – Plastic rolls &amp; packaging · Received vs. on racks · المصدر: نماذج الراك اليدوية D3 · D11 → D14 (19/12/2026) + ملف استلام البلاستيك 08/12 + ملف استلام مواد التغليف · الحكم على الرول (والكرتون للأغلفة والقفازات)</h2></div></div>
<div class="kp"><div><span>المستلم رولات · Received</span><b>{tr:,}</b></div><div><span>على الراكات رولات · On racks</span><b>{tk:,}</b></div><div><span>الفرق الصافي · Net diff</span><b>{tk-tr:+,}</b></div><div><span>الأصناف المطابقة · Matched</span><b>{ok} / {len(R)}</b></div><div class="y"><span>زيادة جرد · Count excess</span><b>{sum(INV):+,}</b></div><div class="r"><span>نقص جرد · Count shortage</span><b>{sum(SH):+,}</b></div><div class="r"><span>الأغلفة كرتون · Casings</span><b>{502-521:+,}</b></div></div>
<table><thead><tr><th>#</th><th>الصنف · Item</th><th>الراك</th><th>المستلم<br>رول</th><th>المستلم<br>بالت</th><th>تفصيل الاستلام</th><th>على الراك<br>رول</th><th>على الراك<br>بالت</th><th>الفرق<br>Diff</th><th>الحالة</th><th>زيادة المورد<br>Supplier excess</th><th>الحكم · Verdict</th><th>المطلوب التأكد منه بالعد · Check</th></tr></thead>
<tbody>{"".join(rows)}</tbody></table>
<h3>أكياس المنجم المطبوعة 48 × 80 (البلاستيك الملون) · Al Amal OUT/11353/1 · مطابقة بالوزن</h3>
<table><thead><tr><th>#</th><th>اللون</th><th>الاستلام كجم</th><th>الورقة كرتون</th><th>تفصيل البالتات</th><th>وزن الكرتون المحسوب</th><th>المتوقع بوزن 23.25 كجم</th><th>الفرق</th><th>الحالة</th></tr></thead><tbody>{brows}</tbody>
<tfoot><tr><td></td><td>الإجمالي</td><td class="q">2,609.55</td><td class="q">94</td><td>6 بالت (الاستلام 4)</td><td></td><td class="q">92</td><td class="q d">+2</td><td class="sm">وزن الكرتون غير مكتوب بالمستند · وزّن كرتون أصفر وأخضر: ≈ 22.8 ← 47 صحيحة · ≈ 23.25 ← 46</td></tr></tfoot></table>
<h3>أصناف مستلمة بدون موقع في النماذج المستلمة (خارج الإجمالي)</h3>
<table><thead><tr><th>#</th><th>الصنف · Item</th><th>المستلم رول</th><th>بالت</th><th>ملاحظة</th></tr></thead><tbody>{nrows}</tbody></table>
<div class="nt">• <b>قاعدة الحكم:</b> الراك = الاستلام ← مطابق · الراك أقل ← <b>نقص جرد</b> · الراك أكثر ← <b>زيادة جرد</b> · لا توجد بيانات أمر شراء للبلاستيك في الملف، لذلك عمود زيادة المورد «—».<br>• رقم المستلم من فواتير وأذونات المورد كما هي · بالتات القص والدمج تغيّر عدد البالتات ولا تُعتبر فرقاً · الورقة المطبوع عليها D15 هي راك <b>D14</b> (آخر راك) · نموذج D3 مكتوب عليه: كرتون وليس رول.</div>
<div class="sig"><span>أعدها · Prepared: أحمد سادات</span><span>المراجع · Reviewer: <i></i></span><span>التوقيع · Signature: <i></i></span><span>التاريخ · Date: <i></i></span></div></body></html>'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page();g.set_content(doc);g.evaluate('document.fonts.ready');g.wait_for_timeout(400);g.pdf(path='plastic/Plastic_Shortages_Discrepancies_v01_2026-12-19.pdf',prefer_css_page_size=True,print_background=True);b.close()
