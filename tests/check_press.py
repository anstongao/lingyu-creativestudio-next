"""用独立的临时浏览器配置离线测试生产工具。只在内存合成纯色占位矩形。"""
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

p=Path(__file__).resolve().parents[1]/'tools'/'press.html'
h=p.read_text(encoding='utf-8')
tests="""<script>
(async()=>{
 function img(col,w=1080,h=1920,extra=()=>{}){let o=document.createElement('canvas');o.width=w;o.height=h;let ctx=o.getContext('2d');if(col){ctx.fillStyle=col;ctx.fillRect(0,0,w,h)}extra(ctx);return createImageBitmap(o)}
 let a=await img('#233'),p=await img('#fff',900,800),test=[]
 function attempt(label,f,ok){try{let z=f();if(!ok)throw Error('FAILED TEST');test.push([label,z.slice(0,85)])}catch(e){if(ok||e.message==='FAILED TEST')throw e;test.push([label,e.message])}}
 for(let [y,col] of [[1570,'#eee'],[911,'#eee'],[1830,'#eee'],[1570,'#eee8']]){
  let fr=await img('',1080,1920,q=>{q.fillStyle=col;q.fillRect(0,y,1080,1920)})
  attempt('cover'+y+col,()=>inspect(a,p,fr,'letter'),y===1570&&col==='#eee')
 }
 let rev=await img('#320')
 for(let col of ['#fff','#fff8','#888','#000']){
  let mask=await img('#000',1080,1920,q=>{q.fillStyle=col;q.fillRect(0,0,600,900)})
  attempt('edit'+col,()=>inspect(a,rev,mask,'edit'),col==='#fff')
 }
 let cut=await img('#fff',200,300),w=await img('#fff')
 attempt('size',()=>inspect(a,rev,cut,'edit'),false)
 attempt('white',()=>inspect(a,rev,w,'edit'),false)
 if(test.length!==10)throw Error('missing tests')
 const note=document.createElement('pre')
 note.id='test-results'
 note.textContent=JSON.stringify(test)
 document.body.appendChild(note)

})().catch(e=>document.body.textContent='TEST_FAILURE'+e.message)
</script>"""
with tempfile.TemporaryDirectory() as temp:
    d=Path(temp)
    test=d/'index.html'
    test.write_text(h.replace('</html>',tests+'</html>'),encoding='utf-8')
    run=subprocess.run([sys.argv[1],'--headless','--disable-background-networking','--disable-sync',
          '--no-first-run','--no-default-browser-check','--disable-extensions','--disable-gpu',
          '--user-data-dir='+str(d/'profile'),'--virtual-time-budget=15000','--dump-dom',test.as_uri()],
          capture_output=True,text=True,timeout=60)
    rows=re.search(r'<pre id="test-results">(.*?)</pre>',run.stdout)
    if not rows:
        print(run.stdout[-220:],run.stderr[-500:])
        raise SystemExit(1)
    cases=json.loads(rows.group(1))
    assert len(cases)==10
    print('PASS',len(cases),'browser cases:',[row[0] for row in cases])
