import re,html
X='/home/claude/fz/x/'
esc=lambda t:html.escape(t,quote=False)
P=[135,135,119,135,135,135,119,119,119,119,119,119,135]+[119,119,119,119,119,135,119,119,119,119,119,135,119]
assert sum(P)==3222 and len(P)==26
KG=29269.2;KPC=KG/3222
COLS='ABCDEFGHIJKLMNOP'
def S(ref,s,t):return f'<c r="{ref}" s="{s}" t="inlineStr"><is><t xml:space="preserve">{esc(t)}</t></is></c>'
def N(ref,s,v):return f'<c r="{ref}" s="{s}"><v>{v}</v></c>'
def Fm(ref,s,f,v,txt=False):return f'<c r="{ref}" s="{s}"{" t=\"str\"" if txt else ""}><f>{esc(f)}</f><v>{esc(str(v))}</v></c>'
def B(ref,s):return f'<c r="{ref}" s="{s}"/>'
def row(r,ht,cells):return f'<row r="{r}" spans="1:16" ht="{ht}" customHeight="1" x14ac:dyDescent="0.2">{"".join(cells)}</row>'
def loc(n):
    k=n-1;return f"R2-{1+k//45:02d}-{'ABC'[(k%45)//15]}-{k%15+1}"
LF='"R2-"&TEXT($O$11+INT(({n}-1)/45),"00")&"-"&CHOOSE(INT(MOD({n}-1,45)/15)+1,"A","B","C")&"-"&(MOD(MOD({n}-1,45),15)+1)'
R=[]
fill=lambda r,s,cols:[B(f'{c}{r}',s) for c in cols]
R.append(row(1,'39.950000000000003',[S('A1',148,'توزيع البالتات – غرفة التجميد 2  ·  Freezer Room 2')]+fill(1,162,COLS[1:])))
R.append(row(2,'24',[S('A2',154,'MOZZARELLA CHEESE BLOCK (MANUFACTURING)  ·  جبنة موزريلا بلوك – تصنيع  ·  CSMBXXPL003')]+fill(2,64,COLS[1:])))
h=[('A',37),('D',38),('G',39),('J',None),('M',None)]
R.append(row(4,'20.100000000000001',[S('A4',146,'البالتات  ·  Pallets'),B('B4',147),B('C4',147),S('D4',146,'الكراتين  ·  Cartons'),B('E4',147),B('F4',147),S('G4',146,'الوزن (كجم)  ·  Kg'),B('H4',147),B('I4',147),S('J4',146,'الوزن (طن)  ·  Tons'),B('K4',147),B('L4',147),S('M4',146,'أوراكل كرتون  ·  Oracle'),B('N4',147),B('O4',147),B('P4',147)]))
OR="SUMIFS('استلام المجمد'!$F$8:$F$19,'استلام المجمد'!$D$8:$D$19,\"CSMBXXPL003\")"
ORK="SUMIFS('استلام المجمد'!$H$8:$H$19,'استلام المجمد'!$D$8:$D$19,\"CSMBXXPL003\")"
R.append(row(5,'30',[Fm('A5',164,'COUNT(E24:E36)+COUNT(M24:M36)',26),B('B5',151),B('C5',151),Fm('D5',176,'E38+M38',3222),B('E5',151),B('F5',151),Fm('G5',176,'F38+N38',KG),B('H5',151),B('I5',151),Fm('J5',180,'H38+P38',KG/1000),B('K5',151),B('L5',151),Fm('M5',176,OR,3294),B('N5',151),B('O5',151),B('P5',151)]))
R.append(row(7,'23.1',[S('A7',161,'المصدر  ·  Source'),*fill(7,162,'BCD'),S('E7',161,'بالتات  ·  Pallets'),*fill(7,162,'FG'),S('H7',161,'المستلم  ·  Received'),*fill(7,162,'IJ'),S('K7',161,'سند التحويل  ·  Oracle'),*fill(7,162,'LM'),S('N7',161,'الفرق  ·  Diff'),*fill(7,162,'OP')]))
R.append(row(8,'23.1',[S('A8',183,'كرتون · شاحنات 1 و 3 (عمرو + طلعت)'),*fill(8,184,'BCD'),Fm('E8',182,'COUNT(E24:E36)+COUNT(M24:M36)',26),*fill(8,156,'FG'),Fm('H8',173,'E38+M38',3222),*fill(8,156,'IJ'),Fm('K8',157,OR,3294),*fill(8,156,'LM'),Fm('N8',158,'H8-K8',-72),*fill(8,156,'OP')]))
R.append(row(9,'23.1',[S('A9',171,'الوزن كجم  ·  Weight kg'),*fill(9,172,'BCD'),B('E9',182),*fill(9,156,'FG'),Fm('H9',173,'F38+N38',KG),*fill(9,156,'IJ'),Fm('K9',157,ORK,30785.281),*fill(9,156,'LM'),Fm('N9',158,'H9-K9',round(KG-30785.281,3)),*fill(9,156,'OP')]))
R.append('<row r="10" spans="1:16" ht="9.95" customHeight="1" x14ac:dyDescent="0.2"/>')
R.append(row(11,'26.1',[S('A11',170,'خريطة الراك (مقترحة)  ·  Proposed rack map'),*fill(11,64,'BCDEFG'),S('H11',163,'كجم / كرتون'),B('I11',64),Fm('J11',166,'29269.2/3222',KPC),B('K11',167),S('L11',163,'رقم الراك  ·  Rack'),B('M11',64),B('N11',64),N('O11',166,1),B('P11',167)]))
R.append(row(12,'32.1',[S('A12',14,'المستوى\nLevel')]+[N(f'{c}12',14,i) for i,c in enumerate(COLS[1:],1)]))
# map refs: pallet n -> cell
ref=lambda n:f'E{23+n}' if n<=13 else f'M{23+n-13}'
R.append(row(13,'32.1',[S('A13',15,'C  علوي')]+[B(f'{c}13',48) for c in COLS[1:]]))
R.append(row(14,'32.1',[S('A14',15,'B  وسط')]+[Fm(f'{c}14',44,ref(15+i),P[14+i]) if 15+i<=26 else B(f'{c}14',48) for i,c in enumerate(COLS[1:],1)]))
R.append(row(15,'32.1',[S('A15',15,'A  أرضي')]+[Fm(f'{c}15',44,ref(i),P[i-1]) for i,c in enumerate(COLS[1:],1)]))
R.append('<row r="16" spans="1:16" ht="8.1" customHeight="1" x14ac:dyDescent="0.2"/>')
R.append(row(17,'20.100000000000001',[S('A17',168,'موزريلا  ·  Mozzarella'),*fill(17,169,'BCD'),S('K17',185,'فاضي  ·  Empty'),*fill(17,186,'LMN')]))
R.append(row(18,'48',[S('A18',165,'المواقع مقترحة: الراك = 3 صفوف (A أرضي، B وسط، C علوي) × 15 بالت = 45 بالت. البدء من الأرضي A ثم B · ترتيب البالتات حسب ورقة التسجيل اليدوي (26 بالت: 8 × 135 + 18 × 119).')]+fill(18,64,COLS[1:])))
R.append(row(22,'24',[S('A22',179,'بالتات 1 – 13'),*fill(22,169,'BCDEFGH'),S('I22',159,'بالتات 14 – 26'),*fill(22,160,'JKLMNOP')]))
hd=lambda c0,c1,c2,c3,c4:[S(f'{c0}23',14,'#'),S(f'{c1}23',161,'الموقع  ·  Location'),B(f'{chr(ord(c1)+1)}23',162),B(f'{chr(ord(c1)+2)}23',162),S(f'{c2}23',14,'كرتون'),S(f'{c3}23',161,'كجم  ·  Kg'),B(f'{chr(ord(c3)+1)}23',162),S(f'{c4}23',14,'طن')]
R.append(row(23,'21.95',hd('A','B','E','F','H')+hd('I','J','M','N','P')))
for i in range(13):
    r=24+i;a=i+1;b=i+14
    R.append(row(r,'18.95',[N(f'A{r}',2,a),Fm(f'B{r}',155,LF.format(n=f'A{r}'),loc(a),True),B(f'C{r}',156),B(f'D{r}',156),N(f'E{r}',16,P[a-1]),Fm(f'F{r}',157,f'E{r}*$J$11',P[a-1]*KPC),B(f'G{r}',156),Fm(f'H{r}',17,f'F{r}/1000',P[a-1]*KPC/1000),
     N(f'I{r}',2,b),Fm(f'J{r}',155,LF.format(n=f'I{r}'),loc(b),True),B(f'K{r}',156),B(f'L{r}',156),N(f'M{r}',16,P[b-1]),Fm(f'N{r}',157,f'M{r}*$J$11',P[b-1]*KPC),B(f'O{r}',156),Fm(f'P{r}',17,f'N{r}/1000',P[b-1]*KPC/1000)]))
R.append(row(37,'18.95',[B(f'{c}37',s) for c,s in zip(COLS,[2,155,156,156,16,157,156,17,2,155,156,156,16,157,156,17])]))
sa=sum(P[:13]);sb=sum(P[13:])
R.append(row(38,'24',[S('A38',177,'الإجمالي  ·  Total'),*fill(38,175,'BCD'),Fm('E38',18,'SUM(E24:E37)',sa),Fm('F38',174,'SUM(F24:F37)',sa*KPC),B('G38',175),Fm('H38',19,'SUM(H24:H37)',sa*KPC/1000),S('I38',177,'الإجمالي  ·  Total'),*fill(38,175,'JKL'),Fm('M38',18,'SUM(M24:M37)',sb),Fm('N38',174,'SUM(N24:N37)',sb*KPC),B('O38',175),Fm('P38',19,'SUM(P24:P37)',sb*KPC/1000)]))
M=['A1:P1','A2:P2','A4:C4','D4:F4','G4:I4','J4:L4','M4:P4','A5:C5','D5:F5','G5:I5','J5:L5','M5:P5']
for r in (7,8,9):M+=[f'A{r}:D{r}',f'E{r}:G{r}',f'H{r}:J{r}',f'K{r}:M{r}',f'N{r}:P{r}']
M+=['A11:G11','H11:I11','J11:K11','L11:N11','O11:P11','A17:D17','K17:N17','A18:P18','A22:H22','I22:P22']
for r in list(range(23,38)):M+=[f'B{r}:D{r}',f'F{r}:G{r}',f'J{r}:L{r}',f'N{r}:O{r}']
M+=['A38:D38','F38:G38','I38:L38','N38:O38']
src=open(X+'xl/worksheets/sheet6.xml').read()
head=src[:src.index('<sheetData>')].replace('{00000000-0001-0000-0200-000000000000}','{00000000-0001-0000-0900-000000000000}').replace('codeName="ورقة6"','codeName="ورقة9"').replace('<dimension ref="A1:P45"/>','<dimension ref="A1:P38"/>')
xml=head+'<sheetData>'+''.join(R)+'</sheetData>'+f'<mergeCells count="{len(M)}">'+''.join(f'<mergeCell ref="{m}"/>' for m in M)+'</mergeCells><printOptions horizontalCentered="1"/><pageMargins left="0.4" right="0.4" top="0.4" bottom="0.4" header="0.5" footer="0.5"/><pageSetup paperSize="9" orientation="portrait"/></worksheet>'
open(X+'xl/worksheets/sheet8.xml','w').write(xml)
wb=open(X+'xl/workbook.xml').read()
if 'غرفة التجميد 2' not in wb:
    wb=wb.replace('<sheet name="غرفة التجميد 1" sheetId="3" r:id="rId6"/>','<sheet name="غرفة التجميد 1" sheetId="3" r:id="rId6"/><sheet name="غرفة التجميد 2" sheetId="9" r:id="rId20"/>')
    def sh(m):
        i=int(m.group(1));return f'localSheetId="{i+1 if i>=6 else i}"'
    wb=re.sub(r'localSheetId="(\d+)"',sh,wb)
    wb=wb.replace('</definedNames>',"<definedName name=\"_xlnm.Print_Area\" localSheetId=\"6\">'غرفة التجميد 2'!$A$1:$P$38</definedName></definedNames>")
    open(X+'xl/workbook.xml','w').write(wb)
    rl=open(X+'xl/_rels/workbook.xml.rels').read().replace('</Relationships>','<Relationship Id="rId20" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet8.xml"/></Relationships>')
    open(X+'xl/_rels/workbook.xml.rels','w').write(rl)
    ct=open(X+'[Content_Types].xml').read().replace('<Override PartName="/xl/worksheets/sheet7.xml"','<Override PartName="/xl/worksheets/sheet8.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/><Override PartName="/xl/worksheets/sheet7.xml"')
    open(X+'[Content_Types].xml','w').write(ct)
print(sa,sb)
