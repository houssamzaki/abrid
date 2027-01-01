import {spawn} from 'node:child_process';
import {writeFile} from 'node:fs/promises';
import path from 'node:path';
import {pathToFileURL} from 'node:url';
const root='C:/Users/Houssam/SecondBrain/Projects/Abrid/08-Experiments/Web/landing-page/pages';
const chrome=spawn('C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',['--headless=new','--no-first-run','--remote-debugging-port=19482','--user-data-dir='+path.resolve('abrid-deck-build/edge-profile-2'),'about:blank'],{windowsHide:true,stdio:'ignore'});
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
try {
 let pages;
 for(let i=0;i<100;i++){try{pages=await (await fetch('http://127.0.0.1:19482/json/list')).json();break}catch{await sleep(150)}}
 if(!pages?.length)throw Error('Chrome unavailable');
 const ws=new WebSocket(pages[0].webSocketDebuggerUrl);
 await new Promise((r,j)=>{ws.onopen=r;ws.onerror=j});
 let id=0;const pending=new Map();
 ws.onmessage=e=>{const m=JSON.parse(e.data);if(pending.has(m.id)){pending.get(m.id)(m);pending.delete(m.id)}};
 const call=(method,params={})=>new Promise(r=>{let n=++id;pending.set(n,r);ws.send(JSON.stringify({id:n,method,params}))});
 await call('Page.enable');
 await call('Emulation.setDeviceMetricsOverride',{width:1440,height:810,deviceScaleFactor:1,mobile:false});
 await call('Emulation.setEmulatedMedia',{features:[{name:'prefers-reduced-motion',value:'reduce'}]});
 await call('Page.bringToFront');
 for(const [page,mode,out] of [['hero','dark','hero-dark'],['chat','dark','chat-dark']]){
   await call('Page.navigate',{url:pathToFileURL(root+'/'+page+'.html').href});await sleep(1000);
   await call('Runtime.evaluate',{expression:page==='hero'? `if(document.documentElement.dataset.theme !== '${mode}') document.querySelector('.theme').click()` : `if(document.body.classList.contains('light-mode') !== ${mode==='light'}) document.querySelector('.theme-toggle').click()`});
   await sleep(350);
   const shot=await Promise.race([call('Page.captureScreenshot',{format:'png',fromSurface:true,captureBeyondViewport:false}),sleep(20000).then(()=>{throw Error('Screenshot timeout')})]);
   if(!shot.result?.data)throw Error(JSON.stringify(shot));
   await writeFile('abrid-deck-assets/'+out+'.png',Buffer.from(shot.result.data,'base64'));
 }
 ws.close();
}finally{chrome.kill()}
