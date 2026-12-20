import base64,html,collections
from playwright.sync_api import sync_playwright
E=html.escape
F=lambda n:base64.b64encode(open('/home/claude/b/cairo/package/files/'+n,'rb').read()).decode()
# meat pallets: (expiry, kg/ctn, cartons)
S1=[('30-08-28',21,45),('18-05-28',27,47),('26-08-28',21,45),('24-08-28',21,45),('18-05-28',27,45),('26-08-28',21,45),('24-05-28',27,45),('02-09-28',21,45),('16-08-28',25,45),('31-05-28',27,45),('30-09-28',21,45),('16-08-28',21,45),('16-08-28',21,45),('31-08-28',21,45),('30-08-28',21,45),('20-08-28',21,45),('26-08-28',21,45),('24-08-28',21,45),('13-08-28',21,45),('27-08-28',21,45),('26-08-28',21,45),('30-08-28',21,45),('30-08-28',21,45),('30-08-28',21,45),('24-08-28',21,9),('26-08-28',21,45)]
S3=[('27-08-28',21,45),('24-08-28',21,45),('24-08-28',21,45),('26-08-28',21,45),('20-08-28',21,45),('24-08-28',21,45),('30-08-28',21,45),('17-08-28',25,17),('20-08-28',21,45),('24-08-28',21,45),('24-08-28',21,45),('30-08-28',21,45)]
MP=S1+S3
mc=sum(c for _,_,c in MP); mk=sum(w*c for _,w,c in MP)
assert (mc,mk,len(S1),len(S3))==(1648,35948,26,12),(mc,mk)
def k(s):d,m,y=s.split('-');return (y,m,d)
G=collections.OrderedDict()
for e,w,c in sorted(MP,key=lambda x:(x[1],k(x[0]))):
    g=G.setdefault((w,e),[0,0]);g[0]+=1;g[1]+=c
# mozz
ZO=[('J4','05-11-27',667,6215.871,'05-11-27',8,135),('J8','26-10-27',2627,19130.1+5439.31,'01-11-27',18,119)]
zc=sum(p*q for *_,p,q in ZO); zk=29269.2
assert zc==3222
OM=(1638,35658.0); OZ=(3294,30785.281)
def dd(x,f='{:+,}'):return '0' if round(x,2)==0 else f.format(x)
def st(d):return ('ok','✔ مطابق') if d==0 else ('short','✖ عجز') if d<0 else ('over','▲ زيادة')
sm=[('MUTTON TRIMMINGS 50CL FLETCHER','MTPTFLAU001','JCS28088 · JCS28089',OM[0],OM[1],mc,mk,'+10 كرتون أقل من بالت (45) ← راجع البالتات غير الكاملة 47 و 9 و 17<br>+290 كجم = الكراتين × وزن الكرتون (21 / 25 / 27)',f'{mc:,} كرتون · {mk:,.0f} كجم<br>حسب وزن الكرتون (الجدول 3)'),
    ('MOZZARELLA CHEESE BLOCK (MANUFACTURING)','CSMBXXPL003','JCS28087 · JCS28089',OZ[0],OZ[1],zc,zk,'−72 كرتون لا يساوي بالت (119 أو 135) ← خطأ عدّ في بالت أو أكثر<br>−1,516 كجم ≈ 162 كرتون بمتوسط أوراكل 9.35 كجم ← الوزن مشطوب بالورقة · يُعاد الوزن',f'{zc:,} كرتون · {zk:,.1f} كجم<br>حسب حجم البالت (الجدول 2)')]
r1=''
for i,(n,c,sh,oc,ok,rc,rk,kn,cor) in enumerate(sm,1):
    d=rc-oc;cl,lab=st(d)
    r1+=f'<tr class="{cl}"><td>{i}</td><td class="n">{E(n)}</td><td class="c">{c}</td><td class="sm c">{sh}</td><td class="q">{oc:,}</td><td class="q">{ok:,.2f}</td><td class="q">{rc:,}</td><td class="q">{rk:,.2f}</td><td class="q d">{dd(d)}</td><td class="q d">{dd(rk-ok,"{:+,.2f}")}</td><td class="s">{lab}</td><td class="cor">{cor}</td><td class="pe">{kn}</td></tr>'
toc=OM[0]+OZ[0];trc=mc+zc;tok=OM[1]+OZ[1];trk=mk+zk
r1+=f'<tr class="tt"><td colspan="4">الإجمالي · Total</td><td class="q">{toc:,}</td><td class="q">{tok:,.2f}</td><td class="q">{trc:,}</td><td class="q">{trk:,.2f}</td><td class="q d">{dd(trc-toc)}</td><td class="q d">{dd(trk-tok,"{:+,.2f}")}</td><td colspan="3"></td></tr>'
r2=''
for pal,per in ((8,135),(18,119)):
    r2+=f'<tr><td class="q">{per} كرتون</td><td>{pal}</td><td class="q">{pal*per:,}</td></tr>'
r2+=f'<tr class="tt"><td>الإجمالي</td><td>26</td><td class="q">{zc:,}</td></tr>'
r2o=''.join(f'<tr><td class="c">L-CSMBXXPL003-{lot}</td><td class="q">{oc:,}</td><td class="q">{okg:,.2f}</td></tr>' for lot,oe,oc,okg,*_ in ZO)
r2o+=f'<tr class="tt"><td>الإجمالي</td><td class="q">{OZ[0]:,}</td><td class="q">{OZ[1]:,.2f}</td></tr>'
r3='';last=None
for (w,e),(p,c) in G.items():
    r3+=f'<tr><td class="q">{w} كجم</td><td class="q">{e}</td><td>{p}</td><td class="q">{c:,}</td><td class="q">{c*w:,}</td></tr>'
r3+=f'<tr class="tt"><td colspan="2">الإجمالي</td><td>{len(MP)}</td><td class="q">{mc:,}</td><td class="q">{mk:,}</td></tr>'
W=collections.OrderedDict()
for (w,e),(p,c) in G.items():
    x=W.setdefault(w,[0,0]);x[0]+=p;x[1]+=c
r3w=''.join(f'<tr><td class="q">{w} كجم</td><td>{p}</td><td class="q">{c:,}</td><td class="q">{c*w:,}</td></tr>' for w,(p,c) in W.items())
r3w+=f'<tr class="tt"><td>الإجمالي</td><td>{len(MP)}</td><td class="q">{mc:,}</td><td class="q">{mk:,}</td></tr>'
OL=[('L-MTPTFLAU001-J131','16-06-28',520+274,10920+5814),('L-MTPTFLAU001-J132','16-06-28',479+365,10059+8865)]
r3o=''.join(f'<tr><td class="c">{l}</td><td class="q">{c:,}</td><td class="q">{kg:,}</td><td class="q">{kg/c:.2f}</td></tr>' for l,e,c,kg in OL)
r3o+=f'<tr class="tt"><td>الإجمالي</td><td class="q">{OM[0]:,}</td><td class="q">{OM[1]:,.0f}</td><td></td></tr>'
ff=''.join("@font-face{font-family:Cairo;font-weight:%d;src:url(data:font/woff2;base64,%s)%s}"%(w,F(f'cairo-{s}-{w}-normal.woff2'),';unicode-range:U+0600-06FF,U+FB50-FDFF,U+FE70-FEFF' if s=='arabic' else '') for s in('latin','arabic') for w in(400,700))
CSS=ff+'''
@page{size:A4 landscape;margin:6mm} html{zoom:1} *{margin:0;padding:0;box-sizing:border-box}
body{font-family:Cairo,Arial;font-size:8.5pt;color:#111;padding:0 .4mm;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.hd{display:flex;align-items:center;gap:5mm;border-bottom:1mm solid #222;padding-bottom:1.5mm;margin-bottom:1.5mm}
.bd{background:#222;color:#fff;border-radius:2mm;padding:1mm 4mm;font-size:16pt;font-weight:700;white-space:nowrap;direction:ltr}
h1{font-size:14pt} h2{font-size:8.5pt;font-weight:400;color:#444}
.kp{display:flex;gap:3mm;margin-bottom:1.5mm} .kp div{flex:1;border:.4mm solid #222;border-radius:1.5mm;padding:1mm 3mm}
.kp b{font-size:11pt;display:block;direction:ltr;text-align:right} .kp span{font-size:7pt;color:#444;white-space:nowrap}
.kp div.y b{color:#7a5a00} .kp div.r b{color:#9c0006}
table{width:100%;border-collapse:collapse} tr{break-inside:avoid} th,td{border:.3mm solid #777;padding:.25mm 1mm;line-height:1.15;text-align:center;vertical-align:middle}
th{background:#1f3864;color:#fff;font-size:7.5pt;line-height:1.2} td.n{text-align:left;direction:ltr;font-weight:700;font-size:7.4pt} td.c{direction:ltr;font-size:7.4pt}
td.q{font-weight:700;font-size:8.4pt;white-space:nowrap} td.d{font-size:9pt;direction:ltr} td.sm{font-size:6.8pt}
td.s{white-space:nowrap;font-weight:700} tr.ok td.s{background:#c6efce;color:#006100} tr.short td.s{background:#ffc7ce;color:#9c0006} tr.over td.s{background:#ffeb9c;color:#7a5a00}
tr.short td.d{color:#9c0006} tr.over td.d{color:#7a5a00} td.bad{background:#ffc7ce;color:#9c0006}
td.cor{background:#e2efda;font-size:7.6pt;font-weight:400} td.cor b{font-size:9pt} td.pe{background:#fff2cc;font-size:7.2pt;text-align:right} td.pe b{font-size:8.4pt}
tr.tt td{background:#d9e1f2;font-weight:700}
h3{font-size:9pt;margin:1.6mm 0 .8mm;color:#1f3864}
.pbox{border:.4mm solid #bf8f00;background:#fff2cc;border-radius:1.5mm;padding:1mm 2.5mm;margin-top:1.2mm;font-size:7.6pt;line-height:1.45} body.bw .pbox{background:#f2f2f2!important} .g2{display:flex;gap:3mm;align-items:flex-start} .g2>div{flex:1}
.nt{font-size:7.2pt;margin-top:2mm;line-height:1.5} .sig{display:flex;justify-content:space-between;margin-top:2.5mm;font-size:8pt} .sig i{display:inline-block;width:45mm;border-bottom:.3mm solid #555}
body.bw *{color:#000!important;background:transparent!important;border-color:#000!important} body.bw th,body.bw .bd{background:#000!important;color:#fff!important} body.bw tr.tt td{background:#e6e6e6!important} body.bw td.cor,body.bw td.pe,body.bw td.s{background:#f2f2f2!important}
'''
def doc(bw):
    return '<!DOCTYPE html><!-- VERSION: v03 | 2026-12-20 --><html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>Frozen Gaps 20-12</title><style>'+CSS+f'''</style></head><body class="{'bw' if bw else ''}">
<div class="hd"><div class="bd">FR · Frozen</div><div><h1>ورقة الناقص والأخطاء – المجمد · مطابقة سندات التحويل (أوراكل) مع الاستلام الفعلي</h1>
<h2>Shortages &amp; discrepancies – Frozen · Oracle transfer documents vs. actual receipt · شحنات 20/12/2026: JCS28087 · JCS28088 · JCS28089 · من: CS Inventory Jeddah ← إلى: New Meat Factory Site 2 · المصدر: ورق التسجيل اليدوي (3 ورقات) · المقارنة لكل صنف إجمالي</h2></div></div>
<div class="kp"><div><span>أوراكل كرتون · Oracle</span><b>{toc:,}</b></div><div><span>المستلم كرتون · Received</span><b>{trc:,}</b></div><div class="r"><span>الفرق الصافي · Net diff</span><b>{trc-toc:+,}</b></div><div class="y"><span>اللحم · Mutton</span><b>{mc-OM[0]:+,}</b></div><div class="r"><span>الموزريلا · Mozzarella</span><b>{zc-OZ[0]:+,}</b></div><div><span>أوراكل كجم · Oracle kg</span><b>{tok:,.0f}</b></div><div><span>المستلم كجم · Received kg</span><b>{trk:,.0f}</b></div></div>
<h3>1 · الملخص لكل صنف · Summary per item</h3>
<table><thead><tr><th>#</th><th>الصنف · Item</th><th>الكود</th><th>الشحنات</th><th>أوراكل<br>كرتون</th><th>أوراكل<br>كجم</th><th>المستلم<br>كرتون</th><th>المستلم<br>كجم</th><th>الفرق<br>كرتون</th><th>الفرق<br>كجم</th><th>الحالة</th><th>المستلم للتصحيح · Correct to</th><th>توقع الخطأ · Probable error</th></tr></thead><tbody>{r1}</tbody></table>
<div class="g2"><div><h3>2 · الموزريلا · Mozzarella – كرتون ووزن</h3>
<div class="g2"><div><table><thead><tr><th colspan="3">أوراكل · Oracle</th></tr><tr><th>اللوت</th><th>كرتون</th><th>كجم</th></tr></thead><tbody>{r2o}</tbody></table></div>
<div><table><thead><tr><th colspan="3">المستلم حسب حجم البالت · Received</th></tr><tr><th>كرتون/بالت</th><th>بالت</th><th>كرتون</th></tr></thead><tbody>{r2}</tbody></table></div></div>
<div class="pbox"><b>الوزن المستلم:</b> {zk:,.1f} كجم كما هو بورقة الاستلام · الفرق {zk-OZ[1]:+,.2f} كجم</div></div>
<div><h3>3 · لحم الضأن · Mutton – كرتون ووزن</h3>
<div class="g2"><div><table><thead><tr><th colspan="4">أوراكل · Oracle</th></tr><tr><th>اللوت</th><th>كرتون</th><th>كجم</th><th>كجم/كرتون</th></tr></thead><tbody>{r3o}</tbody></table></div>
<div><table><thead><tr><th colspan="4">المستلم حسب وزن الكرتون · Received by carton weight</th></tr><tr><th>وزن الكرتون</th><th>بالت</th><th>كرتون</th><th>كجم</th></tr></thead><tbody>{r3w}</tbody></table></div></div></div></div>
<div class="nt">• <b>قاعدة الحكم:</b> المقارنة بعدد الكراتين والوزن فقط · المستلم = أوراكل ← مطابق · أقل ← <b>عجز</b> · أكثر ← <b>زيادة</b>.<br>
• كراتين البالت من مربعات «عدّ البالتات» بورقة التسجيل اليدوي · وزن اللحم المستلم = الكراتين × وزن الكرتون المكتوب · الشاحنات مجمّعة في الورق لذلك المقارنة لكل صنف إجمالي.</div>
<div class="sig"><span>أعدها · Prepared: أحمد سادات</span><span>المراجع · Reviewer: <i></i></span><span>التوقيع · Signature: <i></i></span><span>التاريخ · Date: <i></i></span></div></body></html>'''
O='/home/claude/fz/out/'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for bw,suf in((0,'Color'),(1,'BW')):
        d=doc(bw);fn=f'Frozen_Shortages_Discrepancies_v03_2026-12-20_{suf}'
        open(O+fn+'.html','w').write(d)
        g=b.new_page();g.set_content(d);g.evaluate('document.fonts.ready');g.wait_for_timeout(400);g.pdf(path=O+fn+'.pdf',prefer_css_page_size=True,print_background=True)
    b.close()
