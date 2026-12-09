import {decorate} from './decorations.js';
const $=selector=>document.querySelector(selector);
let manifest=null,previousFocus=null,observer=null;
const resource=name=>'/api/resource/'+encodeURIComponent(name);
async function request(url,body){
 const response=await fetch(url,{method:body?'POST':'GET',headers:body?{'Content-Type':'application/json'}:{},body:body?JSON.stringify(body):undefined,cache:'no-store',credentials:'same-origin'});
 if(!response.ok)throw new Error('access');return response.json();
}
function reset(){
 manifest=null;if(observer)observer.disconnect();$('#story').replaceChildren();$('#index ol').replaceChildren();
 $('#experience').hidden=true;$('#portal').hidden=false;$('#loading').hidden=true;$('#token').value='';
 $('#lightbox').close();$('#lightbox img').removeAttribute('src');
}
function openPhoto(asset,button){previousFocus=button;$('#lightbox img').src=resource(asset);$('#lightbox').showModal();$('#close').focus();}
function closePhoto(){$('#lightbox').close();$('#lightbox img').removeAttribute('src');previousFocus?.focus({preventScroll:true});}
$('#close').addEventListener('click',closePhoto);
$('#lightbox').addEventListener('cancel',event=>{event.preventDefault();closePhoto();});
$('#lightbox').addEventListener('click',event=>{if(event.target===$('#lightbox'))closePhoto();});
function render(data){
 manifest=data;const story=$('#story');story.replaceChildren();$('#index ol').replaceChildren();
 const heading=document.createElement('h1');heading.className='sr-only';heading.textContent=`As descobertas de ${data.name} · 2026`;story.append(heading);
 const seed=parseInt(data.subject.slice(0,6),16);
 for(const [index,module] of data.modules.entries()){
  const section=document.createElement('section');section.className='chapter';section.id='project-'+module.project;section.setAttribute('aria-label',module.title);
  const scene=document.createElement('div');scene.className='scene';scene.style.aspectRatio=`${module.width}/${module.height}`;
  const image=document.createElement('img');image.src=resource(module.asset);image.alt='';image.width=module.width;image.height=module.height;image.decoding='async';image.loading=index<1?'eager':'lazy';scene.append(image);
  for(const photo of module.photos){
   const button=document.createElement('button');button.className='photo-hotspot';button.setAttribute('aria-label',photo.label);
   for(const [key,value] of Object.entries(photo.box))button.style[{x:'left',y:'top',width:'width',height:'height'}[key]]=value*100+'%';
   button.addEventListener('click',()=>openPhoto(photo.asset,button));scene.append(button);
  }
  section.append(scene,decorate(module,seed));
  const text=document.createElement('div');text.className='reading-text';
  for(const item of module.text){const element=document.createElement(item.type==='title'?'h2':item.type==='subtitle'?'h3':'p');element.textContent=item.text;text.append(element);}
  // Reading mode supplies selectable, reflowable content alongside the original artwork.
  for(const photo of module.photos){const button=document.createElement('button');button.className='reading-photo';button.setAttribute('aria-label',photo.label);const thumb=document.createElement('img');thumb.src=resource(photo.asset);thumb.alt='Fotografia aprovada';thumb.loading='lazy';button.append(thumb);button.addEventListener('click',()=>openPhoto(photo.asset,button));text.append(button);}
  section.append(text);story.append(section);
  const li=document.createElement('li');const link=document.createElement('a');link.href='#'+section.id;link.textContent=module.title;link.addEventListener('click',()=>{$('#index').open=false;});li.append(link);$('#index ol').append(li);
 }
 if('IntersectionObserver' in window){observer=new IntersectionObserver(entries=>entries.forEach(entry=>entry.target.classList.toggle('visible',entry.isIntersecting)),{rootMargin:'100px'});story.querySelectorAll('.chapter').forEach(chapter=>observer.observe(chapter));}
 else story.querySelectorAll('.chapter').forEach(chapter=>chapter.classList.add('visible'));
 $('#portal').hidden=true;$('#experience').hidden=false;$('#story').focus();updateProgress();
}
async function load(){
 $('#loading').hidden=false;
 try{render(await request('/api/manifest'));}finally{$('#loading').hidden=true;}
}
$('#login').addEventListener('submit',async event=>{
 event.preventDefault();const button=$('#login button');button.disabled=true;$('#message').textContent='Abrindo suas memórias…';
 try{await request('/api/login',{token:$('#token').value.trim()});$('#token').value='';await load();$('#message').textContent='';}
 catch{reset();$('#message').textContent='Não foi possível acessar. Confira sua chave ou tente novamente mais tarde.';$('#token').focus();}
 finally{button.disabled=false;}
});
$('#logout').addEventListener('click',async()=>{try{await request('/api/logout',{});}finally{reset();$('#token').focus();}});
$('#reduce').addEventListener('change',event=>document.body.classList.toggle('reduced',event.target.checked));
$('#reading').addEventListener('click',()=>{const active=document.body.classList.toggle('reading');$('#reading').setAttribute('aria-pressed',String(active));});
let ticking=false;
function updateProgress(){
 const start=$('#story').offsetTop,max=Math.max(1,document.documentElement.scrollHeight-innerHeight-start);
 const value=Math.round(Math.min(100,Math.max(0,(scrollY-start)/max*100)));
 $('.progress span').style.width=value+'%';$('.progress').setAttribute('aria-valuenow',String(value));ticking=false;
 if(!document.body.classList.contains('reduced')&&!matchMedia('(prefers-reduced-motion: reduce)').matches){
  document.querySelectorAll('.chapter.visible').forEach(chapter=>{
   const offset=Math.max(-10,Math.min(10,(chapter.getBoundingClientRect().top-innerHeight/2)*.015));
   chapter.style.setProperty('--parallax',offset+'px');
  });
 }
}
addEventListener('scroll',()=>{if(!ticking){requestAnimationFrame(updateProgress);ticking=true;}},{passive:true});
addEventListener('resize',updateProgress);
// Re-check server authorization on resume; never keep a stale student view after revocation.
document.addEventListener('visibilitychange',async()=>{if(!document.hidden&&manifest){try{await request('/api/manifest');}catch{reset();$('#message').textContent='Sua sessão terminou. Entre novamente.';}}});
reset();
