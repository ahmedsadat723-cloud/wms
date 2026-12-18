import base64,html
from playwright.sync_api import sync_playwright
E=html.escape
F=lambda n:base64.b64encode(open('/home/claude/b/cairo/package/files/'+n,'rb').read()).decode()
R=[("DARI TENDER CHICKEN BREAST 5 X 2 KG","C1 · C3 · C4 · C5 · C6 · C7",80893,82,"Easternpak 40,000 + Future 40,893",80000,85,"بالت تجميع الكسر <b>893</b> (545 + 735 + 613) غير مسجل<br>ابحث في <bdi>C7-B-2 / B-3 / B-4 / A-4 / A-5</bdi> أو بجوار الراك"),
("DARI TENDER CHICKEN BREAST PROFESSIONAL 2 KG","C2 · C7",25630,27,"Easternpak 12,475 + Future 13,155",25655,28,"عدّ الشباب 18/12 · <bdi>C2-A-5</bdi> = 1,000 · <bdi>C7-B-1</bdi> = 255 مؤكد<br>الأرجح بالت الكسر <bdi>C7-B-1</bdi> (المفروض 230)"),
("DOUX TENDER CHICKEN BREAST 1 KG","C8",4980,5,"4×1000 + 980",4980,6,"<bdi>C8-D</bdi> + <bdi>C8-C-3 / C-4</bdi>"),
("DOUX TENDER CHICKEN BREAST 5 X 2 KG","C8",5875,6,"5×1000 + 875",5875,6,"<bdi>C8-C-1 / C-2</bdi> + <bdi>C8-B</bdi>"),
("DOUX CHEESY CHICKEN STRIPS 12 X 700 G","C9",10823,11,"5×1000+783 · 4×1000+1,040",10823,12,"C9-B-1 (995) محسوب، يُعدّ"),
("DOUX SPICY (HOT) STRIPS 700 G","C9",5540,6,"4×1000 · 1000+540",5540,6,"—"),
("DOUX EXTRA SPICY STRIPS 12 X 700 G","C10",5043,5,"4×1000+1,043",5043,5,"—"),
("DARI CHICKEN STRIPS PROFESSIONAL 10 X 1 KG","C10",8500,9,"8×1000+500",8500,10,"—"),
("DARI CHICKEN NUGGETS PRO 10 X 1 KG + DARI NUGGETS 1 KG","C11",10385,11,"Pro 5,500 + عادي 4,885 (4×1000+885)",10385,12,"—"),
("DOUX CHICKEN NUGGETS 12 X 700 G","C11",3125,4,"—",3125,4,"—"),
("DARI MEDIUM SHRIMP PROFESSIONAL","C12",4957,5,"3,000 · 1,957",4957,5,"C12-B-4 (957) · بالورقة 975"),
("DARI MEDIUM SHRIMP PROFESSIONAL TAIL ON","C12",3075,7,"75+6×500",3075,7,"—"),
("DARI MEDIUM SHRIMP PROFESSIONAL WITHOUT TAIL","C12",4150,4,"—",4152,5,"—"),
("DARI JUMBO SHRIMP PROFESSIONAL","C13",4962,5,"4,962",4965,5,"موقع البالت الخامس (1,000)"),
("DARI JUMBO SHRIMP PROFESSIONAL TAIL ON","C13",3275,7,"275+6×500",3275,8,"C13-D-2 (450) · بالورقة 426"),
("DARI JUMBO SHRIMP PROFESSIONAL WITHOUT TAIL","C13",4866,5,"4×1000+866",4867,5,"موقع بالت 867"),
("DARI LARGE SHRIMP PROFESSIONAL","C14",4936,5,"4,936",4936,7,"الورقة النهائية 18/12 · <bdi>C14-B-4</bdi> = 336 · <bdi>C14-B-3</bdi> = 600"),
("DARI LARGE SHRIMP PROFESSIONAL TAIL ON","C14",3200,7,"200+6×500",3210,8,"الورقة النهائية 18/12 · <bdi>D-5</bdi> = 400 · <bdi>C-4</bdi> = 410 · البالت الثامن <bdi>C-5</bdi><br>الأرجح <bdi>C14-C-4 (410)</bdi>"),
("DARI LARGE SHRIMP PROFESSIONAL WITHOUT TAIL","C14",4983,5,"4,000 · 983",5000,5,"<bdi>C14-A</bdi>: أحد الخمسة المفروض 983"),
("DOUX REGULAR CHICKEN STRIPS 12 X 700 G","C15",17984,18,"4×1000+1,094 · 12×1000+890",17984,19,"البالتان <b>1,094</b> و<b>890</b> بجوار الراك<br>بالت باقي القص: محسوب 800 وبالورقة 1,000"),
("DARI SHREDDED CHEESE 4 X 900 G","B20",13730,23,"Easternpak 8,600 + Future 5,130",13755,28,"أعد عدّ <bdi>B20-A-1 (725)</bdi> و <bdi>B20-A-3 (630)</bdi>"),
("DARI SHREDDED MOZZARELLA 5 X 2 KG","B18 · B17-B-1",11130,16,"Easternpak 4,100 + Future 7,030",11130,20,"ورقة عدّ 18/12 · <bdi>B18-D</bdi>: 3 بالتات 400 بدل 800 · <bdi>B-4</bdi> = 615<br>بالت 315 في <bdi>B17-B-1</bdi>"),
("DARI SHREDDED MOZZARELLA 20 X 180 G","B17",7553,11,"Easternpak 3,000 + Future 4,553",7600,14,"—"),
("DARI SHREDDED CHEESE 8 X 450 G","B19",9200,14,"Easternpak 4,250 + Future 4,950",9175,18,"ورقة عدّ 18/12 · بالت 250 في <bdi>B19-D</bdi><br>عدّ <bdi>B19-B-1 (325)</bdi> ← 350 · <bdi>B19-C-5 (600)</bdi> ← 625"),
("DARI CHICKEN CUBES 12 X 700 G","B14",3850,4,"—",3900,5,"—"),
("DOUX CHICKEN CUBES JUICY 12 X 700 G","B14",3500,4,"—",3550,5,"زيادة مورد بقرار أحمد 18/12"),
("DOUX CHICKEN TENDERS 1 KG (Breaded)","—",4822,5,"بالسند: CHICKEN NUGGETS",4822,8,"حدد الموقع"),
("DARI BREADED SHRIMP REGULAR 12 X 750 G","—",3150,3,"2×1000+1,150",3150,3,"حدد الموقع"),
("DOUX CHICKEN BURGERS 12 X 660 G","—",3070,5,"4×600+670",3070,5,"حدد الموقع")]
VD={1:('short','نقص جرد','🟡 Easternpak متبقي 3,000 · 🔵 Future +893'),2:('sup','زيادة مورد','🔵 +475 · 🔵 +1,155'),13:('sup','زيادة مورد','🔵 +1,150'),14:('sup','زيادة مورد','🔥 +1,962'),16:('sup','زيادة مورد','🔥 +1,866'),18:('sup','زيادة مورد','🔵 +200'),19:('sup','زيادة مورد','🔥 +1,983'),21:('inv','زيادة جرد','🔵 Easternpak +600 · 🟡 Future متبقي 2,870'),23:('sup','زيادة مورد','🟢 Easternpak · 🔥 Future +2,553'),24:('short','نقص جرد','🔵 +250 · 🔵 +950'),25:('sup','زيادة مورد','🔵 +350'),26:('sup','زيادة مورد','🟢 مطابق بدون زيادة · بقرار أحمد')}
NOT=[("DARI TENDER CHICKEN BREAST 10 X 1 KG",8550,9)]
rows=[];tr=tk=ok=0;SUP=[];INV=[];SH=[]
for i,(n,l,rq,rp,de,kq,kp,ch) in enumerate(R,1):
    d=kq-rq;tr+=rq;tk+=kq;st='ok' if d==0 else 'short' if d<0 else 'over'
    vc,vl,po=VD.get(i,('ok','مطابق',''));assert (vc=='ok')==(d==0) and (vc=='short')==(d<0),(i,d,vc)
    ok+=vc in('ok','sup');SUP.append(d if vc=='sup' else 0);INV.append(d if vc=='inv' else 0);SH.append(d if vc=='short' else 0)
    lab={'ok':'✔ مطابق','short':'✖ ناقص','over':'▲ زيادة'}[st]
    rows.append(f'<tr class="{st}"><td>{i}</td><td class="n">{E(n)}</td><td>{l}</td><td class="q">{rq:,}</td><td>{rp}</td><td class="sm" dir="ltr" style="text-align:left">{de}</td><td class="q">{kq:,}</td><td>{kp}</td><td class="q d">{"0" if d==0 else f"{d:+,}"}</td><td class="s">{lab}</td><td class="q sp">{f"{d:+,}" if vc=="sup" else "—"}</td><td class="v {vc}">{vl}{f'<small>{po}</small>' if po else ''}</td><td class="sm">{ch}</td></tr>')
assert (tr,tk)==(277187,276499),(tr,tk);assert sum(SUP)==205 and sum(INV)==25 and sum(SH)==-918
nrows=''.join(f'<tr><td>{i}</td><td class="n">{n}</td><td class="q">{q:,}</td><td>{p}</td><td class="sm">لم يُعدّ بعد · تفصيل الاستلام <bdi>8×1000 + 550</bdi> · مطلوب العدّ وتحديد الموقع</td></tr>' for i,(n,q,p) in enumerate(NOT,1))
ff=''.join("@font-face{font-family:Cairo;font-weight:%d;src:url(data:font/woff2;base64,%s)%s}"%(w,F(f'cairo-{s}-{w}-normal.woff2'),';unicode-range:U+0600-06FF,U+FB50-FDFF,U+FE70-FEFF' if s=='arabic' else '') for s in('latin','arabic') for w in(400,700))
doc='<!DOCTYPE html><!-- VERSION: v11 | 2026-12-18 --><html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>Zone C Gaps</title><style>'+ff+'''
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
<div class="hd"><div class="bd">C · B</div><div><h1>ورقة الناقص والأخطاء – المنطقتان C وB · مطابقة الاستلام مع الراكات</h1>
<h2>Shortages &amp; discrepancies – Zones C &amp; B · Received vs. on racks · المصدر: نماذج الراك اليدوية وأوراق العدّ النهائية 18/12/2026 + ملف الاستلام 06/12/2026 + أمر الشراء (Store Receiving List) · الحكم على الكرتون</h2></div></div>
<div class="kp"><div><span>إجمالي المستلم · Received</span><b>{tr:,}</b></div><div><span>الموجود على الراكات · On racks</span><b>{tk:,}</b></div><div><span>الفرق الصافي · Net diff</span><b>{tk-tr:+,}</b></div><div><span>الأصناف المطابقة (مع زيادة المورد) · Matched</span><b>{ok} / {len(R)}</b></div><div class="g"><span>زيادة المورد · Supplier excess</span><b>{sum(SUP):+,}</b></div><div class="y"><span>زيادة جرد · Count excess</span><b>{sum(INV):+,}</b></div><div class="r"><span>نقص جرد · Count shortage</span><b>{sum(SH):+,}</b></div></div>
<table><thead><tr><th>#</th><th>الصنف · Item</th><th>الراك</th><th>المستلم<br>كرتون</th><th>المستلم<br>بالت</th><th>تفصيل الاستلام</th><th>على الراك<br>كرتون</th><th>على الراك<br>بالت</th><th>الفرق<br>Diff</th><th>الحالة</th><th>زيادة المورد<br>Supplier excess</th><th>الحكم · Verdict<br><small>أمر الشراء</small></th><th>المطلوب التأكد منه بالعد · Check</th></tr></thead>
<tbody>{"".join(rows)}</tbody><tfoot><tr><td></td><td class="n">TOTAL · الإجمالي</td><td></td><td class="q">{tr:,}</td><td></td><td></td><td class="q">{tk:,}</td><td></td><td class="q d">{tk-tr:+,}</td><td></td><td class="q sp">{sum(SUP):+,}</td><td></td><td></td></tr></tfoot></table>
<h3>أصناف مستلمة لم تُعدّ بعد (خارج الإجمالي)</h3>
<table><thead><tr><th>#</th><th>الصنف · Item</th><th>المستلم كرتون</th><th>بالت</th><th>ملاحظة</th></tr></thead><tbody>{nrows}</tbody></table>
<div class="nt">• <b>قاعدة الحكم (أحمد 18/12):</b> الراك = الفاتورة ← مطابق · الراك أكثر والصنف «مطابق بزيادة» عن أمر الشراء ← <b>زيادة مورد</b> · الراك أكثر والصنف لم يتجاوز أمر الشراء ← <b>زيادة جرد</b> · الراك أقل ← <b>نقص جرد</b>.<br>• رقم المستلم من فواتير وأذونات المورد كما هي · رموز أمر الشراء: 🟢 مطابق · 🔵 بزيادة · 🔥 زيادة ضخمة · 🟡 متبقي · بالتات القص تزيد عدد البالتات ولا تُعتبر فرقاً · مراجعات 18/12: #2 · #3 · #4 · #17 · #18 · #19 · #21 · #22 · #24 · C8 مفصول حسب الحجم (1 KG / 5×2 KG).</div>
<div class="sig"><span>أعدها · Prepared: أحمد سادات</span><span>المراجع · Reviewer: <i></i></span><span>التوقيع · Signature: <i></i></span><span>التاريخ · Date: <i></i></span></div></body></html>'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page();g.set_content(doc);g.evaluate('document.fonts.ready');g.wait_for_timeout(400);g.pdf(path='Zone_C_B_Shortages_Discrepancies_v11_2026-12-18.pdf',prefer_css_page_size=True,print_background=True);b.close()
