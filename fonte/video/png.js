const {chromium}=require('playwright');const path=require('path');
(async()=>{const [,,src,out]=process.argv;const [f,q]=src.split('?');const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+path.resolve(f)+(q?'?'+q:''));await p.waitForTimeout(1200);await p.evaluate(()=>document.fonts.ready);
await p.screenshot({path:out,omitBackground:true});await b.close()})();
