# View-mode test (sh32): CRM-style View dropdown (Table / Compact / Stacked), default by width, hash-remembered,
# one integrated table with sticky Attribute column, device dropdowns inside column headers (no selector grid above the table),
# Expand all / Collapse all, Family button only where the dataset has family members, floating model bar in Compact, no sideways page scroll.
import sys,json;U=sys.argv[1]
from playwright.sync_api import sync_playwright
bad=[];errs=[]
def chk(c,*m):
  if not c: bad.append(m)
with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
  for n,vp in [('desk',{'width':1440,'height':900}),('mob',{'width':390,'height':844})]:
    ctx=b.new_context(viewport=vp,service_workers='block');pg=ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U);pg.wait_for_timeout(2200)
    D=pg.evaluate("fetch('data/core.json').then(r=>r.json())")
    o=pg.eval_on_selector_all('#view option','e=>e.map(x=>[x.value,x.textContent])')
    chk(o==[['table','Table view'],['compact','Compact view'],['stacked','Stacked view']],n,'view options',o)
    chk(pg.get_attribute('#view','aria-label')=='View',n,'view label')
    chk(pg.locator('#vw').count()==0 and pg.locator('#pk').count()==0 and pg.locator('.pk').count()==0,n,'old selector grid / #vw still present')
    d0='compact' if vp['width']<600 else 'table'
    chk(pg.input_value('#view')==d0 and pg.evaluate('document.body.classList.contains("v'+d0+'")'),n,'default view',pg.input_value('#view'))
    chk('v=' not in pg.evaluate('location.hash'),n,'default view must not be in hash',pg.evaluate('location.hash'))
    # specs start right under the toolbar: first table cell top is within 260px of toolbar bottom (no 2-column selector grid between)
    gap=pg.evaluate("document.querySelector('.wrap').getBoundingClientRect().top-document.querySelector('header.gh').getBoundingClientRect().bottom")
    chk(gap<40,n,'gap between toolbar and table',gap)
    for c in pg.eval_on_selector_all('#cat option','e=>e.map(x=>x.value)'):
      pg.select_option('#cat',c);pg.wait_for_timeout(250)
      sup=pg.eval_on_selector_all('#hd th.dh','e=>e.map(x=>x.dataset.v)')
      chk(len(sup)==pg.locator('#hd .dsel').count()>=1,n,c,'every device column has its dropdown',sup)
      # one integrated table
      chk(pg.locator('table').count()==1,n,c,'tables',pg.locator('table').count())
      # family button only where dataset has family members
      for i in range(len(sup)):
        v=pg.input_value(f'#hd .dsel[data-i="{i}"]')
        r=next((x for x in D['rows'] if x['model']==v and x['category']==c),None)
        want=bool(r and r.get('family') and sum(1 for x in D['rows'] if x['category']==c and x['supplier']==r['supplier'] and x.get('family')==r['family'])>1)
        chk(pg.locator(f'#hd .fam[data-i="{i}"]').count()==int(want),n,c,v,'family button',want)
        chk(pg.locator(f'#hd th.dh[data-i="{i}"] .strip').count()==int(bool(r)),n,c,v,'quick info card')
        chk(pg.locator(f'#hd .clr[data-i="{i}"]').count()==int(bool(r)),n,c,v,'clear button')
    pg.select_option('#cat','TAVI valve');pg.wait_for_timeout(300)
    for v in ['table','compact','stacked']:
      pg.select_option('#view',v);pg.wait_for_timeout(300)
      chk(pg.evaluate('document.body.classList.contains("v'+v+'")')and pg.evaluate('location.hash').endswith('&v='+v[0]),n,v,'class/hash',pg.evaluate('location.hash'))
      ov=pg.evaluate('document.documentElement.scrollWidth-document.documentElement.clientWidth');chk(ov<=1,n,v,'page sideways scroll',ov)
      # header not pinned
      pos=pg.evaluate("getComputedStyle(document.querySelector('#hd th.dh')).position");chk(pos!='sticky' and pos!='fixed',n,v,'header pinned',pos)
      if v!='stacked':
        aw=pg.evaluate("document.querySelector('#hd th.a').getBoundingClientRect().width");chk((110<=aw<=130) if vp['width']<=700 else 150<=aw<=200,n,v,'attribute width',aw)
        w=pg.evaluate("[...document.querySelectorAll('#hd th.dh')].map(e=>Math.round(e.getBoundingClientRect().width))");chk(all(x>=160 for x in w),n,v,'device column width',w)
        # Attribute column sticky: x unchanged after scrolling the wrap sideways, opaque
        r=pg.evaluate("""()=>{const w=document.querySelector('.wrap'),L=[...document.querySelectorAll('tbody th.a, #hd th.a')],x0=L.map(e=>e.getBoundingClientRect().left);w.scrollLeft=w.scrollWidth;return new Promise(R=>requestAnimationFrame(()=>R({mx:w.scrollWidth-w.clientWidth,bad:L.filter((e,i)=>Math.abs(e.getBoundingClientRect().left-x0[i])>1||getComputedStyle(e).backgroundColor==='rgba(0, 0, 0, 0)').length,n:L.length})))}""")
        if v=='table' and vp['width']<=700: chk(r['mx']>0,n,v,'mobile table must scroll inside .wrap',r)
        chk(r['bad']==0,n,v,'sticky attribute column',r)
        pg.evaluate("document.querySelector('.wrap').scrollLeft=0")
      # floating model bar: only in compact, after the header has scrolled away
      pg.evaluate('window.scrollTo(0,0)');pg.wait_for_timeout(150)
      chk(not pg.evaluate("document.querySelector('#mini').classList.contains('on')"),n,v,'mini bar visible at top')
      pg.evaluate("window.scrollTo(0,document.querySelector('#hd').getBoundingClientRect().bottom+scrollY+400)");pg.wait_for_timeout(200)
      on=pg.evaluate("document.querySelector('#mini').classList.contains('on')");chk(on==(v=='compact'),n,v,'mini bar',on)
      if on: chk(pg.locator('#mini .mc').count()==pg.locator('#hd th.dh').count(),n,v,'mini bar columns')
      pg.evaluate('window.scrollTo(0,0)')
      # Expand all / Collapse all
      pg.click('#call');pg.wait_for_timeout(150);nc=pg.evaluate("document.querySelectorAll('tbody.sec:not(.col)').length");chk(nc==0,n,v,'collapse all',nc)
      pg.click('#xall');pg.wait_for_timeout(150);ne=pg.evaluate("document.querySelectorAll('tbody.sec.col').length");chk(ne==0,n,v,'expand all',ne)
    # hash round-trip: explicit view restored, no explicit view -> width default
    pg.select_option('#view','stacked');pg.wait_for_timeout(200);h=pg.evaluate('location.hash')
    p2=ctx.new_page();p2.goto(U+h);p2.wait_for_timeout(1800);chk(p2.input_value('#view')=='stacked' and p2.evaluate('document.body.classList.contains("vstacked")'),n,'hash restore',h)
    # family drawer opens with dataset members and swap works
    p2.goto(U+'#c=TAVI%20valve');p2.reload();p2.wait_for_timeout(1500)
    if p2.locator('#hd .fam').count():
      p2.click('#hd .fam >> nth=0');p2.wait_for_timeout(300);chk(p2.evaluate("document.querySelector('#fd').classList.contains('open')")and p2.locator('#fdb .fm').count()>=2,n,'family drawer')
      if p2.locator('#fdb .sw').count():
        m=p2.get_attribute('#fdb .sw >> nth=0','data-m');p2.click('#fdb .sw >> nth=0');p2.wait_for_timeout(300);chk(p2.input_value('#hd .dsel[data-i="0"]')==m,n,'family swap',m)
    print(n,'checked ok so far, mismatches',len(bad))
  b.close()
print('mismatches',bad);print('errors',errs)
