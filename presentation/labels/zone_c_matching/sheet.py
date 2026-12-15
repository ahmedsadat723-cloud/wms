import base64
from playwright.sync_api import sync_playwright
ff=''.join("@font-face{font-family:NA;font-weight:%d;src:url(data:font/woff2;base64,%s)}"%(w,base64.b64encode(open(f'/home/claude/b/package/files/noto-sans-arabic-arabic-{w}-normal.woff2','rb').read()).decode()) for w in (700,400))
css=ff+'''@page{size:A4 landscape;margin:9mm}*{box-sizing:border-box;margin:0}body{font-family:"Liberation Sans",NA,sans-serif;font-size:11pt;line-height:1.3;color:#111;-webkit-print-color-adjust:exact}
h1{font-size:17pt;background:#1f3a5f;color:#fff;padding:3mm 5mm;border-radius:2mm}p{margin:2.5mm 1mm;font-size:11pt}h2{font-size:13pt;margin:3.5mm 0 1.5mm;color:#1f3a5f;border-bottom:.6mm solid #1f3a5f;padding-bottom:1mm;break-after:avoid}
table{width:100%;border-collapse:collapse}th{background:#dfe7f1;font-size:10.5pt}th,td{border:.3mm solid #666;padding:1.35mm 1.6mm;text-align:center;vertical-align:middle}tr{break-inside:avoid}td.l{text-align:right}td.e{direction:ltr;font-weight:700}td.b{width:30mm}section{padding:0 .5mm}td.num{white-space:nowrap}b.n{font-size:13pt;direction:ltr;display:inline-block}section+section{break-before:page}'''
def tb(h,rows): return '<table><thead><tr>'+''.join(f'<th>{x}</th>' for x in h)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td class="{"e" if i==en else "l" if i==ln else "num"}">{x}</td>' for i,x in enumerate(r))+'<td class="b"></td></tr>' for r,en,ln in rows)+'</tbody></table>'
N=lambda x:f'<b class="n">{x}</b>'
A=[('1','C1, C3–C7','DARI TENDER CHICKEN BREAST 5X2 KG','80,893','80,000',N('-893'),'عدّ C3-D-4 (600) وC6-D-4 (200) وC3-A-3 (العدد لم يُكتب، اعتُمد 1,000)'),
('2','C2, C7','DARI TENDER BREAST PROFESSIONAL 2 KG','25,630','24,955',N('-675'),'عدّ C2-A-5 (300) وC7-B-1 (255) وC2-A-2 إلى A-4 (العدد لم يُكتب، اعتُمد 1,000)'),
('3','C15','DOUX REGULAR STRIPS 12X700G','17,984','16,200',N('-1,784'),'ابحث عن البالتين المكسورين: 1,094 و890')]
L=[('4','C14-D','LARGE SHRIMP PROFESSIONAL TAIL ON','3,200 / 7','2,495 / 6',N('-705'),'هل C14-C-4 (400) وC14-B-4 (333) هما Tail On؟'),
('5','C14-C, B','LARGE SHRIMP PROFESSIONAL','4,936 / 5','5,533 / 8',N('+597'),'حدد الفرع لكل بالت في C وB، وعدّها'),
('6','C14-A','LARGE SHRIMP PROFESSIONAL WITHOUT TAIL','4,983 / 5','5,000 / 5',N('+17'),'الفرع غير مكتوب في A · عدّ البالت المكسور (الاستلام 983)')]
V=[('C9-B-1','CHEESY DOUX','995','محسوب من الاستلام، لم يُعدّ'),('C11-C-1 → C-4','NUGGETS DARI (عادي)','4×1,000','الصنف: عادي أم Professional؟ اقرأ المكتوب على الكرتون (وكذلك C11-B-1 وB-2)'),('C12-B-4','MEDIUM PROFESSIONAL','957','الورقة 975'),('C13-D-2','JUMBO TAIL ON','450','الورقة 426'),('C13-B-3','JUMBO PROFESSIONAL','1,000','البالت الخامس: أكد موقعه'),('C13-A-5','JUMBO WITHOUT TAIL','864','أكد موقعه'),('C13-B-1 وB-2','TAIL ON (مطبوع)','450 + 400','غير محسوبين: أكد أنهما فاضيان')]
M=[('DARI TENDER CHICKEN BREAST 10X1 KG','8,550','9'),('DOUX CHICKEN NUGGETS 1 KG','4,822','5'),('DARI CHICKEN CUBES 12X700G','3,850','4'),('DOUX CHICKEN CUBES JUICY 12X700G','3,500','4'),('DARI BREADED SHRIMP REGULAR 12X750G','3,150','3'),('DOUX CHICKEN BURGER 12X660G','3,070','5')]
H=['م','الموقع<br>Location','الصنف<br>Item','الاستلام<br>Received','الراك<br>Rack','الفرق<br>Diff','المطلوب غداً<br>Action','العدد الفعلي<br>Actual']
h=f'''<!DOCTYPE html><!-- VERSION: v02 | 2026-12-15 --><html dir="rtl" lang="ar"><meta charset="utf-8"><style>{css}</style><body>
<section><h1>ورقة الناقص والأخطاء – المنطقة C · Shortages &amp; Discrepancies</h1><p>بعد تعديلات 15/12/2026 · الاستلام حتى 06/12/2026 · <b>منتهي ومطابق (بفروق حتى 3 كراتين): C8 · C9 · C10 · C11 · C12 · C13</b> · صافي الناقص: <b>3,440</b> (أمس 6,365)</p>
<h2>1) أصناف ناقصة · Short items</h2>{tb(H,[(r,2,6) for r in A])}
<h2>2) راك C14 – Large Shrimp (لم يُراجع اليوم، الأرقام من ورقة 14/12 · كرتون / بالت)</h2>{tb(H,[(r,2,6) for r in L])}</section>
<section><h2>3) أعداد ومواقع معتمدة، تُؤكد بالعدّ · Confirm by count</h2>{tb(['الموقع<br>Location','الصنف<br>Item','المسجل<br>Recorded','السبب<br>Reason','العدد الفعلي<br>Actual'],[(r,1,3) for r in V])}
<h2>4) مستلمة وليس لها موقع في C1–C15 · Received, no location</h2>{tb(['الصنف<br>Item','الكراتين<br>Cartons','البالتات<br>Pallets','الموقع<br>Location'],[(r,0,9) for r in M])}</section></body></html>'''
o='Zone_C_Shortages_Discrepancies_v02_2026-12-15'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page();g.set_content(h);g.evaluate('document.fonts.ready');g.pdf(path=o+'.pdf',prefer_css_page_size=True,print_background=True);b.close()
