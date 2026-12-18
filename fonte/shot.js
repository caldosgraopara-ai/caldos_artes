// uso: node shot.js <arquivo.html[?params]> <saida.png|jpg> <largura> <altura>
const {chromium}=require('playwright');const path=require('path');
(async()=>{const [,, src,out,w,h]=process.argv;const [f,qs]=src.split('?');
const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:+w||1080,height:+h||1350}});
await p.goto('file://'+path.resolve(f)+(qs?'?'+qs:''));await p.waitForTimeout(1200);
await p.evaluate(()=>document.fonts.ready);await p.waitForFunction(()=>!document.body.dataset||document.body.dataset.pronto!==undefined||true);await p.waitForTimeout(600);
const jpg=out.endsWith('.jpg');await p.screenshot({path:out,type:jpg?'jpeg':'png',quality:jpg?92:undefined});await b.close()})();
