import openpyxl
from openpyxl.styles import *
from openpyxl.formatting.rule import FormulaRule
from openpyxl.worksheet.datavalidation import DataValidation
T='DARI TENDER CHICKEN BREAST 5X2 KG';P='DARI TENDER CHICKEN BREAST PROFESSIONAL 2 KG';D1='DOUX TENDER CHICKEN BREAST 1 KG';D2='DOUX TENDER CHICKEN BREAST 5 X 2 KG';CZ='CHEESY CHICKEN DOUX 12X700G';SP='HOT (SPICY) STRIPS DOUX 700G'
K=1000;rows=[]
def lv(r,l,item,q,pos=None,n={}):
    for i,c in zip(pos or range(1,len(q)+1),q): rows.append((r,l,i,item,c,n.get(i,'')))
def full(r,item,A,D=None,an={},dn={},ap=None):
    lv(r,'D',item,D or [800]*4,n=dn);lv(r,'C',item,[K]*4);lv(r,'B',item,[K]*4);lv(r,'A',item,A,ap,an)
NW='العدد غير مكتوب بالورقة – اعتُمد 1,000'
full('C1',T,[K]*5,[800,800,800,800,600],dn={5:'ورقة توزيع 19/12: 600 (كان 800)'})
full('C2',P,[K]*5,an={2:'عدّ الشباب 18/12',3:'عدّ الشباب 18/12',4:'عدّ الشباب 18/12',5:'عدّ الشباب 18/12: 1,000 (كان 800)'})
full('C3',T,[K]*4,[800,800,800,600],dn={4:'ورقة توزيع 19/12: 600'},an={3:NW},ap=[1,3,4,5])
full('C4',T,[K]*4,[800,800,800,600],dn={4:'ورقة توزيع 19/12: 600 (كان 800)'},an={4:'ورقة توزيع 19/12: المستوى A أربعة بالتات (كان 5)'})
lv('C5','D',T,[800,800,800,650],n={4:'ورقة توزيع 19/12: 650 (كان 800)'});lv('C5','C',T,[K,K,K,900],n={4:'ورقة توزيع 19/12: 900 (كان 1,000)'});lv('C5','B',T,[K]*4);lv('C5','A',T,[K]*4)
full('C6',T,[K]*5,[800,800,798,200],dn={3:'ورقة توزيع 19/12: 798 (كان 800)',4:'ورقة توزيع 19/12: 200'})
lv('C7','D',P,[800]*4);lv('C7','C',P,[K]*4);lv('C7','B',P,[255],n={1:'عدّ الشباب 18/12: 255 مؤكد'});lv('C7','A',P,[K]*2);lv('C7','A',T,[K],[3],{3:'Tender عادي داخل راك البروفيشنال'})
lv('C8','D',D1,[800,800,800,580]);lv('C8','C',D2,[K,K]);lv('C8','C',D1,[K,K],[3,4]);lv('C8','B',D2,[K,K,K,875])
lv('C9','D',CZ,[800,800,800,382],n={3:'تعديل 15/12: كان 400',4:'تعديل 15/12: كان 800'})
lv('C9','C',CZ,[1046,K,K,K],n={1:'تعديل 15/12: كان 1,000 – يُراجع العد (الاستلام 1,040)'})
lv('C9','B',CZ,[995,K,K,K],n={1:'بالت Hot نزل إلى A-6 وحل محله Cheesy (أحمد 15/12) – 995 محسوب من الاستلام، وليس عدّاً فعلياً'})
lv('C9','A',SP,[540]+[K]*5,n={6:'منقول من C9-B-1 (أحمد 15/12)'})
ST='CHICKEN STRIPS PROFESSIONAL DARI 10X1 KG';XS='EXTRA SPICY STRIPS DOUX 12X700G'
lv('C10','D',ST,[800]*4);lv('C10','C',ST,[K]*4)
lv('C10','B',XS,[K],n={1:'الورقة: Hot – أكد أحمد 15/12 أنه Extra Spicy'})
lv('C10','B',ST,[300,K],[3,4],{3:'بالت ناقص · مطبوع 700G والمستلم 1KG',4:'مطبوع 700G والمستلم 1KG'})
lv('C10','A',XS,[K,K,K,1043],n={4:'تعديل 15/12: 1,043'})
NP='CHICKEN NUGGETS PROFESSIONAL DARI 10X1 KG';NG='CHICKEN NUGGETS DARI 1 KG';DN='CHICKEN NUGGETS DOUX 12X700G'
Q='Professional / عادي: التقسيم محسوب من الاستلام، والموقع يُؤكد من المكتوب على الكرتون'
lv('C11','D',NP,[800]*4);lv('C11','C',NG,[K]*4,n={i:Q for i in range(1,5)})
lv('C11','B',NP,[K,K],n={1:Q,2:Q});lv('C11','B',NG,[885],[3],{3:'تعديل 15/12: كان 300'});lv('C11','B',NP,[300],[4],{4:'بالت مضاف بالورقة 15/12'})
lv('C11','A',DN,[K,K,975,150])
def sh(z):return [f'{z} SHRIMP PROFESSIONAL DARI',f'{z} SHRIMP PROFESSIONAL TAIL ON DARI',f'{z} SHRIMP PROFESSIONAL WITHOUT TAIL DARI']
MP,MT,MW=sh('MEDIUM');JP,JT,JW=sh('JUMBO')
lv('C12','D',MT,[450]*4+[375]);lv('C12','C',MT,[450]*2);lv('C12','C',MP,[K],[3])
lv('C12','B',MP,[K,K,K,957],n={4:'الورقة 975 – صُحح إلى 957 حسب الاستلام (أحمد 15/12)'})
lv('C12','A',MW,[K]*4+[152])
lv('C13','D',JT,[450,450]+[400]*4,n={1:'تعديل 15/12: كان 400',2:'الورقة 426 – اعتُمد 450 (أحمد 15/12)، محسوب وليس عدّاً'})
lv('C13','C',JT,[400,375],n={1:'تعديل 15/12: كان Professional 1,000',2:'تعديل 15/12: كان Professional 1,000'});lv('C13','C',JP,[K,K,965],[3,4,5],{5:'الورقة: Tail On – حُسب Professional'})
lv('C13','B',JP,[K,K],[3,4],{3:'بالت خامس اعتمده أحمد 15/12 – الموقع يُؤكد',4:'الورقة: Professional Tail On – حُسب Professional'})
lv('C13','A',JW,[K]*4+[867],n={5:'867 – تعديل أحمد 16/12 (كان 864) – الموقع يُؤكد'})
LP,LT,LW=sh('LARGE');RS='REGULAR CHICKEN STRIPS DOUX 12X700G'
lv('C14','D',LT,[400]*6,n={5:'الورقة النهائية 18/12: 400 (مطبوع 495)'})
lv('C14','C',LP,[800,800,800])
lv('C14','C',LT,[410,400],[4,5],{4:'الورقة النهائية 18/12: 410 · Tail On',5:'البالت الثامن – هامش الورقة النهائية 18/12'})
lv('C14','B',LP,[800,800,600,336],n={3:'الورقة النهائية 18/12: 600 (مطبوع 800)',4:'الورقة النهائية 18/12: 336 (كان 333)'})
lv('C14','A',LW,[K]*5,n={i:'الورقة النهائية 18/12 · أحد الخمسة بالاستلام 983 – زيادة مورد مقبولة' for i in range(1,6)})
NR='من ورقة 14/12 – لم يُراجع بعد'
lv('C15','D',RS,[800]*4,n={1:NR});lv('C15','C',RS,[K]*4,n={1:NR});lv('C15','B',RS,[K]*4,n={1:NR});lv('C15','A',RS,[800]+[K]*4,n={1:'بالورقة 1,000 – حُسب 800: بالت باقي القص (4×200 من المستوى D) – العدد والموقع يُؤكدان'})
lv('C15','بجوار الراك',RS,[1094,890],n={i:'بجوار الراك C15 (أحمد 16/12) – العدد من سند الاستلام' for i in(1,2)})
S9='SHREDDED CHEESE DARI 4X900G';S2='SHREDDED MOZZARELLA DARI 5X2 KG';S1='SHREDDED MOZZARELLA DARI 20X180G';S4='SHREDDED CHEESE DARI 8X450G'
CD='CHICKEN CUBES DARI 12X700G';CX='CHICKEN CUBES JUICY DOUX 12X700G';TE='CHICKEN TENDERS DOUX 1 KG (BREADED)';BS='BREADED SHRIMP REGULAR DARI 12X750G';BG='CHICKEN BURGERS DOUX 12X660G'
lv('B14','E',CX,[800,800,800,750]);lv('B14','D',CD,[800,800,800,700],n={4:'يُعاد عدّه (زيادة الصنف 50)'})
lv('B14','C',CX,[400],n={1:'بنموذج الراك DARI – حُسب DOUX حسب ورقة الإجمالي 16/12، يُؤكد · وبالت C-2 (500) بالنموذج فقط: لم يُحسب'});lv('B14','B',CD,[800])
lv('B17','E',S1,[400]*6);lv('B17','D',S1,[800,800,400,400,400],n={i:'يُعاد عدّه (زيادة الصنف 47)' for i in(3,4,5)});lv('B17','C',S1,[800]*3)
J18='ورقة عدّ 18/12'
lv('B18','E',S2,[400]*6,n={i:J18 for i in range(1,7)});lv('B18','D',S2,[400,400,400,400,600],n={1:J18+': 400 (كان 800)',2:J18+': 400 (كان 800)',3:J18+': 400 (كان 800)',4:J18,5:J18})
lv('B18','C',S2,[800]*4,n={i:J18 for i in range(1,5)});lv('B18','B',S2,[800,800,800,615],n={1:J18,2:J18,3:J18,4:J18+': 615 (كان 316)'})
lv('B17','B',S2,[315],n={1:J18+': بالت موزريلا 5×2 KG داخل راك 180 G'})
lv('B19','E',S4,[400]*6);lv('B19','D',S4,[800,400,400,400,400,250],n={1:'اسم المستوى مُعدّل بالقلم: المطبوع C وهو D',6:J18+': بالت 250 موجود (أحمد)'})
lv('B19','C',S4,[800,800,800,800,600],n={1:'اسم المستوى مُعدّل بالقلم: المطبوع D وهو C',5:J18+': 600 مؤكد – لو 625 يطابق'});lv('B19','B',S4,[325],n={1:J18+': 325 – لو 350 يطابق'})
for l in 'EDC': lv('B20',l,S9,[400]*6)
lv('B20','B',S9,[800,800,400,400,400]);lv('B20','A',S9,[725,800,630,800,800],n={1:'العدد مُعدّل بالنموذج – 725 من ورقة الإجمالي 16/12، يُعاد عدّه'})
NL='جرد 16/12 – الموقع يُحدد لاحقاً'
for it,q in((TE,[700]*5+[622,600,100]),(BS,[K,K,1150]),(BG,[600]*4+[670])): lv('بدون موقع',it,it,q,n={i:NL for i in range(1,9)})
REC=[(T,40000,40893,82,'ورقة توزيع الراك 19/12: C1 16,800 · C3 15,000 · C4 15,000 · C5 14,950 · C6 15,598 · C7-A 1,000'),(P,12475,13155,27,'زيادة مورد +25 · عدّ الشباب 18/12 · أمر الشراء: مطابق بزيادة'),(D1,0,4980,5,'C8-D + C8-C-3 · C-4'),(D2,5875,0,6,'C8-C-1 · C-2 + C8-B'),(CZ,0,10823,11,'12 بالت بعد القص'),(SP,0,5540,6,''),(ST,8500,0,9,''),(XS,0,5043,5,''),(NP,5500,0,6,''),(NG,0,4885,5,''),(DN,3125,0,4,''),(MP,0,4957,5,''),(MT,3075,0,7,''),(MW,0,4150,4,'زيادة مورد +2'),(JP,0,4962,5,'زيادة مورد +3'),(JT,3275,0,7,''),(JW,0,4866,5,'زيادة مورد +1'),(LP,0,4936,5,'مطابق · الورقة النهائية 18/12 · C14-B-4 = 336'),(LT,3200,0,7,'زيادة مورد +10 · الورقة النهائية 18/12 · الأرجح C14-C-4 (410)'),(LW,0,4983,5,'زيادة مورد +17 · أحد بالتات C14-A المفروض 983'),(RS,12890,5094,18,'مطابق بتأكيد أحمد 16/12 · البالتان 1,094 و890 بجوار الراك · بالت باقي القص محسوب 800'),
(S9,8600,5130,23,'B20 · زيادة جرد +25 (Future متبقي من أمر الشراء) · يُعاد عدّ A-1 (725) وA-3 (630)'),(S2,4100,7030,16,'B18 + B17-B-1 · مطابق تماماً · ورقة عدّ 18/12'),(S1,3000,4553,11,'B17 · زيادة مورد +47'),(S4,4250,4950,14,'B19 · نقص جرد −25 لحين التأكد · يُعدّ B-1 (325) وC-5 (600)'),
(CD,3850,0,4,'B14 · زيادة مورد +50 · أمر الشراء: مطابق بزيادة'),(CX,3500,0,4,'B14 · زيادة مورد +50 بقرار أحمد 18/12 · أمر الشراء مطابق بدون زيادة'),(TE,0,4822,5,'بالسند: CHICKEN NUGGETS DOUX 1 KG · بدون موقع'),(BS,3150,0,3,'بدون موقع'),(BG,3070,0,5,'بدون موقع')]
assert sum(r[4] for r in rows)==274847 and len(rows)==353,(sum(r[4] for r in rows),len(rows))
assert len({r[:3] for r in rows})==353
wb=openpyxl.Workbook();F='Arial';th=Side(style='thin',color='B7C0CE');B=Border(th,th,th,th);C=Alignment('center','center',wrap_text=True)
def title(ws,a,b,n):
    ws.sheet_view.rightToLeft=True;ws.sheet_view.showGridLines=False
    for r,t,s,h in((1,a,15,28),(2,b,10,32)):
        ws.merge_cells(start_row=r,end_row=r,start_column=1,end_column=n);c=ws.cell(r,1,t);c.font=Font(F,size=s,bold=r==1,color='FFFFFF' if r==1 else '1F3A5F');c.alignment=C;ws.row_dimensions[r].height=h
        if r==1:c.fill=PatternFill('solid',fgColor='1F3A5F')
def head(ws,r,h):
    for i,t in enumerate(h,1):
        c=ws.cell(r,i,t);c.font=Font(F,size=10,bold=True,color='FFFFFF');c.fill=PatternFill('solid',fgColor='2F5D8A');c.alignment=C;c.border=B
    ws.row_dimensions[r].height=34
def put(ws,r,vals,bold=False,fill=None):
    for i,v in enumerate(vals,1):
        c=ws.cell(r,i,v);c.font=Font(F,size=10,bold=bold);c.alignment=C;c.border=B;c.number_format='#,##0'
        if fill:c.fill=PatternFill('solid',fgColor=fill)
def cf(ws,rg,a):
    for s,f,g in(('✔','006100','C6EFCE'),('✖','9C0006','FFC7CE')): ws.conditional_formatting.add(rg,FormulaRule(formula=[f'LEFT({a},1)="{s}"'],font=Font(color=f,bold=True),fill=PatternFill('solid',fgColor=g)))
def page(ws):
    ws.page_setup.orientation='landscape';ws.page_setup.paperSize=9;ws.page_setup.fitToWidth=1;ws.page_setup.fitToHeight=0;ws.sheet_properties.pageSetUpPr=openpyxl.worksheet.properties.PageSetupProperties(fitToPage=True)
ws=wb.active;ws.title='التسكين Pallets'
title(ws,'تسكين البالتات – المنطقتان C وB (C1–C15 · B14 · B17–B20) · Pallet locations','املأ الخانة الصفراء بالعدد الفعلي عند الجرد (مثال: 800) والفرق والحالة يتحسبوا تلقائياً · المصدر: أوراق تسجيل الراك 14/12 وتعديلات 15/12 وجرد 16/12 والأوراق النهائية 18/12 وورقة توزيع Tender 19/12/2026',9)
head(ws,3,['م\n#','الموقع\nLocation','الراك\nRack','الصنف\nItem','الكراتين\nCartons','الجرد الفعلي\nPhysical','الفرق\nDiff','الحالة\nStatus','ملاحظات\nNotes'])
for i,r in enumerate(rows,4):
    put(ws,i,[i-3,(r[0] if r[0]=='بدون موقع' else f'{r[0]}-{r[1]}-{r[2]}'),r[0],r[3],r[4],None,f'=IF(F{i}="","",F{i}-E{i})',f'=IF(F{i}="","لم يُجرد",IF(F{i}=E{i},"✔ مطابق","✖ غير مطابق"))',r[5] or None],fill='EEF3F9' if r[0][1:].isdigit() and int(r[0][1:])%2 else None)
    ws.cell(i,6).fill=PatternFill('solid',fgColor='FFF2CC')
L=len(rows)+3;put(ws,L+1,['الإجمالي · Total',None,None,None,f'=SUM(E4:E{L})',f'=SUM(F4:F{L})',None,None,None],True,'D9E1F2')
cf(ws,f'H4:H{L}','H4');dv=DataValidation(type='whole',operator='between',formula1='0',formula2='5000',allow_blank=True);ws.add_data_validation(dv);dv.add(f'F4:F{L}')
ws.freeze_panes='A4';ws.auto_filter.ref=f'A3:I{L}';ws.print_title_rows='3:3';page(ws)
for c,w in zip('ABCDEFGHI',(16,12,8,50,11,13,10,15,46)):ws.column_dimensions[c].width=w
m=wb.create_sheet('المطابقة Matching')
title(m,'مطابقة الاستلام مع الراكات – المنطقتان C وB (C1–C15 · B14 · B17–B20) · Receiving vs Racks','الاستلام: ملف Receiving_Details_AreaC_2026-12-06 · الحكم على الكرتون، وعدد البالتات يختلف بسبب القص',11)
head(m,3,['الصنف\nItem','استلام Easternpak\nكرتون','استلام Future\nكرتون','إجمالي الاستلام\nكرتون','بالتات الاستلام\nPallets','كراتين الراك\nRack cartons','بالتات الراك\nRack pallets','فرق الكرتون\nDiff','فرق البالت\nPallet diff','الحالة\nStatus','ملاحظات\nNotes'])
S="'التسكين Pallets'!"
for i,(n,e,f,p,t) in enumerate(REC,4):
    put(m,i,[n,e,f,f'=B{i}+C{i}',p,f'=SUMIFS({S}$E$4:$E${L},{S}$D$4:$D${L},A{i})',f'=COUNTIFS({S}$D$4:$D${L},A{i})',f'=F{i}-D{i}',f'=G{i}-E{i}',f'=IF(H{i}=0,"✔ مطابق",IF(H{i}<0,"✖ نقص جرد",IF(ISNUMBER(SEARCH("زيادة جرد",K{i})),"▲ زيادة جرد","✔ زيادة مورد")))',t or None])
    for c in 'HI':m[f'{c}{i}'].number_format='+#,##0;-#,##0;0'
e=3+len(REC);put(m,e+1,['الإجمالي · Total']+[f'=SUM({c}4:{c}{e})' for c in 'BCDEFGHI']+[None,None],True,'D9E1F2')
for c in 'HI':m[f'{c}{e+1}'].number_format='+#,##0;-#,##0;0'
cf(m,f'J4:J{e}','J4')
q=e+5;head(m,q-1,['الراك\nRack','البالتات\nPallets','الكراتين\nCartons'])
RK=[f'C{i}' for i in range(1,16)]+['B14','B17','B18','B19','B20','بدون موقع']
for i,rk in enumerate(RK,1):
    r=q+i-1;put(m,r,[rk,f'=COUNTIFS({S}$C$4:$C${L},A{r})',f'=SUMIFS({S}$E$4:$E${L},{S}$C$4:$C${L},A{r})'])
put(m,q+21,['الإجمالي · Total',f'=SUM(B{q}:B{q+20})',f'=SUM(C{q}:C{q+20})'],True,'D9E1F2')
for c,w in zip('ABCDEFGHIJK',(50,17,15,15,14,14,14,13,12,14,42)):m.column_dimensions[c].width=w
put(m,e+2,['DARI TENDER CHICKEN BREAST 10X1 KG',8550,0,8550,9,None,None,None,None,'لم يُعدّ بعد','خارج الإجمالي حتى يُعدّ'],fill='FFF2CC')
m.freeze_panes='A4';page(m);wb.save('Zone_C_B_Pallets_Matching_2026-12-19.xlsx')
