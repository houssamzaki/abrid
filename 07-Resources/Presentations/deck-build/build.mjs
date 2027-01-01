import fs from 'node:fs/promises';
import path from 'node:path';
import {pathToFileURL} from 'node:url';
const runtime='C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1130-87-0_26.1130.87.0_x64__3k8sg7r9htsxt/dependencies';
const {Presentation,PresentationFile}=await import(pathToFileURL(runtime+'/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs').href);
const p=Presentation.create({slideSize:{width:1280,height:720}});
const C={forest:'#193F36',ink:'#14241F',ivory:'#F4F2EC',sage:'#DCE3D9',gold:'#C6A15B',blue:'#2846A1',muted:'#50635B',white:'#FFFFFF',dark:'#101D29',pale:'#E7EDF9'};
const A=path.resolve(import.meta.dirname,'../deck-assets');
const REPO=path.resolve(import.meta.dirname,'../../..');
const CANONICAL_IMG={
 'mascot.png':path.join(REPO,'07-Resources/Brand/Mascot/ABRID Moroccan Legal Mascot.png'),
 'zellige.png':path.join(REPO,'07-Resources/Brand/Mascot/Majorelle Blue Zellige Star Frame.png'),
 'full.png':path.join(REPO,'07-Resources/Brand/Mascot/ABRID Mascot Full-Length Character Reference.png'),
 'logo.png':path.join(REPO,'07-Resources/Brand/River-Bend/masters/river-bend-horizontal-forest.png'),
 'hybrid.png':path.join(REPO,'07-Resources/Brand/River-Parallel-v2/masters/horizontal-forest.png'),
 'chat.png':path.join(REPO,'08-Experiments/Web/screenshots/chat-motion.png'),
 'mobile.png':path.join(REPO,'08-Experiments/Web/screenshots/chat-mobile.png'),
};
const none={style:'solid',fill:'none',width:0};
function box(s,x,y,w,h,fill,geometry='rect',stroke='none',sw=0){
 return s.shapes.add({geometry,position:{left:x,top:y,width:w,height:h},fill,line:{style:'solid',fill:stroke,width:sw}});
}
function txt(s,t,x,y,w,h,size=24,color=C.ink,bold=false){
 let q=s.shapes.add({geometry:'textbox',position:{left:x,top:y,width:w,height:h},fill:'none',line:none});
 q.text=t;q.text.style={fontFamily:'Arial',fontSize:size+'pt',color,bold};return q;
}
function slide(section,title,sub=''){
 let s=p.slides.add();s.background.fill=C.ivory;
 txt(s,section.toUpperCase(),64,35,1050,24,12,C.muted,true);
 txt(s,title,64,76,1150,62,32,C.forest,true);
 if(sub)txt(s,sub,66,143,1120,48,18,C.muted);
 return s;
}
function footer(s,n,dark=false){
 const col=dark?C.sage:C.muted;
 box(s,64,667,1152,1,dark?'#527168':'#C9D1C8');
 txt(s,'ABRID  /  PROJECT REVIEW',64,678,550,22,10,col,true);
 txt(s,String(n).padStart(2,'0'),1170,676,48,25,11,col,true);
}
function notes(s,source,cue=''){
 s.speakerNotes.text=(cue?'Notes\n'+cue+'\n\n':'')+'Sources\n'+source;
}
async function img(s,name,x,y,w,h,fit='contain'){
 let b=await fs.readFile(CANONICAL_IMG[name]??path.join(A,name));
 return s.images.add({blob:b.buffer.slice(b.byteOffset,b.byteOffset+b.byteLength),contentType:'image/png',alt:name,fit,position:{left:x,top:y,width:w,height:h}});
}
function item(s,num,head,body,x,y,w=520){
 txt(s,num,x,y,55,34,17,C.blue,true);
 txt(s,head,x+60,y-3,w-60,40,22,C.forest,true);
 txt(s,body,x+60,y+40,w-70,75,17,C.muted);
}
const project='ABRID repository: START-HERE.md, HANDOFF.md, STATUS.md, INDEX.md and Decisions.md.';
const roadmap='01-Roadmap/ABRID_Product_and_Engineering_Roadmap.md, executive summary and scope.';
const corpus='05-Documentation/Legal-Corpus.md and 07-Resources/Legal-Corpus/Source-Registry/document-registry.csv.';
const legal='02-Research/Data-Protection-Verification.md; Law 09-08 Article 10 and CNDP direct marketing guidance linked there.';
const brand='07-Resources/Brand/README.md and River-Bend/Brand-guide.md; River-Parallel-v2/Brand-guide.md.';
const web='08-Experiments/Web/README.md and screenshots/; local landing-page/pages/hero.html and chat.html.';
// 1
{
 let s=p.slides.add();s.background.fill=C.forest;
 box(s,682,0,598,720,C.white);
 await img(s,'mascot.png',690,60,580,600);
 txt(s,'ABRID',64,135,590,115,60,C.white,true);
 box(s,66,265,90,5,C.gold);
 txt(s,'The path to Moroccan legal information',66,300,550,150,30,C.white);
 txt(s,'Project journey  /  January 2027',68,575,560,40,16,C.sage);
 notes(s,project+'\n'+roadmap+'\nMascot: 07-Resources/Brand/Mascot/ABRID Moroccan Legal Mascot.png.','Introduce ABRID as a Morocco-first legal information project. The project is still in development.');
}
// 2
{
 let s=slide('01 / The idea','A simpler way to find Moroccan legal information','The first audience is Moroccan citizens with everyday questions.');
 txt(s,'The problem',66,226,480,50,24,C.forest,true);
 txt(s,'Legal texts can be difficult to locate, read and verify. People need a clear route to the relevant provision.',66,284,500,165,23,C.ink);
 box(s,632,215,2,340,C.sage);
 txt(s,'The product idea',680,226,480,50,24,C.forest,true);
 txt(s,'Ask a question in everyday language. Get a short explanation with the official source and a clear statement of uncertainty.',680,284,500,180,23,C.ink);
 footer(s,2);notes(s,roadmap,'Frame the problem as the product hypothesis. User research is still needed to validate it.');
}
// 3
{
 let s=slide('01 / The idea','Why we chose ABRID','The name draws on the Amazigh word for “path”.');
 txt(s,'ABRID',65,236,600,130,62,C.forest,true);
 txt(s,'A path through legal sources',69,383,570,85,25,C.muted);
 await img(s,'zellige.png',750,207,375,410);
 footer(s,3);notes(s,brand+'\nMascot/zellige artwork: 07-Resources/Brand/Mascot/Majorelle Blue Zellige Star Frame.png.');
}
// 4
{
 let s=slide('02 / Product scope','The first use case is personal data protection','A focused starting point for the wider Moroccan legal-information vision.');
 item(s,'01','Audience','Citizens asking general questions about Moroccan privacy and personal data.',68,225,560);
 item(s,'02','Experience','Short answers with article references and links to official sources.',68,365,560);
 item(s,'03','Languages','The product aims to adapt to Arabic, Darija and French, with English support planned.',655,225,545);
 item(s,'04','Boundaries','Personal case advice and court predictions remain outside the scope.',655,365,545);
 footer(s,4);notes(s,roadmap+'\nDecisions.md, D-008.');
}
// 5
{
 let s=slide('03 / Legal research','We built a source inventory','Batch 01 provides a pinned starting corpus of official Moroccan documents.');
 for(const [x,v,l] of [[66,'47','official PDFs'],[450,'5,355','PDF pages'],[830,'12','official publisher portals']]){
   txt(s,v,x,235,365,95,48,C.forest,true);txt(s,l,x+2,338,360,65,20,C.muted);
 }
 box(s,66,448,1140,2,C.sage);
 txt(s,'The registry records source URLs, dates, edition details and SHA-256 hashes. Arabic originals and French editions support review.',68,477,1095,105,22,C.ink);
 footer(s,5);notes(s,corpus+'\nINDEX.md, Authoritative Legal Corpus.','The 47 PDFs include 35 Arabic and 12 French editions. These counts describe the batch, not all Moroccan law.');
}
// 6
{
 let s=slide('03 / Legal research','Legal verification shaped the retrieval rules','We reviewed Law 09-08 and its implementing decree against official editions.');
 item(s,'01','Check the edition','Compare extracted passages against rendered PDF pages and retain page references.',68,222,560);
 item(s,'02','Track legal changes','Record publication and commencement evidence. Investigate amendments and applicability.',68,366,560);
 box(s,655,218,535,350,C.forest,'roundRect');
 txt(s,'Current-law status',688,253,460,50,24,C.white,true);
 txt(s,'Still under review',688,318,455,65,27,C.gold,true);
 txt(s,'The reviewed editions support historical, dated explanations. Current applicability needs further verification.',688,394,450,125,18,C.white);
 footer(s,6);notes(s,legal,'Explain why source dates and applicability are separate checks.');
}
// 7
{
 let s=slide('04 / Engineering','How the local retrieval pipeline works','The processor preserves a trail from the original document to each reviewed passage.');
 const steps=[['01','Acquire','Official PDF and receipt'],['02','Extract','Page text and OCR where needed'],['03','Review','Article boundaries and source checks'],['04','Retrieve','SQLite keyword and semantic search'],['05','Answer','Cited reply or abstention']];
 for(let i=0;i<steps.length;i++){
  let x=65+i*230;box(s,x,239,210,270,i===4?C.forest:C.sage,'roundRect');
  let col=i===4?C.white:C.forest;
  txt(s,steps[i][0],x+16,260,175,35,15,i===4?C.gold:C.blue,true);
  txt(s,steps[i][1],x+16,308,175,45,21,col,true);
  txt(s,steps[i][2],x+16,365,176,115,16,col);
 }
 txt(s,'The local SMS workflow uses reviewed evidence and fixed intent patterns.',68,553,1100,60,19,C.muted);
 footer(s,7);notes(s,corpus+'\n04-Development/Document-Processor/README.md and answer.py.');
}
// 8
{
 let s=slide('04 / Engineering','The first tests cover a narrow workflow','The local prototype answers general English and French questions about advertising SMS.');
 txt(s,'28',68,228,330,85,45,C.forest,true);
 txt(s,'page-checked passages',70,315,340,65,19,C.muted);
 txt(s,'20 / 20',463,228,350,85,45,C.forest,true);
 txt(s,'unit tests passed',465,315,345,65,19,C.muted);
 txt(s,'22 / 22',850,228,345,85,45,C.forest,true);
 txt(s,'CLI question cases passed',852,315,355,65,19,C.muted);
 box(s,68,430,1125,2,C.sage);
 txt(s,'These checks cover the local slice and its boundaries. Broader citizen questions and current-law verification remain open.',70,465,1080,110,22,C.ink);
 footer(s,8);notes(s,'HANDOFF.md, Current checkpoint. Tests recorded 29 December 2026.\n05-Documentation/Legal-Corpus.md, grounded CLI answer for advertising SMS.');
}
// 9
{
 let s=slide('04 / Engineering','A source-aware answer has clear limits','Example workflow: a question about marketing messages by SMS.');
 item(s,'01','Find the source','Retrieve reviewed Article 10 of Law 09-08 and relevant CNDP guidance.',68,220,570);
 item(s,'02','Explain carefully','Distinguish the wording of the statute from the regulator’s SMS guidance.',68,353,570);
 item(s,'03','Show uncertainty','Label the dated edition and avoid claims about current applicability until verified.',68,483,570);
 await img(s,'jury.png',670,235,520,320);
 txt(s,'Earlier local interface experiment',675,565,520,35,14,C.muted);
 footer(s,9);notes(s,legal+'\nHANDOFF.md, Current checkpoint.\nInterface image: 08-Experiments/Web/screenshots/jury-desktop.png.');
}
// 10
{
 let s=slide('05 / Visual identity','The logo connects the name to a path','The approved River Bend study uses an organic route and a separate dot.');
 box(s,65,225,700,315,C.white,'roundRect');
 await img(s,'logo.png',100,275,620,200);
 txt(s,'River Bend',810,237,390,45,24,C.forest,true);
 txt(s,'The outlined Najma wordmark pairs with the path symbol. Forest and warm ivory form the core palette.',810,294,380,150,18,C.muted);
 txt(s,'Parallel-route study',810,449,380,42,18,C.forest,true);
 await img(s,'hybrid.png',810,495,350,95);
 footer(s,10);notes(s,brand+'\nLogo: River-Bend/masters/river-bend-horizontal-forest.png.');
}
// 11
{
 let s=slide('05 / Visual identity','The mascot gives ABRID a human face','A Moroccan character designed to make legal information feel approachable.');
 await img(s,'mascot.png',68,200,465,445);
 txt(s,'The visual choices',588,225,575,50,24,C.forest,true);
 txt(s,'A red fez and traditional clothing connect the character to Moroccan heritage.',590,288,570,100,20,C.ink);
 txt(s,'The law book and scales signal the subject. The blue zellige frame carries the Moroccan reference into the background.',590,406,565,135,20,C.ink);
 footer(s,11);notes(s,'07-Resources/Brand/Mascot/ABRID Moroccan Legal Mascot.png and Majorelle Blue Zellige Star Frame.png.');
}
// 12
{
 let s=slide('05 / Visual identity','The character has a reusable reference set','Portrait and turnaround studies help keep the mascot consistent across future artwork.');
 await img(s,'full.png',90,205,470,425);
 txt(s,'Reference uses',630,246,525,50,24,C.forest,true);
 txt(s,'Use the full-length reference for poses and proportions. The project also stores profile, rear-view and portrait studies.',630,314,525,155,20,C.ink);
 txt(s,'The mascot is a brand asset. Legal answers still need sources and clear limits.',630,492,525,105,18,C.muted);
 footer(s,12);notes(s,'07-Resources/Brand/Mascot/ABRID Mascot Full-Length Character Reference.png and Brand/README.md.');
}
// 13
{
 let s=slide('06 / Website experiments','The landing page introduces the chat experience','Design preview of the dark landing page prototype.');
 box(s,65,205,1150,428,'#0B1725','roundRect');
 txt(s,'Abrid',103,225,230,38,19,C.white,true);
 txt(s,'Product       How it works',455,229,355,30,12,'#B3C9E1');
 txt(s,'Light mode       Get started',915,229,265,30,12,C.white);
 txt(s,'Your knowledge,\nready to work.',105,300,485,125,32,C.white,true);
 txt(s,'Abrid brings scattered sources into one workspace, so every answer starts with the right context.',106,436,455,90,16,'#B3C9E1');
 box(s,106,547,192,42,'#DCE9F9','roundRect');
 txt(s,'Start chat',119,554,180,30,13,C.dark,true);
 box(s,611,290,557,299,'#193352','roundRect');
 txt(s,'Abrid',637,306,150,30,14,C.white,true);
 txt(s,'What can I help you with?',655,364,480,55,23,C.white);
 box(s,655,431,475,88,'#101D29','roundRect');
 txt(s,'Ask anything',670,443,390,32,14,'#B3C9E1');
 txt(s,'DeepThink',671,483,220,30,12,'#8DB5FF');
 footer(s,13);notes(s,web+'\nDesign preview recreated from the landing-page prototype and the supplied website reference.','The landing page and embedded chat are interface experiments.');
}
// 14
{
 let s=slide('06 / Website experiments','The chat explores light and dark modes','The saved light-mode capture shows the prompt, suggestions and background treatment.');
 box(s,110,197,1060,452,C.white,'roundRect');
 await img(s,'chat.png',125,202,1030,438);
 footer(s,14);notes(s,web+'\nImage: 08-Experiments/Web/screenshots/chat-motion.png.','The chat screen is a prototype. Its sample interaction is separate from the legal-answer CLI.');
}
// 15
{
 let s=slide('06 / Website experiments','Other layouts explored the home experience','The team explored several directions for presenting source search and chat.');
 await img(s,'rug.png',65,218,555,320);
 await img(s,'mobile.png',673,218,510,320);
 txt(s,'Rug home concept',70,556,550,40,20,C.forest,true);
 txt(s,'Chat mobile layout',678,556,510,40,20,C.forest,true);
 txt(s,'Rug is a separate RAG demo and has not been integrated with the legal-answer CLI.',70,608,1110,40,15,C.muted);
 footer(s,15);notes(s,web+'\n08-Experiments/RAG-Demo/README.md.\nImages: screenshots/rug-home.png and chat-mobile.png.');
}
// 16
{
 let s=p.slides.add();s.background.fill=C.forest;
 txt(s,'07 / NEXT STEPS',65,40,1000,28,12,C.sage,true);
 txt(s,'What comes next',64,85,1100,70,34,C.white,true);
 const rows=[['01','Verify Article 10 applicability','Check amendments, commencement and relevant sector rules.'],['02','Test with independent citizen questions','Include Arabic, Darija and French, plus questions that need an abstention.'],['03','Connect the legal workflow to the web','Integrate the verified answer path with the interface and test it before launch.']];
 rows.forEach((r,i)=>{let y=203+i*130;txt(s,r[0],68,y,65,40,18,C.gold,true);txt(s,r[1],140,y-3,1040,42,23,C.white,true);txt(s,r[2],141,y+43,1030,65,18,C.sage);if(i<2)box(s,140,y+111,1045,1,'#527168');});
 footer(s,16,true);notes(s,'HANDOFF.md, Resume here. Roadmap, execution checkpoint.','Close by emphasizing the remaining legal verification and independent evaluation work. The product has not launched.');
}
const out=path.resolve(import.meta.dirname,'..');
await fs.mkdir(out,{recursive:true});
const draft=path.resolve(import.meta.dirname,'candidate.pptx');
await (await PresentationFile.exportPptx(p)).save(draft);
console.log('Exported '+p.slides.items.length+' slides to '+draft);
for(let i=0;i<p.slides.items.length;i++){
 try{
  let blob=await p.export({slide:p.slides.items[i],format:'png',scale:0.75});
  await fs.writeFile(path.resolve(import.meta.dirname,'slide-'+String(i+1).padStart(2,'0')+'.png'),new Uint8Array(await blob.arrayBuffer()));
 }catch(e){console.error('Render slide '+(i+1)+': '+e.message)}
}
