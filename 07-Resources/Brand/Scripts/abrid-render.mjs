import {spawn} from 'node:child_process';
import {readFile,writeFile,readdir,mkdir} from 'node:fs/promises';
import path from 'node:path';
import os from 'node:os';
const root=path.resolve(import.meta.dirname,'../Identity-Study');
const chrome=spawn('C:/Program Files/Google/Chrome/Application/chrome.exe',[
 '--headless=new','--disable-gpu','--no-first-run','--remote-debugging-port=19387',
 '--user-data-dir='+path.join(os.tmpdir(),'abrid-render-profile'),'about:blank'
],{windowsHide:true,stdio:'ignore'});
try {
 let pages;
 for(let i=0;i<80;i++){
   try{pages=await (await fetch('http://127.0.0.1:19387/json/list')).json();break}
   catch{await new Promise(r=>setTimeout(r,150))}
 }
 if(!pages?.length) throw Error('Chrome debugging endpoint unavailable');
 const ws=new WebSocket(pages[0].webSocketDebuggerUrl);
 await new Promise((r,j)=>{ws.onopen=r;ws.onerror=j});
 let id=0;const pending=new Map();
 ws.onmessage=e=>{const m=JSON.parse(e.data);if(pending.has(m.id)){pending.get(m.id)(m);pending.delete(m.id)}};
 const call=(method,params)=>new Promise(r=>{const n=++id;pending.set(n,r);ws.send(JSON.stringify({id:n,method,params}))});
 async function render(file,width,height,out){
   const data=(await readFile(file)).toString('base64');
   const expr=`(async()=>{const im=new Image();im.src="data:image/svg+xml;base64,${data}";await im.decode();const c=document.createElement("canvas");c.width=${width};c.height=${height};c.getContext("2d").drawImage(im,0,0,c.width,c.height);return c.toDataURL("image/png").split(",")[1]})()`;
   const res=await call('Runtime.evaluate',{expression:expr,awaitPromise:true,returnByValue:true});
   if(!res.result?.result?.value)throw Error(JSON.stringify(res).slice(0,500));
   const buf=Buffer.from(res.result.result.value,'base64');await writeFile(out,buf);return buf;
 }
 for(const folder of ['masters','icons']){
   await mkdir(root+'/png/'+folder,{recursive:true});
   for(const f of await readdir(root+'/'+folder)){
     const svg=await readFile(root+'/'+folder+'/'+f,'utf8');
     const w=Number(svg.match(/width="([\d.]+)"/)[1]),h=Number(svg.match(/height="([\d.]+)"/)[1]);
     const scale=folder==='icons'?4:4;
     await render(root+'/'+folder+'/'+f,Math.round(w*scale),Math.round(h*scale),root+'/png/'+folder+'/'+f.replace('.svg','.png'));
   }
 }
 for(const [f,w,h] of [['comparison',1600,1120],['application-studies',1600,1000]])
   await render(root+'/'+f+'.svg',w,h,root+'/'+f+'.png');
 for(const n of [4,5,6]){
   const frames=[];
   for(const s of [16,32,48]){
     const f=root+'/icons/'+String(n).padStart(2,'0')+'-light.svg';
     frames.push([s,await render(f,s,s,root+'/icons/'+n+'-'+s+'.png')]);
   }
   const header=Buffer.alloc(6+16*frames.length);header.writeUInt16LE(1,2);header.writeUInt16LE(frames.length,4);
   let off=header.length;
   frames.forEach(([s,b],i)=>{let p=6+i*16;header[p]=s;header[p+1]=s;header.writeUInt16LE(1,p+4);header.writeUInt16LE(32,p+6);header.writeUInt32LE(b.length,p+8);header.writeUInt32LE(off,p+12);off+=b.length});
   await writeFile(root+'/icons/'+n+'.ico',Buffer.concat([header,...frames.map(x=>x[1])]));
 }
 ws.close();
} finally {chrome.kill()}
