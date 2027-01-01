import fs from 'node:fs/promises';
import path from 'node:path';
import {createRequire} from 'node:module';
import {pathToFileURL} from 'node:url';
const r='C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1130-87-0_26.1130.87.0_x64__3k8sg7r9htsxt/dependencies';
const require=createRequire(r+'/node/node_modules/sharp/package.json');
const sharp=require('sharp');
const {Presentation,PresentationFile}=await import(pathToFileURL(r+'/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs').href);
const assets=path.resolve(import.meta.dirname,'../deck-assets');
const REPO=path.resolve(import.meta.dirname,'../../..');
const CANONICAL_IMG={'mascot.png':path.join(REPO,'07-Resources/Brand/Mascot/ABRID Moroccan Legal Mascot.png')};
for(const name of ['website-light','website-dark','chat-dark-original','chat-light-original']){
 await sharp(path.join(assets,name+'.webp')).png().toFile(path.join(assets,name+'.png'));
}
const p=Presentation.create({slideSize:{width:1280,height:720}});
const dark='#193F36', muted='#40534D', white='#FFFFFF', bg='#F7F6F2';
const line={style:'solid',fill:'none',width:0};
function text(s,t,x,y,w,h,size,color=dark,bold=false){
 let a=s.shapes.add({geometry:'textbox',position:{left:x,top:y,width:w,height:h},fill:'none',line});
 a.text=t;a.text.style={fontFamily:'Arial',fontSize:size+'pt',color,bold};return a;
}
async function picture(s,name,x,y,w,h){
 const b=await fs.readFile(CANONICAL_IMG[name]??path.join(assets,name));
 s.images.add({blob:b.buffer.slice(b.byteOffset,b.byteOffset+b.byteLength),contentType:'image/png',fit:'contain',alt:name,position:{left:x,top:y,width:w,height:h}});
}
function page(){let s=p.slides.add();s.background.fill=bg;return s}
{
 let s=page();
 text(s,'ABRID',75,235,570,100,54,dark,true);
 text(s,'Project progress',78,345,560,70,26,muted);
 await picture(s,'mascot.png',660,68,550,580);
}
{
 let s=page();
 text(s,'What we did so far',70,55,1100,70,34,dark,true);
 const lines=[
  'Chose the ABRID name and designed the logo',
  'Created the Moroccan mascot',
  'Designed the website and chat screens',
  'Collected 47 official legal PDFs',
  'Built and tested a local legal-answer prototype'
 ];
 lines.forEach((v,i)=>{text(s,String(i+1).padStart(2,'0'),73,163+i*90,65,50,18,'#2846A1',true);text(s,v,145,158+i*90,1040,62,24,muted);});
}
for(const [title,file] of [
 ['Website design','website-light.png'],
 ['Landing page','website-dark.png'],
 ['Chat screen in dark mode','chat-dark-original.png'],
 ['Chat screen in light mode','chat-light-original.png']
]){
 let s=page();text(s,title,55,23,1170,53,24,dark,true);
 await picture(s,file,48,82,1184,620);
}
const out=path.resolve(import.meta.dirname,'..');
await fs.mkdir(out,{recursive:true});
await (await PresentationFile.exportPptx(p)).save(path.join(out,'ABRID_Project_Journey_Simple.pptx'));
for(let i=0;i<p.slides.items.length;i++){
 let b=await p.export({slide:p.slides.items[i],format:'png',scale:0.75});
 await fs.writeFile(path.resolve(import.meta.dirname,'simple-'+(i+1)+'.png'),new Uint8Array(await b.arrayBuffer()));
}
console.log('Created 6 slides');
