import subprocess,re,html
T='/home/claude/tp/'
TOD={'P':'Rack_Form_Tender_Professional_C2_C7_v01_2026-12-18','LT':'Rack_Form_Large_Shrimp_Tail_On_C14_v01_2026-12-18','LW':'Rack_Form_Large_Shrimp_Without_Tail_C14_v01_2026-12-18',
'S2':'Rack_Form_Shredded_Mozzarella_5x2KG_B18_B17_v01_2026-12-18','S4':'Rack_Form_Shredded_Cheese_8x450G_B19_v01_2026-12-18','S9':'Rack_Form_Shredded_Cheese_4x900G_B20_v01_2026-12-18'}
L=[('T','DARI TENDER CHICKEN BREAST 5 X 2 KG','C1 · C3–C7',-893,'نقص جرد'),('P','DARI TENDER CHICKEN BREAST PROFESSIONAL 2 KG','C2 · C7',25,'زيادة مورد'),
('D1','DOUX TENDER CHICKEN BREAST 1 KG','C8',0,'مطابق'),('D2','DOUX TENDER CHICKEN BREAST 5 X 2 KG','C8',0,'مطابق'),('CZ','DOUX CHEESY CHICKEN STRIPS 12 X 700 G','C9',0,'مطابق'),('SP','DOUX SPICY (HOT) STRIPS 12 X 700 G','C9',0,'مطابق'),
('ST','DARI CHICKEN STRIPS PROFESSIONAL 10 X 1 KG','C10',0,'مطابق'),('XS','DOUX EXTRA SPICY STRIPS 12 X 700 G','C10',0,'مطابق'),
('NP','DARI CHICKEN NUGGETS PROFESSIONAL 10 X 1 KG','C11',0,'مطابق'),('NG','DARI CHICKEN NUGGETS 1 KG','C11',0,'مطابق'),('DN','DOUX CHICKEN NUGGETS 12 X 700 G','C11',0,'مطابق'),
('MP','DARI MEDIUM SHRIMP PROFESSIONAL','C12',0,'مطابق'),('MT','DARI MEDIUM SHRIMP TAIL ON PROFESSIONAL','C12',0,'مطابق'),('MW','DARI MEDIUM SHRIMP PROFESSIONAL WITHOUT TAIL','C12',2,'زيادة مورد'),
('JP','DARI JUMBO SHRIMP PROFESSIONAL','C13',3,'زيادة مورد'),('JT','DARI JUMBO SHRIMP TAIL ON PROFESSIONAL','C13',0,'مطابق'),('JW','DARI JUMBO SHRIMP PROFESSIONAL WITHOUT TAIL','C13',1,'زيادة مورد'),
('LP','DARI LARGE SHRIMP PROFESSIONAL','C14',0,'مطابق'),('LT','DARI LARGE SHRIMP TAIL ON PROFESSIONAL','C14',10,'زيادة مورد'),('LW','DARI LARGE SHRIMP PROFESSIONAL WITHOUT TAIL','C14',17,'زيادة مورد'),
('RS','DOUX REGULAR CHICKEN STRIPS 12 X 700 G','C15',0,'مطابق'),('CD','DARI CHICKEN CUBES 12 X 700 G','B14',50,'زيادة مورد'),('CX','DOUX CHICKEN CUBES JUICY 12 X 700 G','B14',50,'زيادة مورد'),
('S1','DARI SHREDDED MOZZARELLA 20 X 180 G','B17',47,'زيادة مورد'),('S2','DARI SHREDDED MOZZARELLA 5 X 2 KG','B18 · B17-B-1',0,'مطابق'),
('S4','DARI SHREDDED CHEESE 8 X 450 G','B19',-25,'نقص جرد'),('S9','DARI SHREDDED CHEESE 4 X 900 G','B20',25,'زيادة جرد'),
('TE','DOUX CHICKEN TENDERS 1 KG (BREADED)','بدون موقع',0,'مطابق'),('BS','DARI BREADED SHRIMP REGULAR 12 X 750 G','بدون موقع',0,'مطابق'),('BG','DOUX CHICKEN BURGERS 12 X 660 G','بدون موقع',0,'مطابق'),
('T10','DARI TENDER CHICKEN BREAST 10 X 1 KG','بدون موقع',None,'لم يُعدّ')]
def pages(f): return int(re.search(r'Pages:\s+(\d+)',subprocess.run(['pdfinfo',f],capture_output=True,text=True).stdout).group(1))
for mode in ('Color','BW'):
    files=[(T+TOD[k]+f'_{mode}.pdf') if k in TOD else (T+f'forms/{k}_{mode}.pdf') for k,*_ in L]
    pg=2; rows=''
    for (k,n,r,d,v),f in zip(L,files):
        c={'نقص جرد':'sh','زيادة جرد':'iv','لم يُعدّ':'sh'}.get(v,'ok')
        rows+=f'<tr><td>{len(rows.split("<tr>"))}</td><td class="n">{n}</td><td dir="ltr">{r}</td><td class="d" dir="ltr">{"—" if d is None else (f"{d:+,}" if d else "0")}</td><td class="v {c}">{v}</td><td><b>{pg}</b></td><td>{"✔ اليوم" if k in TOD else "جديد"}</td></tr>'
        pg+=pages(f)
    cover=open(T+'build_form_B19.py').read()
    ns={};exec(cover[:cover.index('B19={')],ns)
    h=f'''<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><!-- VERSION: v01 | 2026-12-18 --><style>{ns["FONTS"]}
@page{{size:A4 landscape;margin:0}}*{{box-sizing:border-box}}body{{margin:0;font-family:Inter,NotoAr,sans-serif;color:#14213d;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.p{{width:297mm;height:210mm;overflow:hidden;padding:7mm 10mm;display:flex;flex-direction:column;gap:3mm}}
.h{{display:flex;align-items:center;gap:5mm;border-bottom:1.2mm solid {"#000" if mode=="BW" else "#0f4c81"};padding-bottom:2.5mm}}
.c{{background:{"#000" if mode=="BW" else "#0f4c81"};color:#fff;border-radius:3mm;padding:2mm 6mm;font-size:22pt;font-weight:900;direction:ltr}}
h1{{margin:0;font-size:16pt}}h2{{margin:0;font-size:9.5pt;color:#5b6475;font-weight:400}}
table{{border-collapse:collapse;width:100%;font-size:7.4pt}}th{{background:{"#000" if mode=="BW" else "#14213d"};color:#fff;padding:1.1mm;font-size:7.5pt}}td{{border-bottom:.3mm solid #c9d1de;padding:.35mm 1.2mm;text-align:center;line-height:1.25}}
td.n{{text-align:left;direction:ltr;font-weight:700}}td.d{{font-weight:800}}td.v{{font-weight:800}}
{"" if mode=="BW" else "td.v.ok{color:#1b7f3b}td.v.sh{color:#b42318}td.v.iv{color:#a15c00}"}
.f{{font-size:7.5pt;color:#5b6475}}</style></head><body><div class="p">
<div class="h"><div class="c">C · B</div><div><h1>نماذج تسجيل الراك – كل الأصناف · المنطقتان C وB</h1><h2>Rack recording forms – all items · Zones C &amp; B · 18/12/2026 · ملخص الصنف + صفحة لكل راك · Ahmed Sadat</h2></div></div>
<table><thead><tr><th>#</th><th>الصنف · Item</th><th>الراك · Rack</th><th>الفرق · Diff</th><th>الحكم · Verdict</th><th>الصفحة · Page</th><th>النموذج</th></tr></thead><tbody>{rows}</tbody></table>
<div class="f">قاعدة الحكم: الراك = الفاتورة ← مطابق · الراك أكثر والصنف «مطابق بزيادة» عن أمر الشراء ← زيادة مورد · الراك أكثر ولم يتجاوز أمر الشراء ← زيادة جرد · الراك أقل ← نقص جرد · المكعبات (B14) زيادة مورد بقرار أحمد 18/12.</div>
</div></body></html>'''
    open(T+f'cover_{mode}.html','w').write(h)
    subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--no-pdf-header-footer',f'--print-to-pdf={T}cover_{mode}.pdf',T+f'cover_{mode}.html'],capture_output=True)
    out=T+f'Rack_Forms_All_Items_Zones_C_B_v01_2026-12-18_{mode}.pdf'
    subprocess.run(['pdfunite',T+f'cover_{mode}.pdf']+files+[out],check=True)
    print(mode,pages(out),pg-1)
