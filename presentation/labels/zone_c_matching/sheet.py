import base64,html
from playwright.sync_api import sync_playwright
E=html.escape
F=lambda n:base64.b64encode(open('/home/claude/b/cairo/package/files/'+n,'rb').read()).decode()
R=[("DARI TENDER CHICKEN BREAST 5 X 2 KG","C1 · C3 · C4 · C5 · C6 · C7",80893,82,"Easternpak 40,000 + Future 40,893",80000,85,"بالت ناقص <b>893</b>: شيّك <bdi>C7-B-2 / B-3 / B-4 / A-4 / A-5</bdi><br>إن لم يوجد: عدّ <bdi>C6-D-4 (200)</bdi> و <bdi>C3-D-4 (600)</bdi>"),
("DARI TENDER CHICKEN BREAST PROFESSIONAL 2 KG","C2 · C7",25630,27,"Easternpak 12,475 + Future 13,155",25455,28,"عدّ <bdi>C7-B-1</bdi>: المسجل 255، والمفروض <b>430</b>"),
("DOUX TENDER CHICKEN BREAST 1 KG + 5 X 2 KG (مختلط)","C8",10855,11,"5×2KG 5,875 + 1KG 4,980",10855,12,"—"),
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
("DARI LARGE SHRIMP PROFESSIONAL","C14",4936,5,"4,936",4933,7,"جرد 16/12 · موقع بالت 600"),
("DARI LARGE SHRIMP PROFESSIONAL TAIL ON","C14",3200,7,"200+6×500",3215,8,"أعد عدّ بالت <b>415</b>: لو 400 يطابق<br>حدد موقع البالت الثامن (400)"),
("DARI LARGE SHRIMP PROFESSIONAL WITHOUT TAIL","C14",4983,5,"4,000 · 983",5000,5,"C14-A: لم يُعدّ · بالت 983 مسجل 1,000"),
("DOUX REGULAR CHICKEN STRIPS 12 X 700 G","C15",17984,18,"4×1000+1,094 · 12×1000+890",17984,19,"البالتان <b>1,094</b> و<b>890</b> بجوار الراك<br>بالت باقي القص: محسوب 800 وبالورقة 1,000"),
("DARI SHREDDED CHEESE 4 X 900 G","B20",13730,23,"Easternpak 8,600 + Future 5,130",13755,28,"أعد عدّ <bdi>B20-A-1 (725)</bdi>"),
("DARI SHREDDED MOZZARELLA 5 X 2 KG","B18",11130,16,"Easternpak 4,100 + Future 7,030",11916,19,"عدّ بالتات الـ <b>800</b> في <bdi>B18-B / C / D</bdi>: لو اثنان منها 400 يصير الفرق <bdi dir=ltr>−14</bdi>"),
("DARI SHREDDED MOZZARELLA 20 X 180 G","B17",7553,11,"Easternpak 3,000 + Future 4,553",7600,14,"أعد عدّ <bdi>B17-D-3 / D-4 / D-5 (400)</bdi>"),
("DARI SHREDDED CHEESE 8 X 450 G","B19",9200,14,"Easternpak 4,250 + Future 4,950",8925,17,"عدّ البالت <b>600</b> في <bdi>B19-C</bdi> و <bdi>B19-B-1 (325)</bdi>"),
("DARI CHICKEN CUBES 12 X 700 G","B14",3850,4,"—",3900,5,"عدّ <bdi>B14-D-4 (700)</bdi><br><bdi>B14-C-2 (500)</bdi> لم يُحسب: موجود؟ وما صنفه؟"),
("DOUX CHICKEN CUBES JUICY 12 X 700 G","B14",3500,4,"—",3550,5,"<bdi>B14-C-1 (400)</bdi>: DOUX أم DARI؟ · عدّ <bdi>E-4 (750)</bdi>"),
("DOUX CHICKEN TENDERS 1 KG (Breaded)","—",4822,5,"بالسند: CHICKEN NUGGETS",4822,8,"حدد الموقع"),
("DARI BREADED SHRIMP REGULAR 12 X 750 G","—",3150,3,"2×1000+1,150",3150,3,"حدد الموقع"),
("DOUX CHICKEN BURGERS 12 X 660 G","—",3070,5,"4×600+670",3070,5,"حدد الموقع")]
NOT=[("DARI TENDER CHICKEN BREAST 10 X 1 KG",8550,9)]
rows=[];tr=tk=ok=0
for i,(n,l,rq,rp,de,kq,kp,ch) in enumerate(R,1):
    d=kq-rq;tr+=rq;tk+=kq;st='ok' if abs(d)<=3 else 'short' if d<0 else 'over';ok+=st=='ok'
    lab={'ok':'✔ مطابق','short':'✖ ناقص','over':'▲ زيادة'}[st]
    rows.append(f'<tr class="{st}"><td>{i}</td><td class="n">{E(n)}</td><td>{l}</td><td class="q">{rq:,}</td><td>{rp}</td><td class="sm" dir="ltr" style="text-align:left">{de}</td><td class="q">{kq:,}</td><td>{kp}</td><td class="q d">{"0" if d==0 else f"{d:+,}"}</td><td class="s">{lab}</td><td class="sm">{ch}</td></tr>')
assert (tr,tk)==(277187,276837)
nrows=''.join(f'<tr><td>{i}</td><td class="n">{n}</td><td class="q">{q:,}</td><td>{p}</td><td class="sm">لم يُعدّ بعد · تفصيل الاستلام <bdi>8×1000 + 550</bdi> · مطلوب العدّ وتحديد الموقع</td></tr>' for i,(n,q,p) in enumerate(NOT,1))
ff=''.join("@font-face{font-family:Cairo;font-weight:%d;src:url(data:font/woff2;base64,%s)%s}"%(w,F(f'cairo-{s}-{w}-normal.woff2'),';unicode-range:U+0600-06FF,U+FB50-FDFF,U+FE70-FEFF' if s=='arabic' else '') for s in('latin','arabic') for w in(400,700))
doc='<!DOCTYPE html><!-- VERSION: v10 | 2026-12-16 --><html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>Zone C Gaps</title><style>'+ff+'''
@page{size:A4 landscape;margin:8mm} *{margin:0;padding:0;box-sizing:border-box}
body{font-family:Cairo,Arial;font-size:8.5pt;color:#111;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.hd{display:flex;align-items:center;gap:5mm;border-bottom:1mm solid #222;padding-bottom:2mm;margin-bottom:2.5mm}
.bd{background:#222;color:#fff;border-radius:2mm;padding:1mm 4mm;font-size:16pt;font-weight:700}
h1{font-size:14pt} h2{font-size:8.5pt;font-weight:400;color:#444}
.kp{display:flex;gap:3mm;margin-bottom:2.5mm} .kp div{flex:1;border:.4mm solid #222;border-radius:1.5mm;padding:1mm 3mm}
.kp b{font-size:13pt;display:block;direction:ltr;text-align:right} .kp span{font-size:7pt;color:#444}
body{padding:0 .4mm} table{width:100%;border-collapse:collapse} tr{break-inside:avoid} th,td{border:.3mm solid #777;padding:.8mm 1.2mm;text-align:center;vertical-align:middle}
th{background:#1f3864;color:#fff;font-size:7.5pt;line-height:1.2} td.n{text-align:left;direction:ltr;font-weight:700;font-size:7.8pt}
td.q{font-weight:700;font-size:9pt;white-space:nowrap} td.d{font-size:10pt;direction:ltr} td.sm{font-size:7pt;text-align:right}
td.s{white-space:nowrap} tr.ok td.s{background:#c6efce;color:#006100;font-weight:700} tr.short td.s{background:#ffc7ce;color:#9c0006;font-weight:700} tr.over td.s{background:#ffeb9c;color:#7a5a00;font-weight:700}
tr.short td.d{color:#9c0006} tr.over td.d{color:#7a5a00} tr.ok td.d{color:#006100}
tfoot{display:table-row-group} tfoot td{background:#d9e1f2;font-weight:700} h3{font-size:10pt;margin:3mm 0 1.5mm;color:#1f3864}
.nt{font-size:7.2pt;margin-top:2mm;line-height:1.5} .sig{display:flex;justify-content:space-between;margin-top:4mm;font-size:8pt} .sig i{display:inline-block;width:45mm;border-bottom:.3mm solid #555}
</style></head><body>'''+f'''
<div class="hd"><div class="bd">C · B</div><div><h1>ورقة الناقص والأخطاء – المنطقتان C وB · مطابقة الاستلام مع الراكات</h1>
<h2>Shortages &amp; discrepancies – Zones C &amp; B · Received vs. on racks · المصدر: نماذج الراك اليدوية بعد جرد 16/12/2026 + ملف الاستلام 06/12/2026 · الحكم على الكرتون</h2></div></div>
<div class="kp"><div><span>إجمالي المستلم · Received</span><b>{tr:,}</b></div><div><span>الموجود على الراكات · On racks</span><b>{tk:,}</b></div><div><span>الفرق الصافي · Net diff</span><b>{tk-tr:+,}</b></div><div><span>الأصناف المطابقة · Matched</span><b>{ok} / {len(R)}</b></div></div>
<table><thead><tr><th>#</th><th>الصنف · Item</th><th>الراك</th><th>المستلم<br>كرتون</th><th>المستلم<br>بالت</th><th>تفصيل الاستلام</th><th>على الراك<br>كرتون</th><th>على الراك<br>بالت</th><th>الفرق<br>Diff</th><th>الحالة</th><th>المطلوب التأكد منه بالعد · Check</th></tr></thead>
<tbody>{"".join(rows)}</tbody><tfoot><tr><td></td><td class="n">TOTAL · الإجمالي</td><td></td><td class="q">{tr:,}</td><td></td><td></td><td class="q">{tk:,}</td><td></td><td class="q d">{tk-tr:+,}</td><td></td><td></td></tr></tfoot></table>
<h3>أصناف مستلمة لم تُعدّ بعد (خارج الإجمالي)</h3>
<table><thead><tr><th>#</th><th>الصنف · Item</th><th>المستلم كرتون</th><th>بالت</th><th>ملاحظة</th></tr></thead><tbody>{nrows}</tbody></table>
<div class="nt">• <bdi>C14 Professional</bdi> و <bdi>C14 Tail On</bdi> من جرد 16/12 · <bdi>C14 Without Tail</bdi> لم يُراجع، ورقمه من نموذج 14/12 · <bdi>C15</bdi> مطابق بتأكيد أحمد 16/12 · فرق حتى 3 كراتين محسوب مطابقاً.<br>• بالتات القص (المستوى D) تزيد عدد البالتات ولا تُعتبر فرقًا · أعداد <bdi>B14</bdi> و <bdi>B17–B20</bdi> من ورقة الإجمالي 16/12.</div>
<div class="sig"><span>أعدها · Prepared: أحمد سادات</span><span>المراجع · Reviewer: <i></i></span><span>التوقيع · Signature: <i></i></span><span>التاريخ · Date: <i></i></span></div></body></html>'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page();g.set_content(doc);g.evaluate('document.fonts.ready');g.wait_for_timeout(400);g.pdf(path='Zone_C_B_Shortages_Discrepancies_v10_2026-12-16.pdf',prefer_css_page_size=True,print_background=True);b.close()
