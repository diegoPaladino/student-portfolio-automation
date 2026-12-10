// LEAE registry separates source assets, articulation and placement rules.
let registry={assets:[]};
export async function loadAssets(){try{registry=await (await fetch('/art/registry.json',{cache:'no-store'})).json();}catch{registry={assets:[]};}}
export function ornament(id){
 const asset=registry.assets.find(a=>a.id===id&&a.src);if(!asset)return null;
 const node=document.createElement('span');node.className='ornament '+asset.motion;node.dataset.asset=id;
 const image=document.createElement('img');image.src=asset.src;image.alt='';image.draggable=false;image.decoding='async';image.loading='lazy';
 image.style.transformOrigin=asset.pivot.map(v=>v*100+'%').join(' ');node.append(image);
 node.style.aspectRatio=(asset.dimensions?.[0]||1)+'/'+(asset.dimensions?.[1]||1);
 // Independently supplied PNG/WebP/SVG layers can replace masked composites
 // through the registry alone; all pivots and boxes use normalized coordinates.
 if(asset.parts?.length){
  if(asset.hideComposite)image.hidden=true;
  for(const part of asset.parts){
   const layer=document.createElement('img');layer.src=part.src;layer.alt='';layer.className='asset-part';
   const box=part.box||[0,0,1,1],pivot=part.pivot||asset.pivot;
   Object.assign(layer.style,{left:box[0]*100+'%',top:box[1]*100+'%',width:box[2]*100+'%',height:box[3]*100+'%',transformOrigin:pivot.map(v=>v*100+'%').join(' ')});
   layer.style.animationName={spin:'rotor',wing:'wingbeat',sway:'grass',petal:'petal'}[part.motion]||'none';
   layer.style.animationDuration=(part.duration||asset.duration)+'s';layer.style.animationIterationCount='infinite';
   if(part.clip)layer.style.clipPath=part.clip;node.append(layer);
  }
 }
 if(asset.motion==='flutter'){
  image.className='wing left-wing';const right=image.cloneNode();right.className='wing right-wing';node.append(right);
  const body=image.cloneNode();body.className='butterfly-body';node.append(body);
 }
 if(asset.motion==='hover'){
  const wing=image.cloneNode();wing.className='bird-wing';node.append(wing);
 }
 if(asset.motion==='bloom'){
  const petalAsset=registry.assets.find(a=>a.id==='leaf'&&a.src);
  if(petalAsset)for(let i=0;i<3;i++){const petal=document.createElement('img');petal.src=petalAsset.src;petal.alt='';petal.className='petal';petal.style.setProperty('--petal-phase',-i+'s');node.append(petal);}
 }
 node.style.setProperty('--duration',asset.duration+'s');return node;
}
// DACE/ADC: deterministic free-space packing with an accessible decorative coda.
const themes=[['plane','balloon','cloud'],['book','pencil','letters-numbers'],['butterfly','flower','star'],['cloud','sun','plane'],['grass','watering-can','ladybug'],['flower','hummingbird','bee'],['cloud','leaf','balloon'],['crayon','book','pencil'],['leaf','butterfly','grass'],['bee','flower','ladybug'],['science-kit','rocket','pinwheel'],['book','star','letters-numbers'],['balloon','confetti','star']];
const species={book:'pages',pinwheel:'spin',butterfly:'flutter',hummingbird:'hover',ladybug:'crawl',bee:'orbit',crayon:'draw',flower:'bloom',grass:'grass',plane:'fly',rocket:'fly',balloon:'rise',cloud:'cloud',sun:'glow',star:'twinkle',leaf:'drift'};
const intersects=(a,b)=>a.x<b.x+b.width&&b.x<a.x+a.width&&a.y<b.y+b.height&&b.y<a.y+a.height;
export function plan(module,seed=0){
 const ratio=module.width/module.height;
 const protectedBoxes=[...(module.text||[]).map(t=>t.box).filter(Boolean).map(b=>({x:b.x-.012,y:b.y-.008,width:b.width+.024,height:b.height+.016})),...(module.photos||[]).map(p=>({x:p.box.x+.02*p.box.width,y:p.box.y+.02*p.box.height,width:p.box.width*.96,height:p.box.height*.96}))];
 const layer=module.artistic_layer||{mode:'auto'};
 const theme=themes[((module.project||0)%themes.length+themes.length)%themes.length];
 const choices=layer.mode==='custom'?(layer.objects||[]):theme.map((asset,i)=>({asset,variant:['original','warm','cool'][(seed+i)%3],delay:(seed%11+i*1.7),phase:true}));
 const slots=[];
 for(const [index,object] of choices.entries()){
  let box=null;
  if(layer.mode==='custom'){
   const b={x:object.x??.05,y:object.y??.4,width:object.width??.22,height:(object.width??.22)*ratio};
   if(b.x+b.width<=1&&b.y+b.height<=1&&!protectedBoxes.some(p=>intersects(b,p)))box=b;
  }else{
   search:for(const width of [.38,.30,.24,.18]){
    const height=width*ratio*1.55;
    // Rotated scan order gives deterministic variety while preserving large free regions.
    for(let k=0;k<23;k++){
     const y=.04+((k+index*7+seed%13)%23)*.04;
     for(const x of [.02,.98-width,.5-width/2]){
      const b={x,y,width,height};
      if(y+height<=.98&&!protectedBoxes.some(p=>intersects(b,p))){box=b;break search;}
     }
    }
   }
  }
  if(box&&layer.mode!=='custom')protectedBoxes.push(box);
  slots.push({...object,box,coda:!box,index});
 }
 return slots;
}
function configure(node,item){
 const behavior=item.behavior&&item.behavior!=='auto'?item.behavior:species[item.asset]||'sway';
 node.classList.add('dace');node.dataset.behavior=behavior;node.dataset.trajectory=item.trajectory||'auto';
 node.dataset.variant=item.variant||'original';
 node.style.setProperty('--speed',String(item.speed||1));node.style.setProperty('--amplitude',(item.amplitude??35)+'px');
 node.style.setProperty('--travel',(item.amplitude??35)+'px');
 node.style.setProperty('--delay',(item.phase?-1:1)*(item.delay||0)+'s');node.style.setProperty('--rotation',(item.rotation||0)+'deg');
 node.style.opacity=item.opacity??1;node.style.zIndex=String(item.depth??1);
 // Layers animate the actual page independently from its cover; no static-book claim.
 if(behavior==='pages')for(let i=0;i<3;i++){
  const page=document.createElement('i');page.className='turning-page';page.style.setProperty('--page-index',String(i));node.append(page);
 }
 if(behavior==='draw'){const trail=document.createElement('i');trail.className='crayon-trail';node.prepend(trail);}
}
export function artisticComposition(module,seed=0){
 const root=document.createElement('div');root.className='decorations artistic-layer';root.setAttribute('aria-hidden','true');
 const field=document.createElement('div');field.className='artistic-field';field.style.aspectRatio=`${module.width}/${module.height}`;root.append(field);
 const coda=document.createElement('div');coda.className='artistic-coda';
 for(const item of plan(module,seed)){
  const node=ornament(item.asset);if(!node)continue;configure(node,item);
  if(item.coda){node.dataset.relocated='protected-content';coda.append(node);}
  else{
   const slot=document.createElement('span');slot.className='artistic-slot';
   slot.style.zIndex=String(item.depth??1);
   Object.assign(slot.style,{left:item.box.x*100+'%',top:item.box.y*100+'%',width:item.box.width*100+'%',height:item.box.height*100+'%'});
   slot.append(node);field.append(slot);
  }
 }
 if(coda.childElementCount)root.append(coda);
 root.dataset.objects=String(root.querySelectorAll('.ornament').length);
 return root;
}
export function celebration(section){
 const host=document.createElement('div');host.className='celebration';host.setAttribute('aria-hidden','true');section.append(host);
 for(let i=0;i<18;i++){
  const id=i%3===0?'balloon':i%3===1?'confetti':'star';const node=ornament(id);if(!node)continue;
  node.classList.add('celebration-object');node.style.setProperty('--phase',i*.16+'s');
  node.style.left=(i*37%94)+'%';node.style.setProperty('--tilt',i*29+'deg');node.style.setProperty('--scale',String(.65+(i%4)*.18));host.append(node);
 }
 const button=document.createElement('button');button.className='celebrate-again';button.textContent='Celebrar novamente';section.append(button);
 let last=-Infinity;
 const reduced=()=>document.body.classList.contains('reduced')||matchMedia('(prefers-reduced-motion: reduce)').matches;
 function play(){
  if(reduced()||document.hidden||performance.now()-last<12000)return;
  last=performance.now();host.classList.remove('celebrating');void host.offsetWidth;host.classList.add('celebrating');
 }
 button.addEventListener('click',play);
 const observer=new IntersectionObserver(entries=>{if(entries.some(e=>e.isIntersecting))play();},{threshold:.2});observer.observe(section);
 return ()=>{observer.disconnect();button.removeEventListener('click',play);};
}
export function decorate(module,seed){return artisticComposition(module,seed);}
export function portalArt(){
 const host=document.querySelector('.portal-art');host.replaceChildren();
 for(const [id,position] of [['book','storybook'],['pinwheel','pinwheel'],['butterfly','small-book']]){
  const node=ornament(id);if(node){node.classList.add(position);host.append(node);}
 }
}
