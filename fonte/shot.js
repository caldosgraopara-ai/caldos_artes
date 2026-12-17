const {chromium}=require('playwright');(async()=>{const [,, src,out,w,h]=process.argv;const b=await chromium.launch();const p=await b.newPage({viewport:{width:+w||1080,height:+h||1350}});
await p.goto('file://'+require('path').resolve(src));await p.waitForTimeout(1500);await p.evaluate(()=>document.fonts.ready);
await p.screenshot({path:out,type:out.endsWith('.jpg')?'jpeg':'png',quality:out.endsWith('.jpg')?92:undefined});await b.close()})();
