# Rack recording forms for all remaining items – same design as the 18/12 forms
import re, html, subprocess, collections
SRC=open('/home/claude/wms/presentation/labels/zone_c_matching/build_v11.py').read()
ns={}; exec(SRC[:SRC.index('wb=openpyxl.Workbook()')], ns)
ROWS=ns['rows']; REC={r[0]:r for r in ns['REC']}
T=open('build_form_B19.py').read()
g={}; exec(T[:T.index('B19={')], g)            # FONTS, BASE, K ...
EXTRA=re.search(r"EXTRA='''(.*?)'''", T, re.S).group(1)
E=html.escape
V='v01'; D='2026-12-18'
# ---------- items: key -> (EN display name, docs, PO lines, verdict override, probability rows) ----------
def d(doc,sup,dt,br,p,q,sm=''): return (doc,sup,dt,br,p,q,sm)
EP='Easternpak'; FU='Future'
IT={
'T':(ns['T'],'DARI TENDER CHICKEN BREAST 5 X 2 KG',
 [d('Invoice CRL22616042',EP,'17/11/2026','20×1000',20,20000),d('Invoice CRL22616581',EP,'26/11/2026','20×1000',20,20000,'LM 577750'),
  d('DN 206387',FU,'22/11/2026','20×1000',20,20000),d('DN 206395',FU,'22/11/2026','4×1000 + 545',5,4545),d('DN 206748',FU,'06/12/2026','15×1000 + 735 + 613',17,16348,'مع DN 206747 · سيارة 1755')],
 'Easternpak: أمر الشراء 43,000 · المستلم 40,000 · 🟡 متبقي 3,000 · Future: أمر الشراء 40,000 · المستلم 40,893 · 🔵 بزيادة +893',None,
 [('1','بالت تجميع الكسر','الكسر 545 + 735 + 613 = 1,893 → بالت 1,000 + بالت <b>893</b> · بالت الـ 893 غير مسجل في أي راك','893','ابحث في C7 (B-2 · B-3 · B-4 · A-4 · A-5) أو بجوار الراك'),
  ('2','C3-D-4 · C6-D-4','بواقي القص (600 و200) – تُعدّ إن لم يوجد البالت','600 / 200','')]),
'D1':(ns['D1'],'DOUX TENDER CHICKEN BREAST 1 KG',
 [d('DN 206200',FU,'12/11/2026','4×1000 + 980',5,4980,'CARTON FOR TENDERIZED - DOUX 1 KG')],
 'Future: أمر الشراء 8,500 · 🟡 متبقي 3,520',None,[]),
'D2':(ns['D2'],'DOUX TENDER CHICKEN BREAST 5 X 2 KG',
 [d('LM 577316',EP,'21/11/2026','5×1000 + 875',6,5875,'CRL22616188')],
 'Easternpak: أمر الشراء 5,500 · 🔵 بزيادة +375',None,[]),
'CZ':(ns['CZ'],'DOUX CHEESY CHICKEN STRIPS 12 X 700 G',
 [d('DN 206280',FU,'16/11/2026','5×1000 + 783',6,5783),d('DN 206277/2',FU,'16/11/2026','4×1000 + 1,040',5,5040)],
 'Future: أمر الشراء 3,000 · المستلم 10,823 · 🔥 زيادة ضخمة +7,823',None,[]),
'SP':(ns['SP'],'DOUX SPICY (HOT) STRIPS 12 X 700 G',
 [d('DN 206204',FU,'12/11/2026','4×1000',4,4000),d('DN 206277/2',FU,'16/11/2026','1000 + 540',2,1540)],
 'Future: أمر الشراء 9,000 · 🟡 متبقي 3,460 · Easternpak: أمر الشراء 9,000 · 🔴 لم يُستلم',None,[]),
'ST':(ns['ST'],'DARI CHICKEN STRIPS PROFESSIONAL 10 X 1 KG',
 [d('Invoice CRL22615949',EP,'14/11/2026','8×1000 + 500',9,8500)],'Easternpak: أمر الشراء 8,000 · 🔵 بزيادة +500',None,[]),
'XS':(ns['XS'],'DOUX EXTRA SPICY STRIPS 12 X 700 G',
 [d('DN 206277/1',FU,'16/11/2026','4×1000 + 1,043',5,5043)],'Future: أمر الشراء 6,000 · 🟡 متبقي 957',None,[]),
'NP':(ns['NP'],'DARI CHICKEN NUGGETS PROFESSIONAL 10 X 1 KG',
 [d('Invoice CRL22615949',EP,'14/11/2026','5×1000 + 500',6,5500)],'Easternpak: أمر الشراء 5,000 · 🔵 بزيادة +500 · Future: أمر الشراء 5,000 · 🔴 لم يُستلم','تقسيم Professional / عادي في C11 محسوب من الاستلام',[]),
'NG':(ns['NG'],'DARI CHICKEN NUGGETS 1 KG',
 [d('DN 206200',FU,'12/11/2026','4×1000 + 885',5,4885)],'Future: ⚪ خارج أمر الشراء','تقسيم Professional / عادي في C11 محسوب من الاستلام',[]),
'DN':(ns['DN'],'DOUX CHICKEN NUGGETS 12 X 700 G',
 [d('Invoice CRL22615957',EP,'15/11/2026','—',4,3125)],'Easternpak: أمر الشراء 3,000 · 🔵 بزيادة +125',None,[]),
'MP':(ns['MP'],'DARI MEDIUM SHRIMP PROFESSIONAL 5 X 2 KG',
 [d('DN 206200',FU,'12/11/2026','3×1000',3,3000),d('DN 206201',FU,'12/11/2026','1000 + 957',2,1957)],'Future: أمر الشراء 3,000 · 🔥 زيادة ضخمة +1,957',None,[]),
'MT':(ns['MT'],'DARI MEDIUM SHRIMP TAIL ON PROFESSIONAL 5 X 2 KG',
 [d('Invoice CRL22616047',EP,'15/11/2026','6×500 + 75',7,3075,'Manifest 577134')],'Easternpak: أمر الشراء 3,000 · 🔵 بزيادة +75',None,[]),
'MW':(ns['MW'],'DARI MEDIUM SHRIMP PROFESSIONAL WITHOUT TAIL 5 X 2 KG',
 [d('DN 206201',FU,'12/11/2026','3×1000 + 1,150',4,4150)],'Future: أمر الشراء 3,000 · 🔵 بزيادة +1,150',None,
 [('1','C12-A-5 (152)','بالت الكسر – الإذن فيه بالت 1,150، وعلى الراك 4×1000 + 152','150','')]),
'JP':(ns['JP'],'DARI JUMBO SHRIMP PROFESSIONAL 5 X 2 KG',
 [d('DN 206204',FU,'12/11/2026','4×1000 + 962',5,4962)],'Future: أمر الشراء 3,000 · 🔥 زيادة ضخمة +1,962',None,
 [('1','C13-C-5 (965)','بالت الكسر – بالإذن 962','962','')]),
'JT':(ns['JT'],'DARI JUMBO SHRIMP TAIL ON PROFESSIONAL 5 X 2 KG',
 [d('Invoice CRL22616047',EP,'15/11/2026','6×500 + 275',7,3275,'Manifest 577134')],'Easternpak: أمر الشراء 3,000 · 🔵 بزيادة +275',None,[]),
'JW':(ns['JW'],'DARI JUMBO SHRIMP PROFESSIONAL WITHOUT TAIL 5 X 2 KG',
 [d('DN 206280',FU,'16/11/2026','4×1000 + 866',5,4866)],'Future: أمر الشراء 3,000 · 🔥 زيادة ضخمة +1,866',None,
 [('1','C13-A-5 (867)','بالت الكسر – بالإذن 866','866','')]),
'LP':(ns['LP'],'DARI LARGE SHRIMP PROFESSIONAL 5 X 2 KG',
 [d('DN 206204',FU,'12/11/2026','4×1000 + 936',5,4936)],'Future: أمر الشراء 3,000 · 🔥 زيادة ضخمة +1,936',None,[]),
'RS':(ns['RS'],'DOUX REGULAR CHICKEN STRIPS 12 X 700 G',
 [d('LM 577316',EP,'21/11/2026','12×1000 + 890',13,12890,'CRL22616188'),d('DN 206280',FU,'16/11/2026','4×1000 + 1,094',5,5094)],
 'Easternpak: أمر الشراء 12,000 · 🔵 بزيادة +890 · Future: أمر الشراء 11,000 · 🟡 متبقي 5,906','البالتان 1,094 و890 بجوار الراك C15 (أحمد 16/12)',[]),
'S1':(ns['S1'],'DARI SHREDDED MOZZARELLA 20 X 180 G',
 [d('Invoice CRL22615949',EP,'14/11/2026','6×500',6,3000),d('DN 206280',FU,'16/11/2026','4×1000',4,4000),d('DN 206277/1',FU,'16/11/2026','553',1,553)],
 'Easternpak: أمر الشراء 3,000 · 🟢 مطابق · Future: أمر الشراء 2,000 · 🔥 زيادة ضخمة +2,553',None,
 [('1','B17-D-3 · D-4 · D-5 (400)','البالتات المعلّمة للعدّ في نموذج 16/12','400',''),('2','بالت الكسر 553','بالإذن 553 – تجمّع مع بواقي القص','553','')]),
'CD':(ns['CD'],'DARI CHICKEN CUBES 12 X 700 G',
 [d('Invoice CRL22615815',EP,'12/11/2026','3×1000 + 850',4,3850,'Manifest 576809')],'Easternpak: أمر الشراء 3,500 · 🔵 بزيادة +350',None,
 [('1','B14-D-4 (700)','بالت الكسر – بالمانيفست 850 بعد القص','700',''),('2','B14-C-2 (500)','في نموذج الراك فقط ولم يُحسب – يُؤكد وجوده وصنفه','—','')]),
'CX':(ns['CX'],'DOUX CHICKEN CUBES JUICY 12 X 700 G',
 [d('Invoice CRL22615815',EP,'12/11/2026','3×1000 + 500',4,3500,'Manifest 576809')],'Easternpak: أمر الشراء 3,500 · 🟢 مطابق بدون زيادة · الحكم «زيادة مورد» بقرار أحمد 18/12',None,
 [('1','B14-C-1 (400)','صنفه بنموذج الراك DARI وحُسب DOUX – يُؤكد','400',''),('2','B14-E-4 (750)','بالت الكسر – بالمانيفست 500','750','')]),
'TE':(ns['TE'],'DOUX CHICKEN TENDERS 1 KG (BREADED)',
 [d('DN 206204',FU,'12/11/2026','4×1000 + 822',5,4822,'بالسند: DOUX 1 KG BREDED CHICKEN')],'Future: أمر الشراء 8,000 · 🟡 متبقي 3,178',None,[]),
'BS':(ns['BS'],'DARI BREADED SHRIMP REGULAR 12 X 750 G',
 [d('Invoice CRL22616047',EP,'15/11/2026','2×1000 + 1,150',3,3150,'Manifest 577134')],'Easternpak: أمر الشراء 3,000 · 🔵 بزيادة +150',None,[]),
'BG':(ns['BG'],'DOUX CHICKEN BURGERS 12 X 660 G',
 [d('Invoice CRL22616936',EP,'03/12/2026','4×600 + 670',5,3070,'LM 578152')],'Easternpak: ⚪ خارج أمر الشراء',None,[]),
}
ORDER=['T','D1','D2','CZ','SP','ST','XS','NP','NG','DN','MP','MT','MW','JP','JT','JW','LP','RS','CD','CX','S1','TE','BS','BG']
VERD={'T':'short'}  # others from diff; CX overridden to supplier
CAPC={'A':5,'B':4,'C':4,'D':4}; CAPB={'A':6,'B':6,'C':6,'D':6,'E':6}
byrack=collections.defaultdict(list)
for r in ROWS: byrack[r[0]].append(r)
def tag_for(item,r,flag):
    return 1 if flag else 3
def rack_page(rk,item,disp,strip):
    zb=rk.startswith('B'); levels='EDCBA' if zb else 'DCBA'
    rs=[r for r in byrack[rk] if r[1] in levels and isinstance(r[2],int)]
    cap={l:max((CAPB if zb else CAPC)[l],max([r[2] for r in rs if r[1]==l],default=0)) for l in levels}
    rows=''
    for l in levels:
        n=cap[l]; cell={r[2]:r for r in rs if r[1]==l}; cnt=len(cell); boxes=''
        for i in range(1,n+1):
            r=cell.get(i)
            if r is None:
                boxes+=f'''<div class="bsl big empty"><div class="hd"><span class="no">{rk}-{l}-{i}</span><span class="tk2"></span></div><span class="ln it" dir="ltr"><b>Item</b><i class="v it"></i></span><span class="ln q" dir="ltr"><b>{'Qty' if zb else 'Cartons'}</b><i class="v"></i><b class="rc">Recount</b><i></i></span></div>'''; continue
            mine=r[3]==item; flag=False
            cls='bsl big'+((' p1' if flag else ' p2') if mine else ' oth')
            tg=('<span class="pr pr1">① يُراجع</span>' if flag else '<span class="pr pr3">✔ الصنف</span>') if mine else '<span class="pr pr0">≠ صنف آخر</span>'
            nt=r[5] if mine else ('صنف آخر · '+E(r[5]) if r[5] else 'صنف آخر')
            boxes+=f'''<div class="{cls}"><div class="hd"><span class="no">{rk}-{l}-{i}</span>{tg}<span class="tk2 on">✔</span></div>
<span class="ln it" dir="ltr"><b>Item</b><i class="v it">{E(r[3])}</i></span>
<span class="ln q" dir="ltr"><b>{'Qty' if zb else 'Cartons'}</b><i class="v">{r[4]:,}</i><b class="rc">Recount</b><i></i></span>
</div>'''
        rows+=f'''<div class="blvl{' ground' if l=='A' else ''}" style="flex:{1 if l=='A' else 1.22}"><div class="lt"><b>{rk}-{l}</b><small>{'أرضي · Floor' if l=='A' else 'مستوى · Level'}<br>{n} أماكن · {n} places</small><span class="cnt">عدد الطبالي · Pallets <u>{cnt}</u></span></div><div class="bslots" style="grid-template-columns:repeat({n},minmax(0,1fr))">{boxes}</div></div>'''
    mine=[r for r in rs if r[3]==item]; tot=sum(r[4] for r in mine)
    mat=('كرتون وبلاستيك','Cartons &amp; plastic') if zb else ('كرتون','Cartons')
    return f'''<section class="bpage"><div class="bph"><div class="code"><b>{rk}</b><span>الراك · Rack</span></div>
<div class="ttl"><div class="t1">نموذج تسجيل الراك – يدوي · {mat[0]}</div><div class="t2">Rack recording form — manual · {mat[1]} · Dry store · Al-Munajem Foods</div></div>
<div class="flds"><span>التاريخ · Date<i class="v">18/12/2026</i></span><span>المسجّل · By<i class="v">Ahmed Sadat</i></span><span>Main item (EN)<i class="v sm">{disp}</i></span><span>إجمالي الطبالي · Total pallets<i class="v" style="font-size:8pt;min-width:16mm">{len(mine)} / {tot:,}</i></span></div></div>
{strip}
<div class="bframe">{rows}</div>
<div class="floor" style="display:flex;justify-content:space-between;font-size:7pt;color:var(--mut)"><span>◀ الواجهة · Front (P1)</span><span>الأرض · Floor</span><span>الخلف · Back ▶</span></div>
<div class="bfoot"><span>ملاحظات · Notes<i></i></span><span>الرافعة · Forklift: ARMAN<i></i></span><span>التوقيع · Signature<i></i></span></div></section>'''
def build(key):
    item,disp,docs,po,note,prob=IT[key]
    rec=REC[item]; recv=rec[1]+rec[2]; assert recv==sum(x[5] for x in docs),(key,recv,sum(x[5] for x in docs))
    rp=rec[3]; assert rp==sum(x[4] for x in docs) or key in('T',),(key,rp,sum(x[4] for x in docs))
    mine=[r for r in ROWS if r[3]==item]; cnt=sum(r[4] for r in mine); diff=cnt-recv
    v='short' if diff<0 else 'ok' if diff==0 else 'sup'
    vt={'short':('نقص جرد ✖','dn'),'ok':('مطابق تماماً ✔','ok'),'sup':('زيادة مورد ✔','ok')}[v]
    racks=list(dict.fromkeys(r[0] for r in mine))
    code=' · '.join(racks) if len(' · '.join(racks))<=12 else racks[0]+'–'+racks[-1]
    strip=f'''<div class="strip"><span>استلام المورد للصنف · Supplier receipts <b>{recv:,}</b></span><span>الموجود · Count <b>{cnt:,}</b></span><span>الفرق · Diff <b class="{'dn' if diff<0 else 'up'}" dir="ltr">{diff:+,}</b> <b class="{'dn' if diff<0 else 'up'}">{vt[0]}</b></span><span class="lg"><span class="pr pr3">✔ الصنف</span> <span class="pr pr0">≠ صنف آخر</span></span></div>'''
    drows=''.join(f'<tr><td dir="ltr">{x[0]}{f"<br><small>{x[6]}</small>" if x[6] else ""}</td><td>{x[1]}</td><td>{x[2]}</td><td dir="ltr">{x[3]}</td><td>{x[4]}</td><td><b>{x[5]:,}</b></td></tr>' for x in docs)
    lv=collections.OrderedDict()
    for r in mine:
        k=r[0] if r[0]=='بدون موقع' else (f'{r[0]}-{r[1]}' if isinstance(r[2],int) else f'{r[0]} · {r[1]}')
        lv.setdefault(k,[]).append(r[4])
    def det(q):
        c=collections.Counter(q); return ' + '.join((f'{n}×{v:,}' if n>1 else f'{v:,}') for v,n in sorted(c.items(),key=lambda t:-t[0]))
    lrows=''.join(f'<tr><td dir="ltr"><b>{k}</b></td><td dir="ltr">{det(q)}</td><td>{len(q)}</td><td>{sum(q):,}</td></tr>' for k,q in lv.items())
    if len(lv)>9:
        pr_=collections.OrderedDict()
        for k,q in lv.items():
            rk_,_,l_=k.rpartition('-') if '-' in k else (k,'','')
            pr_.setdefault(rk_,[]).append((l_,q))
        lrows=''.join(f'<tr><td dir="ltr"><b>{rk_}</b></td><td dir="ltr" style="font-size:7.4pt">{" · ".join(f"<b>{l_}</b> {det(q)}" for l_,q in parts)}</td><td>{sum(len(q) for _,q in parts)}</td><td>{sum(sum(q) for _,q in parts):,}</td></tr>' for rk_,parts in pr_.items())
    notes=[f'<bdi>{r[0]}-{r[1]}-{r[2]}</bdi>: {E(r[5])}' for r in mine if r[5]]
    if prob:
        pr=''.join(f'<tr><td><span class="pr {"pr1" if p[0]=="1" else "pr2"}">{"①" if p[0]=="1" else "②"}</span></td><td dir="ltr"><b>{p[1]}</b></td><td>{p[2]}{f"<br><small>{p[4]}</small>" if p[4] else ""}</td><td><b>{p[3]}</b></td><td class="w"></td></tr>' for p in prob)
        box4=f'<div class="box"><h3>4 · احتمالية مكان الفرق · Where is the difference?</h3><table class="pt"><thead><tr><th>#</th><th>الموقع · Location</th><th>السبب · Why</th><th>المتوقع</th><th>إعادة العد · Recount</th></tr></thead><tbody>{pr}</tbody></table></div>'
    else:
        box4=f'<div class="box"><h3>4 · احتمالية مكان الفرق · Where is the difference?</h3><p style="font-size:10pt;margin:2mm 0"><b class="ok">{"الصنف مطابق تماماً – لا يوجد فرق يُبحث عنه." if diff==0 else "زيادة مورد مثبتة بأمر الشراء."}</b></p></div>'
    rate=abs(diff)/recv*100
    summ=f'''<section class="bpage sum"><div class="bph"><div class="code"><b style="font-size:{18 if len(code)<6 else 12}pt">{code}</b><span>الصنف · Item</span></div>
<div class="ttl"><div class="t1">نموذج تسجيل الراك – ملخص الصنف والمطابقة</div><div class="t2">Item summary &amp; receiving match · {disp}</div></div>
<div class="flds"><span>التاريخ · Date<i class="v">18/12/2026</i></span><span>المسجّل · By<i class="v">Ahmed Sadat</i></span><span>المورد · Suppliers<i class="v sm">{' · '.join(dict.fromkeys(x[1] for x in docs))}</i></span><span>الحالة · Status<i class="v {vt[1]}">{vt[0]}</i></span></div></div>
<div class="grid">
<div class="box"><h3>1 · استلام المورد حسب المستندات · Supplier receipts (documents)</h3>
<table><thead><tr><th>المستند · Document</th><th>المورد · Supplier</th><th>التاريخ · Date</th><th>تفصيل البالتات · Pallets</th><th>بالت</th><th>كرتون · Ctn</th></tr></thead><tbody>{drows}</tbody>
<tfoot><tr><td colspan="4">الإجمالي · Total</td><td>{sum(x[4] for x in docs)}</td><td>{recv:,}</td></tr></tfoot></table>
<p class="hint">أمر الشراء: {po}</p></div>
<div class="box"><h3>2 · الموجود على الراك · Rack count</h3>
<table><thead><tr><th>الموقع · Location</th><th>تفصيل · Detail</th><th>بالت</th><th>كرتون · Ctn</th></tr></thead><tbody>{lrows}</tbody>
<tfoot><tr><td colspan="2">الإجمالي · Total</td><td>{len(mine)}</td><td>{cnt:,}</td></tr></tfoot></table>
<p class="hint">{note or 'المصدر: نماذج الراك 14/12 وتعديلات 15/12 وجرد 16/12 · بالتات القص تزيد عدد البالتات ولا تُعتبر فرقاً.'}</p></div>
<div class="box res"><h3>3 · النتيجة · Result</h3>
<div class="kp"><div><small>المستلم · Received</small><b>{recv:,}</b></div><div><small>المعدود · Counted</small><b>{cnt:,}</b></div><div class="{'' if diff<=0 else 'up'}"><small>الفرق · Diff</small><b dir="ltr" class="{'dn' if diff<0 else ''}">{diff:+,}</b></div><div><small>النسبة · Rate</small><b>{rate:.2f}%</b></div></div>
<p>الحكم: <b class="{vt[1]}">{vt[0]}</b>{' · الزيادة مثبتة بأمر الشراء (مطابق بزيادة).' if v=='sup' and key!='CX' else ' · بقرار أحمد 18/12.' if key=='CX' else ''}</p></div>
{box4}
</div>
<div class="bfoot"><span>ملاحظات · Notes<i></i></span><span>الرافعة · Forklift: ARMAN<i></i></span><span>التوقيع · Signature<i></i></span></div></section>'''
    pages=[summ]+[rack_page(rk,item,disp,strip) for rk in racks if rk!='بدون موقع']
    return pages,(key,disp,recv,cnt,diff,v,racks)
X='''.pr0{background:#6d28d9!important;color:#fff!important}.bsl.oth{border:0.7mm dashed #6d28d9!important;background:repeating-linear-gradient(45deg,#fff,#fff 2mm,#ede9fe 2mm,#ede9fe 4mm)!important}.bw .pr0{background:#000!important}.bw .bsl.oth{border-color:#000!important;background:repeating-linear-gradient(45deg,#fff,#fff 2mm,#ddd 2mm,#ddd 4mm)!important}.pr3{background:#1b7f3b;color:#fff}.bw .pr3{background:#000;color:#fff!important}.dn{color:#b42318}.ok{color:#1b7f3b}.bw .dn,.bw .ok{color:#000!important}
.nl{margin:0;padding-inline-start:5mm;font-size:8pt;line-height:1.5}.bph .flds i.v.sm{font-size:7pt;white-space:normal;line-height:1.15;min-width:0}.bph .flds span{min-width:0}'''
import sys
out=[]
for key in ORDER:
    pages,info=build(key); out.append(info)
    for mode in ('Color','BW'):
        h=f'''<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><!-- VERSION: {V} | {D} --><title>Rack Form · {info[1]}</title>
<style>:root{{--ink:#14213d;--mut:#5b6475;--line:#c9d1de;--bg:#eef2f7;--acc:#0f4c81}}*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink)}}{g['FONTS']}{g['BASE']}{EXTRA}{X}</style></head>
<body class="{'bw' if mode=='BW' else ''}"><div class="pages">{''.join(pages)}</div></body></html>'''
        f=f'forms/{key}_{mode}'; open(f+'.html','w').write(h)
for o in out: print(o)
# Tender 10x1: received, not counted yet – summary only
t10=f'''<section class="bpage sum"><div class="bph"><div class="code"><b style="font-size:12pt">بدون موقع</b><span>الصنف · Item</span></div>
<div class="ttl"><div class="t1">نموذج تسجيل الراك – ملخص الصنف والمطابقة</div><div class="t2">Item summary &amp; receiving match · DARI TENDER CHICKEN BREAST 10 X 1 KG</div></div>
<div class="flds"><span>التاريخ · Date<i class="v">18/12/2026</i></span><span>المسجّل · By<i class="v">Ahmed Sadat</i></span><span>المورد · Supplier<i class="v sm">Easternpak</i></span><span>الحالة · Status<i class="v dn">لم يُعدّ بعد</i></span></div></div>
<div class="grid">
<div class="box"><h3>1 · استلام المورد حسب المستندات · Supplier receipts (documents)</h3>
<table><thead><tr><th>المستند · Document</th><th>المورد · Supplier</th><th>التاريخ · Date</th><th>تفصيل البالتات · Pallets</th><th>بالت</th><th>كرتون · Ctn</th></tr></thead><tbody>
<tr><td dir="ltr">LM 577476</td><td>Easternpak</td><td>22/11/2026</td><td dir="ltr">8×1000 + 550</td><td>9</td><td><b>8,550</b></td></tr></tbody>
<tfoot><tr><td colspan="4">الإجمالي · Total</td><td>9</td><td>8,550</td></tr></tfoot></table>
<p class="hint">أمر الشراء: Easternpak 8,000 · 🔵 بزيادة +550.</p></div>
<div class="box"><h3>2 · الموجود على الراك · Rack count</h3>
<table><thead><tr><th>الموقع · Location</th><th>تفصيل · Detail</th><th>بالت</th><th>كرتون · Ctn</th></tr></thead><tbody>
{''.join(f'<tr><td style="height:9mm"></td><td></td><td></td><td></td></tr>' for _ in range(6))}</tbody>
<tfoot><tr><td colspan="2">الإجمالي · Total</td><td></td><td></td></tr></tfoot></table>
<p class="hint">لم يُعدّ بعد · يُكتب الموقع والعدد هنا عند الجرد.</p></div>
<div class="box res"><h3>3 · النتيجة · Result</h3>
<div class="kp"><div><small>المستلم · Received</small><b>8,550</b></div><div><small>المعدود · Counted</small><b>—</b></div><div><small>الفرق · Diff</small><b>—</b></div><div><small>النسبة · Rate</small><b>—</b></div></div>
<p>الحكم: <b class="dn">لم يُعدّ بعد</b> · خارج إجمالي المطابقة حتى يُعدّ.</p></div>
<div class="box"><h3>4 · المطلوب · To do</h3><ul class="nl"><li>عدّ البالتات التسعة وتحديد موقع كل بالت.</li><li>بالت الكسر بالمستند <b>550</b>.</li></ul></div>
</div>
<div class="bfoot"><span>ملاحظات · Notes<i></i></span><span>الرافعة · Forklift: ARMAN<i></i></span><span>التوقيع · Signature<i></i></span></div></section>'''
for mode in ('Color','BW'):
    h=f'''<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><!-- VERSION: {V} | {D} --><title>Rack Form · Tender 10x1</title>
<style>:root{{--ink:#14213d;--mut:#5b6475;--line:#c9d1de;--bg:#eef2f7;--acc:#0f4c81}}*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink)}}{g['FONTS']}{g['BASE']}{EXTRA}{X}</style></head>
<body class="{'bw' if mode=='BW' else ''}"><div class="pages">{t10}</div></body></html>'''
    open(f'forms/T10_{mode}.html','w').write(h)
