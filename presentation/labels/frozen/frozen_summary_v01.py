import re,html,math
X='/home/claude/fz/x/'
esc=lambda t:html.escape(t,quote=False)
# styles
st=open(X+'xl/styles.xml').read()
m=re.search(r'<cellXfs count="(\d+)">',st);n=int(m.group(1))
xf=re.findall(r'<xf [^>]*?(?:/>|>.*?</xf>)',st[m.end():st.index('</cellXfs>')])
new=[xf[166].replace('numFmtId="167"','numFmtId="3"'),xf[166].replace('numFmtId="167"','numFmtId="4"'),xf[7].replace('numFmtId="3"','numFmtId="9"'),xf[9]]
assert 'numFmtId="167"' in xf[166]
YI,YD,PC=n,n+1,n+2
if 'summary_styles' not in st:
    st=st.replace(m.group(0),f'<cellXfs count="{n+3}">').replace('</cellXfs>',''.join(new[:3])+'</cellXfs>',1)
    open(X+'xl/styles.xml','w').write(st)
# 1) add JCS28047 to receiving sheet row 17
s4=open(X+'xl/worksheets/sheet4.xml').read()
if 'JCS28047' not in s4:
    r=17;old=re.search(r'<row r="17".*?</row>',s4).group(0)
    I=lambda ref,sty,t:f'<c r="{ref}" s="{sty}" t="inlineStr"><is><t xml:space="preserve">{esc(t)}</t></is></c>'
    newr=(f'<row r="17" spans="1:11" ht="38.1" customHeight="1" x14ac:dyDescent="0.2"><c r="A17" s="2"><f t="shared" si="0"/><v>10</v></c><c r="B17" s="3"/>'+I('C17',4,'JCS28047')+I('D17',5,'CHPKNORU03T')+I('E17',6,'CHICKEN B/L S/L BREAST NOOR W/OUT INNER FILLET BULK 15 KG\nصدور دجاج نور بدون الفيليه الداخلي – سائب 15 كجم')+
      '<c r="F17" s="7"><v>686</v></c><c r="G17" s="8"><v>15</v></c><c r="H17" s="7"><f t="shared" si="1"/><v>10290</v></c><c r="I17" s="9"><f t="shared" si="2"/><v>10.29</v></c>'+I('J17',5,'مستلمة – بدون مستند بالملف')+'<c r="K17" s="7"/></row>')
    s4=s4.replace(old,newr)
    s4=s4.replace('<v>5</v></c>','<v>6</v></c>',1) if 'COUNTIF(C8:C19' in s4 else s4
    s4=s4.replace('<f>SUM(F8:F19)</f><v>8132</v>','<f>SUM(F8:F19)</f><v>8818</v>').replace('<f>SUM(H8:H19)</f><v>114443.281</v>','<f>SUM(H8:H19)</f><v>124733.281</v>').replace('<f>SUM(I8:I19)</f><v>114.443281</v>','<f>SUM(I8:I19)</f><v>124.733281</v>')
    open(X+'xl/worksheets/sheet4.xml','w').write(s4)
# 2) summary sheet
D=[('CHPKSEBR003','CHICKEN BONELESS SKINLESS BREAST SEARA 1*15 KG','صدور سيارا',35529,3200,3200,80,15,''),
   ('CSMBXXPL003','MOZZARELLA CHEESE BLOCK (MANUFACTURING)','موزريلا',24126,3294,3222,124,9.35,'بالت 119 / 135 · المتوسط 124'),
   ('MTPTFLAU001','MUTTON TRIMMINGS 50CL FLETCHER','ضأن 50CL',11499,1638,1648,45,21.77,'كراتين 21 / 25 / 27 كجم'),
   ('CHPKNORU03T','CHICKEN B/L S/L BREAST NOOR W/OUT INNER FILLET BULK 15 KG','صدور نور',2440,686,686,80,15,'JCS28047 معتمدة مستلمة'),
   ('CHPKNORU001','RM- STRIPS CHICKEN B/L S/L BREAST NOOR INNER FILLET 15 KG','فيليه نور',1510,0,0,80,15,'كرتون/بالت افتراضي'),
   ('CHPKSEBR008','RM- STRIPS CHICKEN B/L S/L BREAST SEARA INNER FILLET 15 KG','فيليه سيارا',6074,0,0,80,15,'كرتون/بالت افتراضي'),
   ('CHPNSEBR01T','CHICKEN SKIN SEARA 1*15 KG','جلد سيارا',6860,0,0,80,15,'كرتون/بالت افتراضي'),
   ('MTPTFLAU003','MUTTON TRIMMINGS 65CL FLETCHER','ضأن 65CL',114,0,0,45,21.77,'كرتون/بالت افتراضي')]
C='ABCDEFGHIJKLMNO'
def S(ref,s,t):return f'<c r="{ref}" s="{s}" t="inlineStr"><is><t xml:space="preserve">{esc(t)}</t></is></c>'
def N(ref,s,v):return f'<c r="{ref}" s="{s}"><v>{v}</v></c>'
def F(ref,s,f,v,txt=False):return f'<c r="{ref}" s="{s}"{" t=\"str\"" if txt else ""}><f>{esc(f)}</f><v>{esc(str(v))}</v></c>'
def B(ref,s):return f'<c r="{ref}" s="{s}"/>'
def row(r,ht,cells):return f'<row r="{r}" spans="1:15" ht="{ht}" customHeight="1" x14ac:dyDescent="0.2">{"".join(cells)}</row>'
R=[];M=[]
R.append(row(1,'39.95',[S('A1',148,'ملخص نقل المجمد – جدة ← مصنع اللحوم الجديد  ·  Frozen Stock Transfer Summary')]+[B(f'{c}1',162) for c in C[1:]]));M.append('A1:O1')
R.append(row(2,'24',[S('A2',154,'Stock · Oracle · Received · Remaining · Pallets · Trucks  ·  الاستوك والمستلم والمتبقي والبالتات والسيارات')]+[B(f'{c}2',64) for c in C[1:]]));M.append('A2:O2')
tot={}
rem=[d[3]-d[5] for d in D];pal=[0 if x<=0 else math.ceil(x/d[6]) for x,d in zip(rem,D)];rkg=[x*d[7] for x,d in zip(rem,D)]
TS=sum(d[3] for d in D);TO=sum(d[4] for d in D);TR=sum(d[5] for d in D);TM=sum(rem);TP=sum(pal);TK=sum(rkg)
K=[('B','C','الاستوك قبل النقل  ·  Stock','D20',TS),('D','E','المستلم  ·  Received','F20',TR),('F','G','الفرق  ·  Diff','G20',TR-TO),('H','I','المتبقي  ·  Remaining','H20',TM),('J','K','البالتات المطلوبة  ·  Pallets','K20',TP),('L','M','السيارات المتوقعة  ·  Trucks','ROUNDUP(M20/$N$7,0)',math.ceil(TK/24000)),('N','O','سيارات وصلت  ·  Arrived',"'استلام المجمد'!A5",6)]
c4=[B('A4',147)];c5=[B('A5',151)]
for a,b,lab,f,v in K:
    c4+=[S(f'{a}4',146,lab),B(f'{b}4',147)];c5+=[F(f'{a}5',176,f,v),B(f'{b}5',151)];M+=[f'{a}4:{b}4',f'{a}5:{b}5']
R.append(row(4,'20.1',c4));R.append(row(5,'30',c5))
R.append(row(7,'23.1',[S('A7',163,'الإعدادات  ·  Settings'),B('B7',64),B('C7',64),S('D7',183,'كرتون/بالت ووزن الكرتون في الخانات الصفراء قابلة للتعديل · الحساب يتحدث تلقائياً'),*[B(f'{c}7',184) for c in 'EFGHIJ'],S('K7',163,'حمولة السيارة كجم  ·  Truck kg'),B('L7',64),B('M7',64),N('N7',YI,24000),B('O7',167)]));M+=['A7:C7','D7:J7','K7:M7','N7:O7']
H=['#','الكود  ·  Code','الصنف  ·  Item','الاستوك قبل النقل\nStock','أوراكل محوّل\nOracle','المستلم فعلياً\nReceived','الفرق\nDiff','المتبقي\nRemaining','نسبة الاستلام\nDone %','كرتون / بالت\nCtn / Pallet','البالتات المطلوبة\nPallets','كجم / كرتون\nKg / Ctn','المتبقي كجم\nRemaining kg','الحالة\nStatus','ملاحظة\nNote']
R.append(row(9,'36',[S(f'{c}9',1,h) for c,h in zip(C,H)]))
OR="SUMIFS('استلام المجمد'!$F$8:$F$19,'استلام المجمد'!$D$8:$D$19,B{r})"
for i,d in enumerate(D):
    r=10+i;code,en,ar,stk,o,rc,cpp,kpc,note=d;g=rc-o
    stt='✔ مطابق' if g==0 else ('✖ عجز' if g<0 else '▲ زيادة')
    if o==0: stt='— لم يُنقل'
    R.append(row(r,'40',[F(f'A{r}',2,f'ROW()-9',i+1),S(f'B{r}',5,code),S(f'C{r}',6,f'{en}\n{ar}'),N(f'D{r}',7,stk),F(f'E{r}',7,OR.format(r=r),o),N(f'F{r}',YI,rc),F(f'G{r}',7,f'F{r}-E{r}',g),F(f'H{r}',7,f'D{r}-F{r}',stk-rc),F(f'I{r}',PC,f'IF(D{r}=0,0,F{r}/D{r})',rc/stk),N(f'J{r}',YI,cpp),F(f'K{r}',7,f'IF(H{r}<=0,0,ROUNDUP(H{r}/J{r},0))',pal[i]),N(f'L{r}',YD,kpc),F(f'M{r}',7,f'H{r}*L{r}',rkg[i]),F(f'N{r}',5,f'IF(E{r}=0,"— لم يُنقل",IF(G{r}=0,"✔ مطابق",IF(G{r}<0,"✖ عجز","▲ زيادة")))',stt,True),S(f'O{r}',5,note)]))
R.append(row(18,'4',[]))
R.append('<row r="19" spans="1:15" ht="4" customHeight="1" x14ac:dyDescent="0.2"/>')
R.append(row(20,'30',[S('A20',149,'الإجمالي  ·  Total'),B('B20',75),B('C20',75),F('D20',10,'SUM(D10:D17)',TS),F('E20',10,'SUM(E10:E17)',TO),F('F20',10,'SUM(F10:F17)',TR),F('G20',10,'SUM(G10:G17)',TR-TO),F('H20',10,'SUM(H10:H17)',TM),F('I20',10,'IF(D20=0,0,F20/D20)',TR/TS),B('J20',11),F('K20',10,'SUM(K10:K17)',TP),B('L20',11),F('M20',10,'SUM(M10:M17)',TK),B('N20',11),B('O20',11)]));M.append('A20:C20')
# fix percent style in total
R[-1]=R[-1].replace('<c r="I20" s="10">',f'<c r="I20" s="{PC}">')
notes=['• المستلم فعلياً من ورق التسجيل اليدوي: الموزريلا 3,222 (−72) · اللحم 1,648 (+10) · صدور سيارا 15/12 مطابقة 3,200 · شحنة JCS28047 نور 686 معتمدة مستلمة.',
'• البالتات = المتبقي ÷ كرتون/بالت (تقريب لأعلى): سيارا 80 · موزريلا 124 متوسط (119/135) · ضأن 45 من الاستلام · الأصناف التي لم تُنقل محسوبة افتراضياً (80 للدجاج 15 كجم · 45 للضأن) وتُعدّل بالخانات الصفراء.',
'• السيارات المتوقعة = المتبقي كجم ÷ حمولة السيارة (24,000 كجم حسب سيارات 15/12) · المقارنة بعدد الكراتين والوزن فقط.']
for k,t in enumerate(notes):
    r=22+k;R.append(row(r,'22',[S(f'A{r}',165,t)]+[B(f'{c}{r}',64) for c in C[1:]]));M.append(f'A{r}:O{r}')
r=26;R.append(row(r,'24',[S(f'A{r}',163,'أعدها · Prepared: أحمد سادات'),*[B(f'{c}{r}',64) for c in 'BCDE'],S(f'F{r}',163,'المراجع · Reviewer: ____________'),*[B(f'{c}{r}',64) for c in 'GHIJ'],S(f'K{r}',163,'التاريخ · Date: ____________'),*[B(f'{c}{r}',64) for c in 'LMNO']]));M+=[f'A{r}:E{r}',f'F{r}:J{r}',f'K{r}:O{r}']
src=open(X+'xl/worksheets/sheet6.xml').read()
head=src[:src.index('<sheetData>')]
head=re.sub(r'xr:uid="\{[^}]*\}"','xr:uid="{00000000-0001-0000-0A00-000000000000}"',head).replace('codeName="ورقة6"','codeName="ورقة10"').replace('<dimension ref="A1:P45"/>','<dimension ref="A1:O26"/>')
head=re.sub(r'<sheetView [^>]*>.*?</sheetView>','<sheetView showGridLines="0" rightToLeft="1" tabSelected="1" workbookViewId="0"><pane ySplit="9" topLeftCell="A10" activePane="bottomLeft" state="frozen"/><selection pane="bottomLeft" activeCell="F10" sqref="F10"/></sheetView>',head,flags=re.S)
head=re.sub(r'<cols>.*?</cols>','<cols><col min="1" max="1" width="5" customWidth="1"/><col min="2" max="2" width="16" customWidth="1"/><col min="3" max="3" width="52" customWidth="1"/><col min="4" max="13" width="12" customWidth="1"/><col min="14" max="14" width="12" customWidth="1"/><col min="15" max="15" width="22" customWidth="1"/></cols>',head,flags=re.S)
head=head.replace('<pageSetUpPr fitToPage="1"/>','<pageSetUpPr fitToPage="1"/>')
xml=head+'<sheetData>'+''.join(R)+f'</sheetData><mergeCells count="{len(M)}">'+''.join(f'<mergeCell ref="{x}"/>' for x in M)+'</mergeCells><printOptions horizontalCentered="1"/><pageMargins left="0.3" right="0.3" top="0.4" bottom="0.4" header="0.3" footer="0.3"/><pageSetup paperSize="9" orientation="landscape" fitToHeight="1"/></worksheet>'
open(X+'xl/worksheets/sheet9.xml','w').write(xml)
wb=open(X+'xl/workbook.xml').read()
if 'ملخص النقل' not in wb:
    # put summary first
    wb=wb.replace('<sheets>','<sheets><sheet name="ملخص النقل" sheetId="10" r:id="rId21"/>')
    wb=re.sub(r'localSheetId="(\d+)"',lambda m:f'localSheetId="{int(m.group(1))+1}"',wb)
    wb=wb.replace('</definedNames>',"<definedName name=\"_xlnm.Print_Area\" localSheetId=\"0\">'ملخص النقل'!$A$1:$O$26</definedName></definedNames>")
    wb=re.sub(r'activeTab="\d+"','activeTab="0"',wb).replace('firstSheet="','firstSheet="')
    open(X+'xl/workbook.xml','w').write(wb)
    rl=open(X+'xl/_rels/workbook.xml.rels').read().replace('</Relationships>','<Relationship Id="rId21" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet9.xml"/></Relationships>')
    open(X+'xl/_rels/workbook.xml.rels','w').write(rl)
    ct=open(X+'[Content_Types].xml').read().replace('<Override PartName="/xl/worksheets/sheet7.xml"','<Override PartName="/xl/worksheets/sheet9.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/><Override PartName="/xl/worksheets/sheet7.xml"')
    open(X+'[Content_Types].xml','w').write(ct)
    ap=open(X+'docProps/app.xml').read()
    ap=ap.replace('<vt:lpstr>ورقة التوزيع</vt:lpstr>','<vt:lpstr>ملخص النقل</vt:lpstr><vt:lpstr>ورقة التوزيع</vt:lpstr>',1).replace('<vt:vector size="16" baseType="lpstr">','<vt:vector size="17" baseType="lpstr">')
    ap=re.sub(r'(<vt:lpstr>أوراق العمل</vt:lpstr></vt:variant><vt:variant><vt:i4>)8(</vt:i4>)',r'\g<1>9\g<2>',ap)
    open(X+'docProps/app.xml','w').write(ap)
# untab-select other sheets
import glob
for p in glob.glob(X+'xl/worksheets/sheet[1-8].xml'):
    t=open(p).read();t2=t.replace(' tabSelected="1"','')
    if t2!=t:open(p,'w').write(t2)
print(TS,TO,TR,TM,TP,round(TK),math.ceil(TK/24000))
