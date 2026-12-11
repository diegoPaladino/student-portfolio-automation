import {decorate,loadAssets,portalArt,celebration} from './decorations.js';
const $=selector=>document.querySelector(selector);
const paired=document.documentElement.dataset.accessMode==='paired';
let contextReady=false;
let manifest=null,previousFocus=null,observer=null,stopCelebration=null;
let photoGroup=[],photoIndex=0,zoom=1,pan={x:0,y:0},pointer=null,legacy=document.documentElement.dataset.accessMode==='key';
let closing=false,photoScroll={x:0,y:0};
const reduced=()=>document.body.classList.contains('reduced')||matchMedia('(prefers-reduced-motion: reduce)').matches;
function transition(action){if(document.startViewTransition&&!reduced())document.startViewTransition(action);else action();}
const resource=name=>'/api/resource/'+encodeURIComponent(name);
if(paired){
 $('#legacy').hidden=true;$('#token').type='text';$('#token').maxLength=4;$('#token').minLength=4;$('#token').inputMode='text';$('#token').autocapitalize='characters';$('#token').pattern='[ABCDEFGHJKMNPQRSTUVWXYZ23456789]{4}';$('#token').classList.add('paired-code');$('#token').setAttribute('aria-describedby','message');$('#login label').textContent='Seu código de 4 caracteres';$('#token').disabled=true;$('#login button').disabled=true;document.querySelector('.privacy').textContent='Abra seu link e use o código recebido.';
}
if(legacy){$('#legacy').hidden=true;$('#token').maxLength=256;$('#token').inputMode='text';$('#token').pattern='.*';$('#login label').textContent='Sua chave individual';document.querySelector('.privacy').textContent='Use a chave individual recebida para acessar este portfólio.';}
async function request(url,body){
 let response;for(let attempt=0;attempt<3;attempt++){
  try{response=await fetch(url,{method:body?'POST':'GET',headers:body?{'Content-Type':'application/json'}:{},body:body?JSON.stringify(body):undefined,cache:'no-store',credentials:'same-origin'});if(body||response.status<500||attempt===2)break;}
  catch(error){if(body||attempt===2)throw error;}
  await new Promise(resolve=>setTimeout(resolve,400*(attempt+1)));
 }
 if(!response.ok){const error=new Error('access');error.status=response.status;throw error;}return response.json();
}
function reset(){
 manifest=null;stopCelebration?.();stopCelebration=null;if(observer)observer.disconnect();$('#story').replaceChildren();$('#index ol').replaceChildren();
 $('#experience').hidden=true;$('#portal').hidden=false;$('#loading').hidden=true;$('#token').value='';
 $('#lightbox').close();$('#lightbox img').removeAttribute('src');
 document.documentElement.classList.remove('photo-open');
}
function showPhoto(){zoom=1;pan={x:0,y:0};$('#lightbox img').src=resource(photoGroup[photoIndex].asset);transformPhoto();$('#photo-count').textContent=`${photoIndex+1} / ${photoGroup.length}`;$('#previous').disabled=photoGroup.length<2;$('#next').disabled=photoGroup.length<2;}
function transformPhoto(){$('#lightbox img').style.transform=`translate(${pan.x}px,${pan.y}px) scale(${zoom})`;}
function openPhoto(asset,button,photos=[{asset}]){
 previousFocus=button;photoGroup=photos;photoIndex=photos.findIndex(p=>p.asset===asset);
 photoScroll={x:scrollX,y:scrollY};closing=false;
 const start=button.getBoundingClientRect();showPhoto();$('#lightbox').showModal();document.documentElement.classList.add('photo-open');$('#close').focus();
 if(!reduced())$('#lightbox').animate([{opacity:.25,transform:`translate(${start.x+start.width/2-innerWidth/2}px,${start.y+start.height/2-innerHeight/2}px) scale(.25)`},{opacity:1,transform:'none'}],{duration:320,easing:'cubic-bezier(.2,.8,.2,1)'});
}
function closePhoto(){
 if(closing)return;closing=true;
 const finish=()=>{$('#lightbox').close();$('#lightbox img').removeAttribute('src');document.documentElement.classList.remove('photo-open');scrollTo(photoScroll.x,photoScroll.y);previousFocus?.focus({preventScroll:true});closing=false;};
 if(reduced()||!previousFocus){finish();return;}
 const target=previousFocus.getBoundingClientRect();$('#lightbox').getAnimations().forEach(a=>a.cancel());
 $('#lightbox').animate([{opacity:1,transform:'none'},{opacity:0,transform:`translate(${target.x+target.width/2-innerWidth/2}px,${target.y+target.height/2-innerHeight/2}px) scale(.2)`}],{duration:260,easing:'ease-in'}).finished.then(finish,finish);
}
function movePhoto(direction){photoIndex=(photoIndex+direction+photoGroup.length)%photoGroup.length;showPhoto();}
$('#previous').addEventListener('click',()=>movePhoto(-1));$('#next').addEventListener('click',()=>movePhoto(1));
$('#zoom-in').addEventListener('click',()=>{zoom=Math.min(4,zoom+.5);transformPhoto();});
$('#zoom-out').addEventListener('click',()=>{zoom=Math.max(1,zoom-.5);if(zoom===1)pan={x:0,y:0};transformPhoto();});
$('#lightbox').addEventListener('keydown',e=>{if(e.key==='ArrowRight')movePhoto(1);if(e.key==='ArrowLeft')movePhoto(-1);});
$('.photo-stage').addEventListener('pointerdown',e=>{pointer={x:e.clientX,y:e.clientY};e.currentTarget.setPointerCapture(e.pointerId);});
$('.photo-stage').addEventListener('pointermove',e=>{if(pointer&&zoom>1){pan.x=Math.max(-innerWidth,Math.min(innerWidth,pan.x+e.clientX-pointer.x));pan.y=Math.max(-innerHeight,Math.min(innerHeight,pan.y+e.clientY-pointer.y));pointer={x:e.clientX,y:e.clientY};transformPhoto();}});
$('.photo-stage').addEventListener('pointerup',e=>{if(pointer&&zoom===1&&Math.abs(e.clientX-pointer.x)>50)movePhoto(e.clientX<pointer.x?1:-1);pointer=null;});
$('.photo-stage').addEventListener('pointercancel',()=>{pointer=null;});
$('.photo-stage').addEventListener('wheel',e=>{e.preventDefault();zoom=Math.max(1,Math.min(4,zoom-e.deltaY*.005));transformPhoto();},{passive:false});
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
  const image=document.createElement('img');image.src=resource(module.background_asset||module.asset);image.alt='';image.width=module.width;image.height=module.height;image.decoding='async';image.loading=index<1?'eager':'lazy';if(index===0)image.fetchPriority='high';scene.append(image);
  if(module.content_asset){const content=image.cloneNode();content.src=resource(module.content_asset);content.className='content-plane';scene.append(content);}
  scene.querySelectorAll('img').forEach(img=>{img.addEventListener('load',()=>delete img.dataset.failed);img.addEventListener('error',()=>{img.dataset.failed='true';if(scene.querySelector('.retry-image'))return;const retry=document.createElement('button');retry.className='retry-image';retry.textContent='Tentar carregar imagem';retry.addEventListener('click',()=>{retry.remove();scene.querySelectorAll('img[data-failed]').forEach(failed=>{delete failed.dataset.failed;failed.src=failed.src;});});scene.append(retry);});});
  for(const photo of module.photos){
   const button=document.createElement('button');button.className='photo-hotspot';button.setAttribute('aria-label',photo.label);
   for(const [key,value] of Object.entries(photo.box))button.style[{x:'left',y:'top',width:'width',height:'height'}[key]]=value*100+'%';
   button.addEventListener('click',()=>openPhoto(photo.asset,button,module.photos));scene.append(button);
  }
  section.append(scene,decorate(module,seed));
  const text=document.createElement('div');text.className='reading-text';
  for(const item of module.text){const element=document.createElement(item.type==='title'?'h2':item.type==='subtitle'?'h3':'p');element.textContent=item.text;text.append(element);}
  // Reading mode supplies selectable, reflowable content alongside the original artwork.
  for(const photo of module.photos){const button=document.createElement('button');button.className='reading-photo';button.setAttribute('aria-label',photo.label);const thumb=document.createElement('img');thumb.src=resource(photo.asset);thumb.alt='Fotografia aprovada';thumb.loading='lazy';button.append(thumb);button.addEventListener('click',()=>openPhoto(photo.asset,button,module.photos));text.append(button);}
  section.append(text);story.append(section);
  const li=document.createElement('li');const link=document.createElement('a');link.href='#'+section.id;link.textContent=module.title;link.addEventListener('click',()=>{$('#index').open=false;});li.append(link);$('#index ol').append(li);
 }
 if(story.querySelector('.chapter:last-child')){stopCelebration?.();stopCelebration=celebration(story.querySelector('.chapter:last-child'));}
 if('IntersectionObserver' in window){observer=new IntersectionObserver(entries=>entries.forEach(entry=>entry.target.classList.toggle('visible',entry.isIntersecting)),{rootMargin:'100px'});story.querySelectorAll('.chapter').forEach(chapter=>observer.observe(chapter));}
 else story.querySelectorAll('.chapter').forEach(chapter=>chapter.classList.add('visible'));
 $('#loading p').textContent=`As descobertas de ${data.name.split(' ')[0]}`;
 transition(()=>{$('#portal').hidden=true;$('#experience').hidden=false;$('#story').focus({preventScroll:true});scrollTo(0,0);updateProgress();});
}
async function load(){
 $('#loading').hidden=false;
 try{await loadAssets();render(await request('/api/manifest'));}finally{$('#loading').hidden=true;}
}
$('#legacy').addEventListener('click',()=>{legacy=!legacy;$('#token').value='';$('#token').maxLength=legacy?256:6;$('#token').inputMode=legacy?'text':'numeric';$('#token').pattern=legacy?'.*':'[0-9]{6}';$('#login label').textContent=legacy?'Sua chave individual anterior':'Seu código de seis dígitos';$('#legacy').textContent=legacy?'Usar código numérico':'Tenho uma chave anterior';});
$('#token').addEventListener('input',e=>{if(paired)e.target.value=e.target.value.toUpperCase().replace(/[^ABCDEFGHJKMNPQRSTUVWXYZ23456789]/g,'').slice(0,4);else if(!legacy)e.target.value=e.target.value.replace(/[^0-9]/g,'').slice(0,6);});
async function proofOfWork(challenge){
 const encoder=new TextEncoder();for(let proof=0;proof<1000000;proof++){
  const hash=new Uint8Array(await crypto.subtle.digest('SHA-256',encoder.encode(challenge.nonce+':'+proof)));
  if(hash[0]===0&&hash[1]<16)return String(proof);
  if(proof%256===0)await new Promise(resolve=>setTimeout(resolve,0));
 }throw new Error('challenge');
}
$('#login').addEventListener('submit',async event=>{
 event.preventDefault();const button=$('#login button');button.disabled=true;$('#message').textContent='Abrindo suas memórias…';
 try{const value=$('#token').value.trim();let body={token:value};if(paired){if(!contextReady)throw new Error('access');body={code:value};}else if(!legacy){const challenge=await request('/api/challenge');body={code:value,challenge:challenge.nonce,proof:await proofOfWork(challenge)};}await request('/api/login',body);$('#token').value='';await load();$('#message').textContent='';}
 catch(error){reset();$('#message').textContent=paired?(error.status===429?'Aguarde um pouco e tente de novo.':'Não foi possível abrir. Confira o código ou abra seu link novamente.'):'Não foi possível acessar. Confira sua chave ou tente novamente mais tarde.';$('#token').focus();}
 finally{button.disabled=false;}
});
$('#logout').addEventListener('click',async()=>{try{await request('/api/logout',{});}finally{reset();if(paired){contextReady=false;$('#token').disabled=true;$('#login button').disabled=true;$('#message').textContent='Para entrar de novo, abra seu link.';}$('#token').focus();}});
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
new ResizeObserver(entries=>document.documentElement.style.setProperty('--toolbar-height',entries[0].contentRect.height+28+'px')).observe($('.tools'));
// Re-check server authorization on resume; never keep a stale student view after revocation.
document.addEventListener('visibilitychange',async()=>{document.body.classList.toggle('tab-hidden',document.hidden);if(!document.hidden&&manifest){try{await request('/api/manifest');}catch{reset();$('#message').textContent='Sua sessão terminou. Entre novamente.';}}});
loadAssets().then(portalArt);
reset();
if(paired)(async()=>{
 let invite=window.dipeInvite;delete window.dipeInvite;
 try{
  if(invite){await request('/api/context',{link:invite});invite=null;}
  const context=await request('/api/context');contextReady=context.ready;
  $('#token').disabled=!contextReady;$('#login button').disabled=!contextReady;
  $('#message').textContent=contextReady?'Digite seu código para abrir.':'Abra o link que você recebeu para começar.';
  if(contextReady)$('#token').focus();
  try{await load();}catch{}
 }catch{$('#message').textContent='Abra seu link novamente ou tente mais tarde.';}
})();
